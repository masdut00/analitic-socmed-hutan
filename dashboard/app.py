"""
Sistem Analisis Komputasional Opini Publik Karhutla Kalimantan
Web and Social Media Analytics (WSMA) - Universitas Pelita Harapan
Kelompok 01 (WSMA_UAS_K01)

Antislop Design System:
- ENERGY: 1 (Calm, authoritative research portal)
- RHYTHM: 2 (Clear semantic sectioning and structured data grids)
- MOTION: 1 (Static, immediate, zero distracting loops)
- No decorative emojis in UI copy, no em dashes (R-02), no generic AI badges
"""

import re
from pathlib import Path
import altair as alt
import pandas as pd
import streamlit as st

# --- 1. KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="Analisis Opini Publik Karhutla Kalimantan | WSMA UPH",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling CSS Bersih, Berkontras Tinggi (WCAG AA), dan Bebas AI-Slop
st.markdown("""
<style>
    /* Reset & Typography */
    .portal-header {
        border-bottom: 1px solid #CBD5E1;
        padding-bottom: 12px;
        margin-bottom: 24px;
    }
    .portal-title {
        font-size: 24px;
        font-weight: 700;
        color: #0F172A;
        letter-spacing: -0.02em;
        margin-bottom: 4px;
    }
    .portal-subtitle {
        font-size: 13px;
        color: #475569;
        line-height: 1.5;
    }
    .section-title {
        font-size: 16px;
        font-weight: 600;
        color: #0F172A;
        margin-top: 16px;
        margin-bottom: 4px;
    }
    .section-caption {
        font-size: 12px;
        color: #64748B;
        margin-bottom: 14px;
    }
    
    /* Semantic Insight Cards (Tanpa Stripe Dekoratif Tanpa Makna) */
    .rec-card {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 6px;
        padding: 16px;
        height: 100%;
    }
    .rec-tag {
        display: inline-block;
        font-size: 11px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        padding: 2px 8px;
        border-radius: 4px;
        margin-bottom: 8px;
    }
    .tag-health {
        background-color: #FEE2E2;
        color: #991B1B;
    }
    .tag-law {
        background-color: #FEF3C7;
        color: #92400E;
    }
    .tag-nature {
        background-color: #DCFCE7;
        color: #166534;
    }
    .rec-title {
        font-size: 14px;
        font-weight: 600;
        color: #0F172A;
        margin-bottom: 6px;
    }
    .rec-body {
        font-size: 12.5px;
        color: #334155;
        line-height: 1.5;
    }
    .rec-action {
        margin-top: 10px;
        padding-top: 8px;
        border-top: 1px solid #E2E8F0;
        font-size: 12px;
        color: #1E293B;
    }
</style>
""", unsafe_allow_html=True)


# --- 2. LOAD & PARSE DATASET ---
def parse_like_count(val):
    if pd.isna(val):
        return 0
    val_str = str(val).strip().replace('\xa0', ' ').lower().replace(',', '.')
    if 'rb' in val_str or 'k' in val_str:
        num = re.sub(r'[^0-9.]', '', val_str)
        try:
            return int(float(num) * 1000)
        except ValueError:
            return 0
    elif 'jt' in val_str or 'm' in val_str:
        num = re.sub(r'[^0-9.]', '', val_str)
        try:
            return int(float(num) * 1000000)
        except ValueError:
            return 0
    else:
        num = re.sub(r'[^0-9]', '', val_str)
        return int(num) if num else 0

@st.cache_data
def load_data():
    possible_paths = [
        Path("dashboard/data/WSMA_UAS_K01_Dataset_Analisis.csv"),
        Path("data/WSMA_UAS_K01_Dataset_Analisis.csv"),
        Path("data/processed/WSMA_UAS_K01_Dataset_Analisis.csv"),
        Path("../data/processed/WSMA_UAS_K01_Dataset_Analisis.csv"),
    ]
    for p in possible_paths:
        if p.exists():
            loaded_df = pd.read_csv(p)
            loaded_df["like_count"] = loaded_df["like_count"].apply(parse_like_count)
            return loaded_df
            
    st.error("Error: Dataset analisis tidak ditemukan. Periksa ketersediaan file WSMA_UAS_K01_Dataset_Analisis.csv.")
    st.stop()

df = load_data()
TOTAL_BASELINE = len(df)


# --- 3. FILTER SIDEBAR (FUNGSI PENYARING DATA) ---
st.sidebar.markdown("**Parameter Analisis**")
st.sidebar.caption("Sistem Informasi, Universitas Pelita Harapan | Kelompok 01")

# Filter Sentimen
sentiment_options = ["Positif", "Netral", "Negatif"]
selected_sentiments = st.sidebar.multiselect(
    "Klasifikasi Sentimen:",
    options=sentiment_options,
    default=sentiment_options,
    help="Pilih satu atau lebih polaritas opini netizen"
)

# Filter Topik
topic_options = sorted(df["dominant_topic"].dropna().unique().tolist())
selected_topics = st.sidebar.multiselect(
    "Klaster Topik Dominan (LDA):",
    options=topic_options,
    default=topic_options,
    help="Pilih klaster tema diskursus hasil pemodelan topik"
)

# Filter Kanal Berita
channel_options = sorted(df["channel_title"].dropna().unique().tolist())
selected_channels = st.sidebar.multiselect(
    "Sumber Kanal YouTube:",
    options=channel_options,
    default=[],
    help="Biarkan kosong untuk menganalisis seluruh 26 kanal berita"
)

# Filter Threshold Likes
max_likes_val = int(df["like_count"].max()) if not df.empty else 100
min_likes = st.sidebar.slider(
    "Batas Minimum Dukungan (Likes):",
    min_value=0,
    max_value=max_likes_val,
    value=0,
    step=10 if max_likes_val > 100 else 1,
    help="Saring komentar yang mendapatkan respons publik minimal"
)

# Terapkan Filter
filtered_df = df[
    (df["sentiment"].isin(selected_sentiments)) &
    (df["dominant_topic"].isin(selected_topics)) &
    (df["like_count"] >= min_likes)
]

if selected_channels:
    filtered_df = filtered_df[filtered_df["channel_title"].isin(selected_channels)]

total_filtered = len(filtered_df)


# --- 4. HEADER PORTAL ---
st.markdown("""
<div class='portal-header'>
    <div class='portal-title'>Analisis Persepsi Publik: Kebakaran Hutan dan Lahan Kalimantan</div>
    <div class='portal-subtitle'>
        Kajian Komputasional Web and Social Media Analytics (WSMA) berbasis 2.920 Opini Netizen pada 43 Video Berita YouTube.<br/>
        Fakultas Ilmu Komputer, Universitas Pelita Harapan. Dosen Pengampu: Theodorus Pratama, S.Kom., M.Kom.
    </div>
</div>
""", unsafe_allow_html=True)


# --- 5. INDIKATOR METRIK KUANTITATIF (SCORECARDS) ---
col1, col2, col3, col4, col5 = st.columns(5)

total_videos = filtered_df["video_id"].nunique() if total_filtered > 0 else 0
neg_count = len(filtered_df[filtered_df["sentiment"] == "Negatif"])
neg_ratio = (neg_count / total_filtered * 100) if total_filtered > 0 else 0.0

pos_count = len(filtered_df[filtered_df["sentiment"] == "Positif"])
pos_ratio = (pos_count / total_filtered * 100) if total_filtered > 0 else 0.0

total_likes = filtered_df["like_count"].sum() if total_filtered > 0 else 0

with col1:
    st.metric(
        label="Sampel Dianalisis",
        value=f"{total_filtered:,}",
        delta=f"{(total_filtered/TOTAL_BASELINE*100):.1f}% dari total" if total_filtered != TOTAL_BASELINE else "Total Utuh"
    )
with col2:
    st.metric(
        label="Cakupan Video Berita",
        value=f"{total_videos} Video",
        delta=f"{filtered_df['channel_title'].nunique() if total_filtered > 0 else 0} Kanal"
    )
with col3:
    st.metric(
        label="Rasio Sentimen Negatif",
        value=f"{neg_ratio:.1f}%",
        delta=f"{neg_count:,} komentar",
        delta_color="inverse"
    )
with col4:
    st.metric(
        label="Rasio Sentimen Positif",
        value=f"{pos_ratio:.1f}%",
        delta=f"{pos_count:,} komentar"
    )
with col5:
    st.metric(
        label="Akumulasi Likes Komentar",
        value=f"{total_likes:,}",
        delta="Indikator atensi"
    )

st.write("")


# --- 6. VISUALISASI UTAMA: PERTANYAAN ANALITIK 1 & 2 ---
if total_filtered == 0:
    st.warning("Tidak ada data yang memenuhi kriteria filter saat ini. Harap kurangi batas filter likes atau aktifkan kembali opsi sentimen/topik di panel samping.")
else:
    c_chart1, c_chart2 = st.columns(2)
    
    with c_chart1:
        st.markdown("<div class='section-title'>Pertanyaan 1: Bagaimana Proporsi Polaritas Opini Masyarakat?</div>", unsafe_allow_html=True)
        st.markdown("<div class='section-caption'>Distribusi klasifikasi sentimen menggunakan leksikon bahasa Indonesia dengan aturan pembalikan negasi.</div>", unsafe_allow_html=True)
        
        sent_df = filtered_df["sentiment"].value_counts().reset_index()
        sent_df.columns = ["Sentimen", "Volume"]
        sent_df["Persentase"] = (sent_df["Volume"] / total_filtered * 100).round(1)
        
        donut_chart = alt.Chart(sent_df).mark_arc(innerRadius=60, stroke="#FFFFFF", strokeWidth=1).encode(
            theta=alt.Theta(field="Volume", type="quantitative"),
            color=alt.Color(
                field="Sentimen",
                type="nominal",
                scale=alt.Scale(
                    domain=["Negatif", "Netral", "Positif"],
                    range=["#DC2626", "#64748B", "#16A34A"]
                ),
                legend=alt.Legend(title="Polaritas", orient="bottom")
            ),
            tooltip=[
                alt.Tooltip("Sentimen:N"),
                alt.Tooltip("Volume:Q", format=","),
                alt.Tooltip("Persentase:Q", format=".1f", title="Porsi (%)")
            ]
        ).properties(height=280)
        
        st.altair_chart(donut_chart, use_container_width=True)
        
    with c_chart2:
        st.markdown("<div class='section-title'>Pertanyaan 2: Klaster Isu Apa yang Paling Banyak Dibicarakan?</div>", unsafe_allow_html=True)
        st.markdown("<div class='section-caption'>Peringkat volume percakapan berdasarkan 4 klaster laten hasil Latent Dirichlet Allocation (LDA).</div>", unsafe_allow_html=True)
        
        topic_summary = filtered_df["dominant_topic"].value_counts().reset_index()
        topic_summary.columns = ["Topik", "Volume"]
        
        topic_bar = alt.Chart(topic_summary).mark_bar(color="#1E3A8A").encode(
            x=alt.X("Volume:Q", title="Jumlah Komentar"),
            y=alt.Y("Topik:N", sort="-x", title=None, axis=alt.Axis(labelLimit=300)),
            tooltip=[
                alt.Tooltip("Topik:N"),
                alt.Tooltip("Volume:Q", format=",")
            ]
        ).properties(height=280)
        
        st.altair_chart(topic_bar, use_container_width=True)

    # BARIS 2: ANALISIS SILANG (TEMUAN KUNCI) & DISTRIBUSI KANAL
    c_chart3, c_chart4 = st.columns(2)
    
    with c_chart3:
        st.markdown("<div class='section-title'>Temuan Kunci: Klaster Mana yang Paling Banyak Memicu Keluhan?</div>", unsafe_allow_html=True)
        st.markdown("<div class='section-caption'>Matriks proporsi sentimen di setiap klaster isu. Klaster Kabut Asap mencatat rasio sentimen negatif tertinggi (23,9%).</div>", unsafe_allow_html=True)
        
        cross_data = filtered_df.groupby(["dominant_topic", "sentiment"]).size().reset_index(name="Volume")
        
        stacked_bar = alt.Chart(cross_data).mark_bar().encode(
            x=alt.X("Volume:Q", stack="normalize", axis=alt.Axis(format="%"), title="Komposisi Sentimen"),
            y=alt.Y("dominant_topic:N", title=None, axis=alt.Axis(labelLimit=300)),
            color=alt.Color(
                "sentiment:N",
                scale=alt.Scale(
                    domain=["Negatif", "Netral", "Positif"],
                    range=["#DC2626", "#64748B", "#16A34A"]
                ),
                legend=alt.Legend(title="Sentimen", orient="bottom")
            ),
            tooltip=["dominant_topic:N", "sentiment:N", "Volume:Q"]
        ).properties(height=290)
        
        st.altair_chart(stacked_bar, use_container_width=True)
        
    with c_chart4:
        st.markdown("<div class='section-title'>Distribusi Sumber: 6 Kanal Berita dengan Interaksi Terbanyak</div>", unsafe_allow_html=True)
        st.markdown("<div class='section-caption'>Frekuensi komentar berdasarkan kanal media massa penerbit liputan karhutla.</div>", unsafe_allow_html=True)
        
        channel_lead = filtered_df["channel_title"].value_counts().head(6).reset_index()
        channel_lead.columns = ["Kanal", "Volume"]
        
        channel_chart = alt.Chart(channel_lead).mark_bar(color="#0284C7").encode(
            x=alt.X("Volume:Q", title="Jumlah Komentar"),
            y=alt.Y("Kanal:N", sort="-x", title=None),
            tooltip=["Kanal:N", "Volume:Q"]
        ).properties(height=290)
        
        st.altair_chart(channel_chart, use_container_width=True)


# --- 7. ACTIONABLE INSIGHTS DAN REKOMENDASI (MINGGU 4) ---
st.markdown("<div class='section-title'>Tiga Rekomendasi Tindakan Strategis Berbasis Data</div>", unsafe_allow_html=True)
st.markdown("<div class='section-caption'>Wawasan yang dirumuskan secara langsung dari temuan analisis silang untuk para pengambil kebijakan kebencanaan.</div>", unsafe_allow_html=True)

rec1, rec2, rec3 = st.columns(3)

with rec1:
    st.markdown("""
    <div class='rec-card'>
        <span class='rec-tag tag-health'>Kesehatan & Edukasi</span>
        <div class='rec-title'>Penanganan Darurat ISPA Anak</div>
        <div class='rec-body'>
            Klaster <b>Dampak Kabut Asap & ISPA</b> menghasilkan rasio penolakan negatif sebesar <b>23,9%</b>. Sentimen publik mencapai titik terendah saat kabut asap melumpuhkan ruang belajar sekolah dan mengancam saluran pernapasan anak-anak.
        </div>
        <div class='rec-action'>
            <b>Rekomendasi BPBD & Dinkes:</b> Aktivasi ruang oksigen bersih gratis di setiap balai pertemuan kelurahan dan percepatan distribusi respirator N95 begitu indeks ISPU mencapai level tidak sehat.
        </div>
    </div>
    """, unsafe_allow_html=True)

with rec2:
    st.markdown("""
    <div class='rec-card'>
        <span class='rec-tag tag-law'>Regulasi & Penegakan</span>
        <div class='rec-title'>Transparansi Audit Konsesi Sawit</div>
        <div class='rec-body'>
            Klaster <b>Ekspansi Sawit & Pembakaran Lahan</b> mendominasi volume isu sebesar <b>29,9%</b> (874 komentar). Mayoritas opini publik secara konsisten mengaitkan peristiwa kebakaran dengan motif ekonomis pembukaan perkebunan.
        </div>
        <div class='rec-action'>
            <b>Rekomendasi KLHK:</b> Terbitkan publikasi berkala daftar perusahaan konsesi yang disegel dan progres penuntutan pidana korporasi secara transparan guna memulihkan kepercayaan publik.
        </div>
    </div>
    """, unsafe_allow_html=True)

with rec3:
    st.markdown("""
    <div class='rec-card'>
        <span class='rec-tag tag-nature'>Konservasi Satwa</span>
        <div class='rec-title'>Sinergi Perlindungan Satwa Endemik</div>
        <div class='rec-body'>
            Liputan terkait penyelamatan Orangutan Kalimantan dan satwa terdampak api mencatat rasio apresiasi positif solid (<b>12,7%</b>) serta mendulang interaksi <i>likes</i> paling tinggi di media sosial.
        </div>
        <div class='rec-action'>
            <b>Rekomendasi BKSDA & Pemda:</b> Bentuk koridor aduan titik api bersama yayasan konservasi independen (seperti BOS Foundation) untuk mengonversi empati publik menjadi mitigasi partisipatif.
        </div>
    </div>
    """, unsafe_allow_html=True)

st.write("")


# --- 8. PENELUSURAN DATA OPINI PUBLIK ---
st.markdown("<div class='section-title'>Eksplorasi Komentar Netizen</div>", unsafe_allow_html=True)
st.markdown("<div class='section-caption'>Telusuri komentar spesifik berdasarkan kata kunci atau pelajari opini dengan apresiasi likes tertinggi.</div>", unsafe_allow_html=True)

search_input = st.text_input(
    "Pencarian kata kunci komentar:",
    placeholder="Ketik kata kunci, misalnya: sekolah, ispa, masker, denda, hukum, bantuan..."
)

display_cols = ["channel_title", "video_title", "sentiment", "dominant_topic", "like_count", "comment_text_raw"]
table_df = filtered_df[display_cols].copy()

if search_input.strip():
    table_df = table_df[table_df["comment_text_raw"].str.contains(search_input, case=False, na=False)]

if table_df.empty:
    if search_input.strip():
        st.info(f"Tidak ditemukan komentar yang memuat kata kunci '{search_input}'. Silakan periksa ejaan atau coba kata umum lain seperti 'asap', 'hutan', atau 'bakar'.")
    else:
        st.info("Tidak ada komentar untuk ditampilkan sesuai filter saat ini.")
else:
    st.dataframe(
        table_df.rename(columns={
            "channel_title": "Kanal Berita",
            "video_title": "Judul Video",
            "sentiment": "Sentimen",
            "dominant_topic": "Klaster Topik",
            "like_count": "Likes",
            "comment_text_raw": "Teks Komentar"
        }).sort_values(by="Likes", ascending=False),
        use_container_width=True,
        height=320
    )

    # Tombol Ekspor CSV
    csv_bytes = table_df.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig")
    st.download_button(
        label="Unduh Data Hasil Filter (CSV)",
        data=csv_bytes,
        file_name="WSMA_Karhutla_Data_Filtered.csv",
        mime="text/csv",
        help="Ekspor baris data yang sedang tampil ke dalam format spreadsheet CSV"
    )

st.caption("Sistem Analisis Komputasional WSMA 2026, Program Studi Sistem Informasi, Universitas Pelita Harapan.")
