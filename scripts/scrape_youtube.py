"""
Skrip Otomatis Pengambilan Data Komentar YouTube (Ekspansi & Anti-Duplikasi)
Proyek UAS WSMA: Web & Social Media Analytics
Fitur:
1. Otomatis membaca dataset sebelumnya dan mengecualikan komentar yang sudah ada (Anti-Duplicate).
2. Menggunakan kata kunci pendek & natural (2-3 kata) agar variasi video YouTube jauh lebih luas.
3. Deduplikasi ganda: berdasarkan comment_id unik YouTube dan kombinasi (user_hash + comment_text).
4. Penggabungan otomatis ke dalam dataset penuh: data/raw/WSMA_UAS_K01_Dataset_Full.csv
"""

import sys
import hashlib
import argparse
import pandas as pd
from pathlib import Path
from datetime import datetime

try:
    import scrapetube
    from youtube_comment_downloader import YoutubeCommentDownloader, SORT_BY_POPULAR
except ImportError:
    print("[ERROR] Pustaka pendukung belum terinstall.")
    print("Silakan jalankan: pip install scrapetube youtube-comment-downloader pandas")
    sys.exit(1)


def anonymize_user(author_name: str, salt: str = "wsma_karhutla_uph_2026") -> str:
    """Melakukan hashing salted SHA-256 untuk privasi data publik."""
    if not author_name or pd.isna(author_name):
        return "USER_ANON_UNKNOWN"
    hashed = hashlib.sha256((salt + str(author_name).strip().lower()).encode()).hexdigest()[:8]
    return f"USER_{hashed}"


def expand_and_scrape(
    keywords: list,
    existing_csv: Path = None,
    output_csv: Path = None,
    max_videos_per_keyword: int = 5,
    max_comments_per_video: int = 200,
    target_total_comments: int = 3000
) -> pd.DataFrame:
    downloader = YoutubeCommentDownloader()
    
    all_records = []
    seen_comment_ids = set()
    seen_video_ids = set()
    
    # 1. Muat dataset lama jika ada agar tidak ada duplikasi data
    if existing_csv and existing_csv.exists():
        print(f"[*] Membaca data eksisting dari: {existing_csv.name}")
        old_df = pd.read_csv(existing_csv)
        for _, row in old_df.iterrows():
            cid = str(row.get("comment_id", ""))
            if cid:
                seen_comment_ids.add(cid)
            vid = str(row.get("video_id", ""))
            if vid:
                seen_video_ids.add(vid)
            all_records.append(row.to_dict())
        print(f"    -> Memuat {len(all_records)} data lama. ({len(seen_comment_ids)} ID komentar unik tersimpan).")
    
    initial_count = len(all_records)
    print("=" * 75)
    print("YOUTUBE HARVESTER (KEYWORD PENDEK & ANTI-DUPLIKASI) - UAS WSMA")
    print(f"Target Total Data     : {target_total_comments} entri")
    print(f"Data Eksisting        : {initial_count} entri")
    print(f"Daftar Kata Kunci ({len(keywords)}) :")
    for i, kw in enumerate(keywords, 1):
        print(f"   {i}. {kw}")
    print("=" * 75)

    for kw in keywords:
        if len(all_records) >= target_total_comments:
            print("\n[✓] Target total entri komentar telah tercapai!")
            break
            
        print(f"\n[+] Mencari video untuk keyword: '{kw}'...")
        try:
            video_generator = scrapetube.get_search(kw, limit=max_videos_per_keyword)
            videos = list(video_generator)
            print(f"    Ditemukan {len(videos)} video.")
        except Exception as e:
            print(f"    [Error] Gagal mencari video '{kw}': {e}")
            continue

        for v in videos:
            if len(all_records) >= target_total_comments:
                break
                
            v_id = v.get("videoId")
            if not v_id:
                continue

            # Ambil judul video
            title_runs = v.get("title", {}).get("runs", [])
            v_title = title_runs[0].get("text", "Tanpa Judul") if title_runs else "Tanpa Judul"
            
            # Ambil channel
            channel_runs = v.get("ownerText", {}).get("runs", [])
            ch_title = channel_runs[0].get("text", "Kanal Berita") if channel_runs else "Kanal Berita"
            
            v_url = f"https://www.youtube.com/watch?v={v_id}"
            print(f"\n--> Mengekstrak dari: [{v_id}] {v_title[:55]}... ({ch_title})")
            
            new_in_this_video = 0
            duplicate_skipped = 0
            
            try:
                comment_gen = downloader.get_comments_from_url(v_url, sort_by=SORT_BY_POPULAR)
                for c in comment_gen:
                    cid = c.get("cid", "")
                    # CEK DUPLIKASI ID KOMENTAR
                    if cid and cid in seen_comment_ids:
                        duplicate_skipped += 1
                        continue
                    
                    raw_text = c.get("text", "").strip()
                    if not raw_text:
                        continue
                    
                    user_h = anonymize_user(c.get("author", ""))
                    
                    record = {
                        "video_id": v_id,
                        "video_title": v_title,
                        "channel_title": ch_title,
                        "video_url": v_url,
                        "comment_id": cid if cid else f"CID_NEW_{len(all_records)+1}",
                        "user_hash": user_h,
                        "comment_text_raw": raw_text,
                        "like_count": c.get("votes", 0),
                        "published_time_str": c.get("time", ""),
                        "scraped_at": datetime.now().isoformat()
                    }
                    
                    if cid:
                        seen_comment_ids.add(cid)
                    all_records.append(record)
                    new_in_this_video += 1
                    
                    if new_in_this_video >= max_comments_per_video:
                        break
                    if len(all_records) >= target_total_comments:
                        break
                        
                print(f"    -> Tambah {new_in_this_video} komentar baru | {duplicate_skipped} duplikat diabaikan | Total saat ini: {len(all_records)}")
            except Exception as e:
                print(f"    [Warning] Terkendala pada video {v_id}: {e}")

    # Buat dataframe & lakukan deduplikasi final
    final_df = pd.DataFrame(all_records)
    before_dedup = len(final_df)
    final_df.drop_duplicates(subset=["comment_id"], keep="first", inplace=True)
    final_df.drop_duplicates(subset=["user_hash", "comment_text_raw"], keep="first", inplace=True)
    after_dedup = len(final_df)
    
    print("\n" + "=" * 75)
    print(f"HASIL AKHIR HARVESTING:")
    print(f"Total baris sebelum deduplikasi final : {before_dedup}")
    print(f"Total baris bersih bebas duplikat     : {after_dedup}")
    print(f"Penambahan data bersih baru           : {after_dedup - initial_count}")
    print("=" * 75)

    if output_csv:
        output_csv.parent.mkdir(parents=True, exist_ok=True)
        final_df.to_csv(output_csv, index=False, encoding="utf-8-sig")
        print(f"[SAVED] Dataset tersimpan di: {output_csv.resolve()}")
        
    return final_df


if __name__ == "__main__":
    # Kata kunci dipecah menjadi pendek dan natural (2-3 kata) sesuai algoritma YouTube search
    SHORT_KEYWORDS = [
        "karhutla kalimantan",
        "kebakaran hutan kalimantan",
        "kabut asap kalimantan",
        "orangutan kalimantan",
        "hewan karhutla",
        "sawit kalimantan",
        "bakar lahan sawit",
        "ispa kalimantan",
        "asap kalimantan",
        "hutan kalimantan"
    ]
    
    EXISTING_FILE = Path("data/raw/WSMA_UAS_K01_Dataset_Sample.csv")
    FULL_OUTPUT = Path("data/raw/WSMA_UAS_K01_Dataset_Full.csv")
    
    expand_and_scrape(
        keywords=SHORT_KEYWORDS,
        existing_csv=EXISTING_FILE,
        output_csv=FULL_OUTPUT,
        max_videos_per_keyword=5,
        max_comments_per_video=200,
        target_total_comments=3000
    )
