---
name: social-media-text-prep
description: Use when cleaning, normalizing Indonesian informal or slang text, anonymizing user identities, or structuring data dictionaries for social media datasets
---

# Social Media Text Preprocessing & Anonymization

## Overview
Pipeline pembersihan teks, normalisasi bahasa gaul/slang Indonesia, anonimisasi PII (Personally Identifiable Information), dan standardisasi kamus data untuk dataset media sosial (X/Twitter, Instagram, TikTok, YouTube).

---

## When to Use
- Mengolah data teks mentah hasil scraping atau ekspor API media sosial.
- Melakukan normalisasi singkatan dan kata tidak baku dalam bahasa Indonesia.
- Mengamankan kepatuhan etika riset melalui hashing/penyamaran identitas publik.
- Membangun kamus data (*data dictionary*) untuk laporan proyek UAS.

### When NOT to Use
- Data numerik atau data web log tanpa komponen teks bebas.
- Pemodelan berbasis LLM murni yang membutuhkan teks asli dengan tanda baca utuh (kecuali untuk tahap anonimisasi).

---

## Core Pipeline

```
Raw Text
   │
   ▼
1. Anonymization (Hash/Masking username, mention, no telepon)
   │
   ▼
2. URL & Artifact Cleaning (Hapus http/https, RT, HTML entities)
   │
   ▼
3. Character Normalization (Reduksi pengulangan huruf > 2 kali: "bangeeet" → "banget")
   │
   ▼
4. Slang/Abbreviation Expansion (Mapping kamus slang Indonesia)
   │
   ▼
5. Sentiment-Aware Stopword Removal (Hapus kata umum, KECUALI negasi: tidak, belum, kurang)
   │
   ▼
Cleaned Text & Tokenized Output
```

---

## Implementasi Python Siap Pakai

Simpan pipeline ini ke dalam modul atau langsung gunakan di Jupyter Notebook:

```python
import re
import hashlib
import pandas as pd

# 1. Anonimisasi Pengguna (SHA-256 Terpotong)
def anonymize_user(username: str, salt: str = "wsma2026") -> str:
    if pd.isna(username) or not str(username).strip():
        return "ANON_UNKNOWN"
    return "USER_" + hashlib.sha256((salt + str(username).lower()).encode()).hexdigest()[:8]

# 2. Kamus Slang / Singkatan Bahasa Indonesia Umum
SLANG_DICT = {
    "yg": "yang", "dgn": "dengan", "bgt": "banget", "bgtt": "banget",
    "ga": "tidak", "gak": "tidak", "ngga": "tidak", "nggak": "tidak",
    "tdk": "tidak", "bkn": "bukan", "blm": "belum", "krn": "karena",
    "sdh": "sudah", "udah": "sudah", "udh": "sudah", "tp": "tapi",
    "klo": "kalau", "kalo": "kalau", "kl": "kalau", "aja": "saja",
    "bisaa": "bisa", "bs": "bisa", "bgtu": "begitu", "dr": "dari",
    "dlm": "dalam", "sy": "saya", "gw": "saya", "gue": "saya",
    "lo": "kamu", "lu": "kamu", "km": "kamu", "trs": "terus",
    "bbrp": "beberapa", "org": "orang", "dpt": "dapat", "bgt": "banget"
}

# Stopwords Negasi yang WAJIB dipertahankan untuk Analisis Sentimen
NEGATION_WORDS = {"tidak", "bukan", "jangan", "belum", "tanpa", "kurang", "tak"}

# 3. Pembersihan Teks Komprehensif
def clean_social_text(text: str, remove_stopwords: bool = True, stopwords_set: set = None) -> str:
    if not isinstance(text, str):
        return ""
    
    # Lowercase
    text = text.lower()
    
    # Hapus URL
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # Samarkan/Hapus mentions (@user)
    text = re.sub(r'@\w+', '', text)
    
    # Hapus tanda pagar (pertahankan kata teksnya: "#kebijakan" -> "kebijakan")
    text = re.sub(r'#(\w+)', r'\1', text)
    
    # Reduksi karakter berulang lebih dari 2 kali ("bangeeet" -> "banget")
    text = re.sub(r'(.)\1{2,}', r'\1\1', text)
    
    # Hapus angka dan simbol/tanda baca non-alfabet
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    
    # Tokenisasi sederhana
    tokens = text.split()
    
    # Normalisasi slang
    tokens = [SLANG_DICT.get(token, token) for token in tokens]
    
    # Filter stopwords (mempertahankan kata negasi)
    if remove_stopwords and stopwords_set:
        effective_stopwords = stopwords_set - NEGATION_WORDS
        tokens = [t for t in tokens if t not in effective_stopwords and len(t) > 1]
        
    return " ".join(tokens)
```

---

## Template Format Kamus Data (*Data Dictionary*)

Kamus data dikumpulkan pada **Minggu 2**. Format standar markdown atau tabel Excel/CSV:

| Nama Kolom | Tipe Data | Deskripsi | Contoh Nilai | Catatan Etika / Pemrosesan |
|---|---|---|---|---|
| `entry_id` | String | Identifier unik per entri data | `POST_0001` | Dibuat otomatis saat ingest |
| `user_hash` | String | Identitas pembuat postingan (anonim) | `USER_a3f91b82` | Di-hash menggunakan SHA-256 |
| `created_at` | Datetime | Waktu posting dibuat (WIB) | `2026-10-15 14:32:00` | Format ISO 8601 |
| `text_raw` | String | Teks asli dari platform media sosial | `Pelayanan di toko X lambat bgt...` | Hanya disimpan di environment privat |
| `text_clean` | String | Teks setelah normalisasi dan cleaning | `pelayanan di toko x lambat banget` | Siap untuk feature extraction |
| `interaction_count` | Integer | Total like, repost, atau komentar | `45` | Pengukur engagement rate |
| `platform` | String | Kanal media sosial asal data | `X`, `Instagram`, `YouTube` | Kategorikal |

---

## Kesalahan Umum & Solusi
1. **Menghapus Kata Negasi saat Preprocessing**:
   - *Salah*: Memasukkan kata "tidak" atau "bukan" ke dalam daftar stopword umum.
   - *Akibat*: Kalimat "tidak bagus" berubah menjadi "bagus", merusak akurasi sentimen.
   - *Solusi*: Kurangkan `NEGATION_WORDS` dari kumpulan stopwords.
2. **Menimpa Kolom `text_raw`**:
   - *Salah*: Mengganti isi kolom asli dengan teks bersih langsung.
   - *Solusi*: Selalu simpan keduanya: simpan `text_raw` untuk referensi audit dan `text_clean` untuk pemodelan.
3. **Mengabaikan Anonimisasi**:
   - *Salah*: Membiarkan `@username` atau link profil nyata dalam dataset yang dikumpulkan/diunggah.
   - *Solusi*: Gunakan salted hashing sebelum menyimpan dataset versi final (`WSMA_UAS_K[no]_Dataset_Clean.csv`).
