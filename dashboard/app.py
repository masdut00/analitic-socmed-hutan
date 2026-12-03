"""
Sistem Analisis Komputasional Opini Publik Karhutla Kalimantan
Web and Social Media Analytics (WSMA) - Universitas Pelita Harapan
Kelompok 01 (WSMA_UAS_K01)

Antislop Design System:
- ENERGY: 2 (Presentation-grade clarity, high-contrast editorial research)
- RHYTHM: 2 (Tab-based narrative flow with varied section compositions)
- MOTION: 1 (Static, immediate, zero distracting loops)
"""

import re
from pathlib import Path
import altair as alt
import pandas as pd
import streamlit as st

# --- 1. KONFIGURASI HALAMAN & TEMA PRESENTASI ---
st.set_page_config(
    page_title="Analisis Opini Publik Karhutla Kalimantan | WSMA UPH",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    /* Latar & Container Presentasi */
    .stApp {
        background-color: #FAFAF9;
        color: #0F172A;
    }
    .block-container {
        padding-top: 1.75rem;
        padding-bottom: 2.5rem;
        max-width: 1280px;
    }

    /* Header Editorial */
    .portal-header {
        border-bottom: 2px solid #E2E8F0;
        padding-bottom: 14px;
        margin-bottom: 20px;
    }
    .portal-kicker {
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: #1E3A8A;
        margin-bottom: 4px;
    }
    .portal-title {
        font-size: 28px;
        font-weight: 700;
        color: #0F172A;
        letter-spacing: -0.02em;
        line-height: 1.2;
        margin-bottom: 6px;
    }
    .portal-subtitle {
        font-size: 14px;
        color: #475569;
        line-height: 1.5;
    }

    /* Tab Bar Presentasi */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        border-bottom: 1px solid #CBD5E1;
        margin-bottom: 18px;
    }
    .stTabs [data-baseweb="tab"] {
        font-size: 15px;
        font-weight: 600;
        color: #475569;
        padding: 10px 18px;
        border-radius: 6px 6px 0 0;
        background-color: transparent;
    }
    .stTabs [aria-selected="true"] {
        color: #1E3A8A !important;
        background-color: #FFFFFF !important;
        border-bottom: 3px solid #1E3A8A !important;
    }

    /* Hierarki KPI */
    .hero-kpi {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-top: 4px solid #B91C1C;
        border-radius: 8px;
        padding: 20px 22px;
        margin-bottom: 14px;
    }
    .hero-kpi-label {
        font-size: 13px;
        font-weight: 600;
        color: #475569;
        margin-bottom: 6px;
    }
    .hero-kpi-value {
        font-size: 40px;
        font-weight: 800;
        color: #B91C1C;
        line-height: 1.1;
        margin-bottom: 6px;
    }
    .hero-kpi-note {
        font-size: 13.5px;
        color: #334155;
        line-height: 1.45;
    }

    .mini-kpi-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
        margin-bottom: 16px;
    }
    .mini-kpi {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 14px 16px;
    }
    .mini-kpi-label {
        font-size: 12px;
        font-weight: 600;
        color: #475569;
        margin-bottom: 4px;
    }
    .mini-kpi-value {
        font-size: 22px;
        font-weight: 700;
        color: #0F172A;
        line-height: 1.2;
    }
    .mini-kpi-sub {
        font-size: 12px;
        color: #475569;
        margin-top: 2px;
    }

    /* Kotak Pertanyaan Analitik */
    .question-box {
        background-color: #F1F5F9;
        border: 1px solid #CBD5E1;
        border-radius: 8px;
        padding: 16px 18px;
    }
    .question-label {
        font-size: 12px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #1E3A8A;
        margin-bottom: 4px;
    }
    .question-text {
        font-size: 15px;
        font-weight: 600;
        color: #0F172A;
        line-height: 1.5;
    }

    /* Judul Grafik & Panel */
    .chart-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 18px 20px 10px 20px;
        margin-bottom: 16px;
    }
    .section-title {
        font-size: 17px;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 4px;
    }
    .section-caption {
        font-size: 13px;
        color: #475569;
        margin-bottom: 12px;
        line-height: 1.45;
    }

    /* Kartu Rekomendasi (Prioritas Utama + Pendukung) */
    .rec-priority {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-top: 4px solid #B91C1C;
        border-radius: 8px;
        padding: 20px 22px;
        margin-bottom: 16px;
    }
    .rec-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 18px 20px;
        height: 100%;
    }
    .rec-meta {
        font-size: 12px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 6px;
    }
    .meta-health { color: #B91C1C; }
    .meta-law { color: #1E3A8A; }
    .meta-nature { color: #15803D; }
    .rec-title {
        font-size: 17px;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 8px;
    }
    .rec-body {
        font-size: 14px;
        color: #334155;
        line-height: 1.55;
    }
    .rec-action {
        margin-top: 12px;
        padding-top: 10px;
        border-top: 1px solid #E2E8F0;
        font-size: 13.5px;
        color: #0F172A;
        line-height: 1.5;
    }

    .footer-note {
        margin-top: 24px;
        padding-top: 12px;
        border-top: 1px solid #E2E8F0;
        font-size: 12.5px;
        color: #475569;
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

    st.error("Dataset analisis tidak ditemukan. Pastikan file WSMA_UAS_K01_Dataset_Analisis.csv tersedia di folder dashboard/data/ atau data/processed/.")
    st.stop()


df = load_data()
TOTAL_BASELINE = len(df)


# --- 3. FILTER SIDEBAR (TERLIPAT DEFAULT AGAR LAYAR PRESENTASI LEGA) ---
st.sidebar.markdown("### Parameter Filter Analisis")
st.sidebar.caption("Gunakan panel ini saat demo interaktif untuk menyaring subset data secara langsung.")

sentiment_options = ["Positif", "Netral", "Negatif"]
selected_sentiments = st.sidebar.multiselect(
    "Klasifikasi Sentimen:",
    options=sentiment_options,
    default=sentiment_options,
    help="Pilih satu atau lebih polaritas opini netizen"
)

topic_options = sorted(df["dominant_topic"].dropna().unique().tolist())
selected_topics = st.sidebar.multiselect(
    "Klaster Topik Dominan (LDA):",
    options=topic_options,
    default=topic_options,
    help="Pilih klaster tema diskursus hasil pemodelan topik"
)

channel_options = sorted(df["channel_title"].dropna().unique().tolist())
selected_channels = st.sidebar.multiselect(
    "Sumber Kanal YouTube:",
    options=channel_options,
    default=[],
    help="Biarkan kosong untuk menganalisis seluruh kanal berita"
)

max_likes_val = int(df["like_count"].max()) if not df.empty else 100
min_likes = st.sidebar.slider(
    "Batas Minimum Likes Komentar:",
    min_value=0,
    max_value=max_likes_val,
    value=0,
    step=10 if max_likes_val > 100 else 1,
    help="Saring komentar dengan jumlah dukungan publik minimal"
)

filtered_df = df[
    (df["sentiment"].isin(selected_sentiments)) &
    (df["dominant_topic"].isin(selected_topics)) &
    (df["like_count"] >= min_likes)
]

if selected_channels:
    filtered_df = filtered_df[filtered_df["channel_title"].isin(selected_channels)]

total_filtered = len(filtered_df)
total_videos = filtered_df["video_id"].nunique() if total_filtered > 0 else 0
total_channels = filtered_df["channel_title"].nunique() if total_filtered > 0 else 0
neg_count = int((filtered_df["sentiment"] == "Negatif").sum()) if total_filtered > 0 else 0
pos_count = int((filtered_df["sentiment"] == "Positif").sum()) if total_filtered > 0 else 0
neu_count = int((filtered_df["sentiment"] == "Netral").sum()) if total_filtered > 0 else 0
neg_ratio = (neg_count / total_filtered * 100) if total_filtered > 0 else 0.0
pos_ratio = (pos_count / total_filtered * 100) if total_filtered > 0 else 0.0
total_likes = int(filtered_df["like_count"].sum()) if total_filtered > 0 else 0


# --- 4. HEADER PORTAL PRESENTASI ---
filter_status = (
    f"Menampilkan seluruh {TOTAL_BASELINE:,} komentar"
    if total_filtered == TOTAL_BASELINE
    else f"Filter aktif: {total_filtered:,} dari {TOTAL_BASELINE:,} komentar"
)

st.markdown(f"""
<div class='portal-header'>
    <div class='portal-kicker'>Proyek UAS Web & Social Media Analytics (WSMA) | Kelompok 01 UPH</div>
    <div class='portal-title'>Persepsi Publik atas Kebakaran Hutan dan Lahan Kalimantan</div>
    <div class='portal-subtitle'>
        Analisis sentimen leksikon dan pemodelan topik LDA pada komentar berita YouTube ({filter_status}).
        Dosen Pengampu: Theodorus Pratama, S.Kom., M.Kom.
    </div>
</div>
""", unsafe_allow_html=True)


# --- 5. NAVIGASI TAB PRESENTASI ---
tab_summary, tab_analysis, tab_rec, tab_explore = st.tabs([
    "1. Ringkasan Eksekutif",
    "2. Analisis Sentimen & Topik",
    "3. Rekomendasi Strategis",
    "4. Eksplorasi Data"
])


# ==============================================================================
# TAB 1: RINGKASAN EKSEKUTIF
# ==============================================================================
with tab_summary:
    if total_filtered == 0:
        st.warning("Tidak ada data yang memenuhi kriteria filter saat ini. Buka panel filter di kiri dan longgarkan pilihan sentimen, topik, atau batas likes.")
    else:
        col_left, col_right = st.columns([1.15, 1.0], gap="large")

        with col_left:
            st.markdown(f"""
            <div class='hero-kpi'>
                <div class='hero-kpi-label'>Temuan Utama: Rasio Sentimen Negatif</div>
                <div class='hero-kpi-value'>{neg_ratio:.1f}%</div>
                <div class='hero-kpi-note'>
                    Sebanyak <b>{neg_count:,}</b> dari <b>{total_filtered:,}</b> komentar bernada negatif
                    (dibandingkan {pos_count:,} komentar positif atau {pos_ratio:.1f}% dan {neu_count:,} netral).
                </div>
            </div>

            <div class='mini-kpi-grid'>
                <div class='mini-kpi'>
                    <div class='mini-kpi-label'>Komentar Dianalisis</div>
                    <div class='mini-kpi-value'>{total_filtered:,}</div>
                    <div class='mini-kpi-sub'>{(total_filtered / TOTAL_BASELINE * 100):.1f}% dari baseline</div>
                </div>
                <div class='mini-kpi'>
                    <div class='mini-kpi-label'>Cakupan Liputan</div>
                    <div class='mini-kpi-value'>{total_videos} Video</div>
                    <div class='mini-kpi-sub'>Dari {total_channels} kanal berita</div>
                </div>
                <div class='mini-kpi'>
                    <div class='mini-kpi-label'>Akumulasi Likes</div>
                    <div class='mini-kpi-value'>{total_likes:,}</div>
                    <div class='mini-kpi-sub'>Total atensi audiens</div>
                </div>
            </div>

            <div class='question-box'>
                <div class='question-label'>Pertanyaan Analitik Utama</div>
                <div class='question-text'>
                    Bagaimana polaritas sentimen publik serta klaster isu dominan masyarakat Indonesia terhadap liputan kebakaran hutan dan lahan Kalimantan di YouTube?
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col_right:
            st.markdown("""
            <div class='chart-card'>
                <div class='section-title'>Proporsi Polaritas Opini Publik</div>
                <div class='section-caption'>Distribusi sentimen leksikon bahasa Indonesia dengan pembalikan negasi. Angka persentase tampil langsung agar mudah dibaca saat presentasi.</div>
            """, unsafe_allow_html=True)

            sent_df = filtered_df["sentiment"].value_counts().reset_index()
            sent_df.columns = ["Sentimen", "Volume"]
            sent_df["Persentase"] = (sent_df["Volume"] / total_filtered * 100).round(1)
            sent_df["Label"] = sent_df.apply(
                lambda r: f"{r['Sentimen']}: {r['Persentase']:.1f}% ({int(r['Volume']):,})",
                axis=1
            )

            color_scale = alt.Scale(
                domain=["Negatif", "Netral", "Positif"],
                range=["#B91C1C", "#64748B", "#15803D"]
            )

            base_donut = alt.Chart(sent_df).encode(
                theta=alt.Theta(field="Volume", type="quantitative", stack=True),
                color=alt.Color(
                    field="Sentimen",
                    type="nominal",
                    scale=color_scale,
                    legend=alt.Legend(title="Polaritas", orient="bottom", labelFontSize=13, titleFontSize=13)
                ),
                tooltip=[
                    alt.Tooltip("Sentimen:N"),
                    alt.Tooltip("Volume:Q", format=","),
                    alt.Tooltip("Persentase:Q", format=".1f", title="Porsi (%)")
                ]
            )

            donut_arc = base_donut.mark_arc(innerRadius=68, outerRadius=125, stroke="#FFFFFF", strokeWidth=2)
            sent_df["PctText"] = sent_df["Persentase"].map(lambda x: f"{x:.1f}%")
            donut_text = alt.Chart(sent_df).mark_text(
                radius=146,
                fontSize=13,
                fontWeight="bold",
                color="#0F172A"
            ).encode(
                theta=alt.Theta(field="Volume", type="quantitative", stack=True),
                text=alt.Text("PctText:N")
            )

            donut_chart = (donut_arc + donut_text).properties(height=340).configure_view(strokeWidth=0)
            st.altair_chart(donut_chart, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)


# ==============================================================================
# TAB 2: ANALISIS SENTIMEN & TOPIK
# ==============================================================================
with tab_analysis:
    if total_filtered == 0:
        st.warning("Tidak ada data yang memenuhi kriteria filter saat ini. Buka panel filter di kiri untuk mengembalikan data.")
    else:
        c_top1, c_top2 = st.columns([1.2, 1.0], gap="large")

        with c_top1:
            st.markdown("""
            <div class='chart-card'>
                <div class='section-title'>Klaster Isu yang Paling Banyak Dibicarakan (LDA)</div>
                <div class='section-caption'>Peringkat volume percakapan berdasarkan 4 klaster topik laten beserta porsinya terhadap total komentar.</div>
            """, unsafe_allow_html=True)

            topic_summary = filtered_df["dominant_topic"].value_counts().reset_index()
            topic_summary.columns = ["Topik", "Volume"]
            topic_summary["Label"] = topic_summary["Volume"].map(
                lambda v: f"{int(v):,} ({v / total_filtered * 100:.1f}%)"
            )

            max_topic_vol = int(topic_summary["Volume"].max()) if not topic_summary.empty else 10
            base_topic = alt.Chart(topic_summary).encode(
                x=alt.X(
                    "Volume:Q",
                    title="Jumlah Komentar",
                    scale=alt.Scale(domain=[0, max_topic_vol * 1.28]),
                    axis=alt.Axis(labelFontSize=12, titleFontSize=12)
                ),
                y=alt.Y(
                    "Topik:N",
                    sort="-x",
                    title=None,
                    axis=alt.Axis(labelLimit=260, labelFontSize=12.5)
                ),
                tooltip=[
                    alt.Tooltip("Topik:N"),
                    alt.Tooltip("Volume:Q", format=",")
                ]
            )

            topic_bars = base_topic.mark_bar(color="#1E3A8A", cornerRadiusEnd=4, height=28)
            topic_labels = base_topic.mark_text(
                align="left",
                baseline="middle",
                dx=6,
                fontSize=12.5,
                fontWeight="bold",
                color="#0F172A"
            ).encode(text="Label:N")

            st.altair_chart(
                (topic_bars + topic_labels).properties(height=270).configure_view(strokeWidth=0),
                use_container_width=True
            )
            st.markdown("</div>", unsafe_allow_html=True)

        with c_top2:
            st.markdown("""
            <div class='chart-card'>
                <div class='section-title'>6 Kanal Berita dengan Interaksi Terbanyak</div>
                <div class='section-caption'>Media massa YouTube yang paling banyak memicu respons komentar netizen.</div>
            """, unsafe_allow_html=True)

            channel_lead = filtered_df["channel_title"].value_counts().head(6).reset_index()
            channel_lead.columns = ["Kanal", "Volume"]
            channel_lead["Label"] = channel_lead["Volume"].map(lambda v: f"{int(v):,}")

            max_ch_vol = int(channel_lead["Volume"].max()) if not channel_lead.empty else 10
            base_ch = alt.Chart(channel_lead).encode(
                x=alt.X(
                    "Volume:Q",
                    title="Jumlah Komentar",
                    scale=alt.Scale(domain=[0, max_ch_vol * 1.2]),
                    axis=alt.Axis(labelFontSize=12, titleFontSize=12)
                ),
                y=alt.Y(
                    "Kanal:N",
                    sort="-x",
                    title=None,
                    axis=alt.Axis(labelLimit=180, labelFontSize=12.5)
                ),
                tooltip=["Kanal:N", alt.Tooltip("Volume:Q", format=",")]
            )

            ch_bars = base_ch.mark_bar(color="#334155", cornerRadiusEnd=4, height=24)
            ch_labels = base_ch.mark_text(
                align="left",
                baseline="middle",
                dx=6,
                fontSize=12.5,
                fontWeight="bold",
                color="#0F172A"
            ).encode(text="Label:N")

            st.altair_chart(
                (ch_bars + ch_labels).properties(height=270).configure_view(strokeWidth=0),
                use_container_width=True
            )
            st.markdown("</div>", unsafe_allow_html=True)

        # Baris bawah full-width: Analisis Silang Sentimen x Topik
        cross_data = filtered_df.groupby(["dominant_topic", "sentiment"]).size().reset_index(name="Volume")
        topic_totals = cross_data.groupby("dominant_topic")["Volume"].transform("sum")
        cross_data["Pct"] = (cross_data["Volume"] / topic_totals * 100).round(1)
        cross_data["PctLabel"] = cross_data["Pct"].map(lambda p: f"{p:.1f}%" if p >= 8.0 else "")

        neg_share = cross_data[cross_data["sentiment"] == "Negatif"].sort_values("Pct", ascending=False)
        if not neg_share.empty:
            top_neg_topic = neg_share.iloc[0]["dominant_topic"]
            top_neg_pct = neg_share.iloc[0]["Pct"]
            cross_caption = (
                f"Proporsi sentimen di setiap klaster isu. Klaster <b>{top_neg_topic}</b> mencatat rasio sentimen negatif tertinggi sebesar <b>{top_neg_pct:.1f}%</b>."
            )
        else:
            cross_caption = "Matriks proporsi sentimen (Negatif, Netral, Positif) pada setiap klaster topik."

        st.markdown(f"""
        <div class='chart-card'>
            <div class='section-title'>Analisis Silang: Klaster Mana yang Paling Memicu Keluhan?</div>
            <div class='section-caption'>{cross_caption}</div>
        """, unsafe_allow_html=True)

        # Urutkan topik berdasarkan volume total agar konsisten
        topic_order = topic_summary["Topik"].tolist()
        sentiment_order = {"Negatif": 0, "Netral": 1, "Positif": 2}
        cross_data["SentOrder"] = cross_data["sentiment"].map(sentiment_order)

        stacked_bars = alt.Chart(cross_data).mark_bar(height=30).encode(
            x=alt.X(
                "Volume:Q",
                stack="normalize",
                axis=alt.Axis(format="%", labelFontSize=12, titleFontSize=12),
                title="Komposisi Sentimen (%)"
            ),
            y=alt.Y(
                "dominant_topic:N",
                sort=topic_order,
                title=None,
                axis=alt.Axis(labelLimit=280, labelFontSize=12.5)
            ),
            color=alt.Color(
                "sentiment:N",
                scale=alt.Scale(
                    domain=["Negatif", "Netral", "Positif"],
                    range=["#B91C1C", "#64748B", "#15803D"]
                ),
                legend=alt.Legend(title="Sentimen", orient="bottom", labelFontSize=13, titleFontSize=13)
            ),
            order=alt.Order("SentOrder:Q"),
            tooltip=[
                alt.Tooltip("dominant_topic:N", title="Topik"),
                alt.Tooltip("sentiment:N", title="Sentimen"),
                alt.Tooltip("Volume:Q", format=","),
                alt.Tooltip("Pct:Q", format=".1f", title="Porsi (%)")
            ]
        )

        # Hitung posisi tengah label persentase untuk bar normalized
        cross_sorted = cross_data.sort_values(["dominant_topic", "SentOrder"]).copy()
        cross_sorted["cum_pct"] = cross_sorted.groupby("dominant_topic")["Pct"].cumsum()
        cross_sorted["mid_x"] = (cross_sorted["cum_pct"] - cross_sorted["Pct"] / 2) / 100.0

        stacked_labels = alt.Chart(cross_sorted).mark_text(
            fontSize=12,
            fontWeight="bold",
            color="#FFFFFF"
        ).encode(
            x=alt.X("mid_x:Q"),
            y=alt.Y("dominant_topic:N", sort=topic_order),
            text=alt.Text("PctLabel:N")
        )

        st.altair_chart(
            (stacked_bars + stacked_labels).properties(height=260).configure_view(strokeWidth=0),
            use_container_width=True
        )
        st.markdown("</div>", unsafe_allow_html=True)


# ==============================================================================
# TAB 3: REKOMENDASI STRATEGIS
# ==============================================================================
with tab_rec:
    # Hitung metrik nyata dari baseline dataset agar klaim angka selalu akurat (R-17)
    def topic_stats(keyword):
        sub = df[df["dominant_topic"].str.contains(keyword, case=False, na=False)]
        if sub.empty:
            return 0, 0.0, 0.0, 0.0
        n = len(sub)
        share = n / TOTAL_BASELINE * 100
        neg_p = (sub["sentiment"] == "Negatif").mean() * 100
        pos_p = (sub["sentiment"] == "Positif").mean() * 100
        return n, share, neg_p, pos_p

    n_ispa, _, neg_ispa, _ = topic_stats("Kabut Asap|ISPA")
    n_sawit, share_sawit, _, _ = topic_stats("Sawit|Pembakaran")
    n_satwa, _, _, pos_satwa = topic_stats("Satwa|Orangutan|Konservasi")

    st.markdown(f"""
    <div class='rec-priority'>
        <div class='rec-meta meta-health'>Prioritas Utama | Kesehatan & Edukasi (BPBD & Dinkes)</div>
        <div class='rec-title'>Penanganan Darurat ISPA Anak dan Ruang Belajar Terdampak Kabut Asap</div>
        <div class='rec-body'>
            Klaster <b>Dampak Kabut Asap & ISPA</b> ({n_ispa:,} komentar) mencatat rasio sentimen negatif tertinggi sebesar <b>{neg_ispa:.1f}%</b>.
            Keluhan publik memuncak ketika kabut asap melumpuhkan aktivitas sekolah dan mengancam kesehatan pernapasan anak-anak.
        </div>
        <div class='rec-action'>
            <b>Langkah Konkret:</b> Aktivasi ruang oksigen bersih gratis di balai pertemuan kelurahan dan percepatan distribusi masker/respirator N95 begitu indeks ISPU memasuki level tidak sehat.
        </div>
    </div>
    """, unsafe_allow_html=True)

    rec_col1, rec_col2 = st.columns(2, gap="large")

    with rec_col1:
        st.markdown(f"""
        <div class='rec-card'>
            <div class='rec-meta meta-law'>Regulasi & Penegakan Hukum (KLHK)</div>
            <div class='rec-title'>Transparansi Audit Konsesi Sawit</div>
            <div class='rec-body'>
                Klaster <b>Ekspansi Sawit & Pembakaran Lahan</b> mendominasi percakapan dengan porsi <b>{share_sawit:.1f}%</b> ({n_sawit:,} komentar).
                Opini netizen secara konsisten mengaitkan kebakaran lahan dengan motif pembukaan perkebunan.
            </div>
            <div class='rec-action'>
                <b>Langkah Konkret:</b> Publikasikan daftar perusahaan konsesi yang disegel serta progres penuntutan pidana korporasi secara berkala untuk memulihkan kepercayaan publik.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with rec_col2:
        st.markdown(f"""
        <div class='rec-card'>
            <div class='rec-meta meta-nature'>Konservasi & Partisipasi Publik (BKSDA & Pemda)</div>
            <div class='rec-title'>Sinergi Perlindungan Satwa Endemik</div>
            <div class='rec-body'>
                Liputan penyelamatan Orangutan Kalimantan dan satwa terdampak api ({n_satwa:,} komentar) mencatat apresiasi positif sebesar <b>{pos_satwa:.1f}%</b> serta interaksi <i>likes</i> yang tinggi.
            </div>
            <div class='rec-action'>
                <b>Langkah Konkret:</b> Bangun kanal pelaporan titik api bersama lembaga konservasi independen untuk mengonversi empati publik menjadi mitigasi dini berbasis masyarakat.
            </div>
        </div>
        """, unsafe_allow_html=True)


# ==============================================================================
# TAB 4: EKSPLORASI DATA
# ==============================================================================
with tab_explore:
    if total_filtered == 0:
        st.info("Tidak ada komentar pada filter saat ini. Buka panel sidebar di sebelah kiri dan sesuaikan pilihan sentimen, topik, atau batas likes.")
    else:
        col_search, col_sort = st.columns([2.2, 1.0], gap="medium")
        with col_search:
            search_input = st.text_input(
                "Cari kata kunci komentar:",
                placeholder="Contoh: sekolah, ispa, masker, denda, sawit, orangutan..."
            )
        with col_sort:
            sort_option = st.selectbox(
                "Urutkan berdasarkan:",
                options=["Likes Tertinggi", "Sentimen Negatif Dulu", "Sentimen Positif Dulu"]
            )

        display_cols = ["channel_title", "video_title", "sentiment", "dominant_topic", "like_count", "comment_text_raw"]
        table_df = filtered_df[display_cols].copy()

        if search_input.strip():
            table_df = table_df[table_df["comment_text_raw"].str.contains(search_input, case=False, na=False)]

        if table_df.empty:
            st.info(
                f"Tidak ditemukan komentar yang memuat kata kunci '{search_input}'. "
                "Hapus kata kunci atau coba kata lain seperti 'asap', 'hutan', atau 'bakar'."
            )
        else:
            if sort_option == "Likes Tertinggi":
                table_df = table_df.sort_values(by="like_count", ascending=False)
            elif sort_option == "Sentimen Negatif Dulu":
                order_map = {"Negatif": 0, "Netral": 1, "Positif": 2}
                table_df = table_df.assign(_o=table_df["sentiment"].map(order_map)).sort_values(
                    by=["_o", "like_count"], ascending=[True, False]
                ).drop(columns=["_o"])
            else:
                order_map = {"Positif": 0, "Netral": 1, "Negatif": 2}
                table_df = table_df.assign(_o=table_df["sentiment"].map(order_map)).sort_values(
                    by=["_o", "like_count"], ascending=[True, False]
                ).drop(columns=["_o"])

            st.caption(f"Menampilkan {len(table_df):,} komentar yang cocok.")
            st.dataframe(
                table_df.rename(columns={
                    "channel_title": "Kanal Berita",
                    "video_title": "Judul Video",
                    "sentiment": "Sentimen",
                    "dominant_topic": "Klaster Topik",
                    "like_count": "Likes",
                    "comment_text_raw": "Teks Komentar"
                }),
                use_container_width=True,
                height=380
            )

            csv_bytes = table_df.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig")
            st.download_button(
                label="Unduh Data Hasil Filter (CSV)",
                data=csv_bytes,
                file_name="WSMA_Karhutla_Data_Filtered.csv",
                mime="text/csv",
                help="Ekspor baris data yang sedang tampil ke format CSV"
            )

st.markdown(
    "<div class='footer-note'>Sistem Analisis Komputasional WSMA 2026 | Program Studi Sistem Informasi, Universitas Pelita Harapan.</div>",
    unsafe_allow_html=True
)
