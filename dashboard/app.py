"""
Dashboard Interaktif Web and Social Media Analytics (WSMA) - UPH
Topik: Persepsi Publik dan Pemetaan Isu Karhutla Kalimantan (YouTube)
Kelompok 01 - WSMA_UAS_K01
"""

import sys
import re
import altair as alt
import pandas as pd
import streamlit as st
from pathlib import Path

# --- 1. KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="WSMA Karhutla Dashboard - UPH",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling CSS Modern
st.markdown("""
<style>
    .main-title {
        font-size: 26px;
        font-weight: 800;
        color: #1A365D;
        margin-bottom: 2px;
    }
    .sub-title {
        font-size: 14px;
        color: #4A5568;
        margin-bottom: 20px;
    }
    .metric-card {
        background-color: #F7FAFC;
        border-radius: 8px;
        padding: 12px 16px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    .insight-box {
        background-color: #EBF8FF;
        border-left: 4px solid #3182CE;
        padding: 12px 16px;
        border-radius: 4px;
        margin-bottom: 12px;
    }
</style>
""", unsafe_allow_html=True)


# --- 2. LOAD DATASET ---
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
            
    st.error("Dataset analisis tidak ditemukan. Pastikan file WSMA_UAS_K01_Dataset_Analisis.csv tersedia.")
    st.stop()

df = load_data()


# --- 3. SIDEBAR & FILTER ---
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/thumb/c/ca/Universitas_Pelita_Harapan_logo.png/320px-Universitas_Pelita_Harapan_logo.png", width=160)
st.sidebar.title("Filter Analitika")
st.sidebar.markdown("Kelompok 01 | UAS WSMA")

# Filter Sentimen
sentiment_options = sorted(df["sentiment"].dropna().unique().tolist())
selected_sentiments = st.sidebar.multiselect(
    "Kategori Sentimen:",
    options=sentiment_options,
    default=sentiment_options
)

# Filter Topik
topic_options = sorted(df["dominant_topic"].dropna().unique().tolist())
selected_topics = st.sidebar.multiselect(
    "Klaster Topik:",
    options=topic_options,
    default=topic_options
)

# Filter Kanal
channel_options = sorted(df["channel_title"].dropna().unique().tolist())
selected_channels = st.sidebar.multiselect(
    "Kanal YouTube:",
    options=channel_options,
    default=[] # Default kosong = semua kanal
)

# Filter Minimal Likes
min_likes = st.sidebar.slider("Minimal Likes Komentar:", min_value=0, max_value=int(df["like_count"].max()), value=0, step=5)

# Terapkan Filter
filtered_df = df[
    (df["sentiment"].isin(selected_sentiments)) &
    (df["dominant_topic"].isin(selected_topics)) &
    (df["like_count"] >= min_likes)
]

if selected_channels:
    filtered_df = filtered_df[filtered_df["channel_title"].isin(selected_channels)]


# --- 4. HEADER DASHBOARD ---
st.markdown("<div class='main-title'>🔥 Dashboard Opini Publik Karhutla Kalimantan (YouTube Analytics)</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Proyek UAS Web & Social Media Analytics — Program Studi Sistem Informasi, Universitas Pelita Harapan</div>", unsafe_allow_html=True)


# --- 5. SCORECARDS (5 METRIK UTAMA) ---
col1, col2, col3, col4, col5 = st.columns(5)

total_comments = len(filtered_df)
total_videos = filtered_df["video_id"].nunique()
neg_ratio = (len(filtered_df[filtered_df["sentiment"] == "Negatif"]) / total_comments * 100) if total_comments > 0 else 0
pos_ratio = (len(filtered_df[filtered_df["sentiment"] == "Positif"]) / total_comments * 100) if total_comments > 0 else 0
total_engagement = filtered_df["like_count"].sum()

with col1:
    st.metric("Total Komentar", f"{total_comments:,}")
with col2:
    st.metric("Liputan Video", f"{total_videos:,}")
with col3:
    st.metric("Sentimen Negatif", f"{neg_ratio:.1f}%")
with col4:
    st.metric("Sentimen Positif", f"{pos_ratio:.1f}%")
with col5:
    st.metric("Total Likes", f"{total_engagement:,}")

st.divider()


# --- 6. VISUALISASI UTAMA (ROW 1: SENTIMEN & TOPIK) ---
vcol1, vcol2 = st.columns(2)

with vcol1:
    st.subheader("1. Distribusi Sentimen Publik")
    if total_comments > 0:
        sentiment_counts = filtered_df["sentiment"].value_counts().reset_index()
        sentiment_counts.columns = ["Sentimen", "Jumlah"]
        
        # Donut Chart via Altair
        pie_chart = alt.Chart(sentiment_counts).mark_arc(innerRadius=50).encode(
            theta=alt.Theta(field="Jumlah", type="quantitative"),
            color=alt.Color(field="Sentimen", type="nominal", scale=alt.Scale(
                domain=["Negatif", "Netral", "Positif"],
                range=["#E53E3E", "#718096", "#319795"]
            )),
            tooltip=["Sentimen", "Jumlah"]
        ).properties(height=300)
        st.altair_chart(pie_chart, use_container_width=True)
    else:
        st.info("Tidak ada data untuk kombinasi filter ini.")

with vcol2:
    st.subheader("2. Sebaran Klaster Isu (Topic Modeling)")
    if total_comments > 0:
        topic_counts = filtered_df["dominant_topic"].value_counts().reset_index()
        topic_counts.columns = ["Topik", "Jumlah"]
        
        bar_chart = alt.Chart(topic_counts).mark_bar(cornerRadiusTopRight=4, cornerRadiusBottomRight=4).encode(
            x=alt.X("Jumlah:Q", title="Jumlah Komentar"),
            y=alt.Y("Topik:N", sort="-x", title=None),
            color=alt.Color("Topik:N", legend=None, scale=alt.Scale(scheme="blues")),
            tooltip=["Topik", "Jumlah"]
        ).properties(height=300)
        st.altair_chart(bar_chart, use_container_width=True)
    else:
        st.info("Tidak ada data untuk kombinasi filter ini.")

st.divider()


# --- 7. VISUALISASI UTAMA (ROW 2: CROSS-ANALYSIS & CHANNEL) ---
vcol3, vcol4 = st.columns(2)

with vcol3:
    st.subheader("3. Analisis Silang: Sentimen per Klaster Topik")
    if total_comments > 0:
        cross_df = filtered_df.groupby(["dominant_topic", "sentiment"]).size().reset_index(name="Jumlah")
        
        stacked_bar = alt.Chart(cross_df).mark_bar().encode(
            x=alt.X("Jumlah:Q", stack="normalize", axis=alt.Axis(format="%"), title="Proporsi Sentimen"),
            y=alt.Y("dominant_topic:N", title=None),
            color=alt.Color("sentiment:N", scale=alt.Scale(
                domain=["Negatif", "Netral", "Positif"],
                range=["#E53E3E", "#718096", "#319795"]
            ), title="Sentimen"),
            tooltip=["dominant_topic", "sentiment", "Jumlah"]
        ).properties(height=320)
        st.altair_chart(stacked_bar, use_container_width=True)
    else:
        st.info("Tidak ada data.")

with vcol4:
    st.subheader("4. Top 7 Kanal Berita Teraktif")
    if total_comments > 0:
        top_channels = filtered_df["channel_title"].value_counts().head(7).reset_index()
        top_channels.columns = ["Kanal", "Jumlah Komentar"]
        
        channel_bar = alt.Chart(top_channels).mark_bar(color="#2B6CB0").encode(
            x=alt.X("Jumlah Komentar:Q"),
            y=alt.Y("Kanal:N", sort="-x", title=None),
            tooltip=["Kanal", "Jumlah Komentar"]
        ).properties(height=320)
        st.altair_chart(channel_bar, use_container_width=True)
    else:
        st.info("Tidak ada data.")

st.divider()


# --- 8. ACTIONABLE INSIGHTS PANEL (MINGGU 4) ---
st.subheader("💡 Actionable Insights & Rekomendasi Pemangku Kepentingan")

i1, i2, i3 = st.columns(3)

with i1:
    st.markdown("""
    <div class='insight-box'>
        <b>1. Pemicu Utama Kemarahan (ISPA & Sekolah)</b><br/>
        Klaster <b>Kabut Asap & Krisis Kesehatan</b> menghasilkan rasio sentimen negatif tertinggi (<b>23,9%</b>). Warga paling sensitif saat dampak karhutla mengancam kesehatan anak-anak dan meliburkan aktivitas sekolah.<br/><br/>
        <i>Rekomendasi</i>: BPBD & Dinkes wajib memprioritaskan posko oksigen gratis dan pembagian masker N95 di pemukiman padat sejak titik api pertama terdeteksi.
    </div>
    """, unsafe_allow_html=True)

with i2:
    st.markdown("""
    <div class='insight-box'>
        <b>2. Sorotan Dominan pada Korporasi Sawit</b><br/>
        Klaster <b>Ekspansi Sawit & Pembakaran Lahan</b> menjadi topik dengan volume terbesar (<b>874 komentar</b>). Publik secara konsisten mengaitkan karhutla dengan dugaan pembukaan lahan konsesi korporasi.<br/><br/>
        <i>Rekomendasi</i>: KLHK perlu mempublikasikan status audit perizinan konsesi perkebunan secara transparan untuk meredam spekulasi liar netizen.
    </div>
    """, unsafe_allow_html=True)

with i3:
    st.markdown("""
    <div class='insight-box'>
        <b>3. Resonansi Tinggi Penyelamatan Satwa</b><br/>
        Video terkait <b>penyelamatan Orangutan dan satwa liar</b> mendapatkan sentimen positif dan engagement likes yang sangat tinggi dari masyarakat.<br/><br/>
        <i>Rekomendasi</i>: Kolaborasi pemerintah dengan pegiat konservasi satwa (seperti BOS Foundation / Kalaweit) dapat meningkatkan partisipasi publik dalam pelaporan titik api.
    </div>
    """, unsafe_allow_html=True)

st.divider()


# --- 9. EXPLORER DATA INTERAKTIF ---
st.subheader("🔍 Penelusuran Komentar Publik")
st.markdown("Cari opini publik secara spesifik berdasarkan kata kunci atau sortir berdasarkan jumlah likes terbanyak.")

search_query = st.text_input("Cari kata dalam komentar:", placeholder="Contoh: sekolah, oksigen, masker, denda, hukum...")
display_df = filtered_df[["channel_title", "video_title", "sentiment", "dominant_topic", "like_count", "comment_text_raw"]]

if search_query:
    display_df = display_df[display_df["comment_text_raw"].str.contains(search_query, case=False, na=False)]

st.dataframe(
    display_df.sort_values(by="like_count", ascending=False),
    use_container_width=True,
    height=320
)

# Tombol Download CSV
csv_data = filtered_df.to_csv(index=False, encoding="utf-8-sig")
st.download_button(
    label="📥 Unduh Data Terfilter (.csv)",
    data=csv_data,
    file_name="WSMA_UAS_Data_Filtered.csv",
    mime="text/csv"
)

st.caption("Dashboard Proyek UAS WSMA 2026 — Universitas Pelita Harapan")
