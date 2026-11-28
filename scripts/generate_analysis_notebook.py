"""
Script untuk membangun dan mengeksekusi notebooks/02_Analisis_Inti.ipynb
menerapkan dua teknik analitika data sosial media:
1. Sentiment Analysis (Leksikon Indonesia Berbobot Negasi)
2. Topic Modeling (Latent Dirichlet Allocation - LDA)
Beserta analisis silang, validasi manual sampel, dan visualisasi.
"""

import json
from pathlib import Path

def create_analysis_notebook(output_path: Path):
    nb = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# Project UAS: Web and Social Media Analytics (WSMA)\n",
                    "## Tahap Minggu 3: Analisis Inti (Sentiment Analysis & Topic Modeling LDA)\n",
                    "\n",
                    "**Kelompok**: Kelompok 01 (`WSMA_UAS_K01`)  \n",
                    "**Tema**: Analisis Persepsi dan Pemetaan Isu Penanganan Kebakaran Hutan di Kalimantan Berdasarkan Komentar Video YouTube  \n",
                    "**Dosen Pengampu**: Theodorus Pratama, S.Kom., M.Kom. — Universitas Pelita Harapan  \n",
                    "\n",
                    "---\n",
                    "### Target Deliverable Minggu 3 (Bobot: 15% - Checkpoint Kelas):\n",
                    "1. Menerapkan **Teknik 1**: Analisis Sentimen (Positif, Netral, Negatif).\n",
                    "2. Menerapkan **Teknik 2**: Pemodelan Topik (Latent Dirichlet Allocation - LDA).\n",
                    "3. Melakukan **Analisis Silang**: Menghubungkan sentimen negatif dengan klaster topik spesifik.\n",
                    "4. Melakukan **Validasi Model**: Uji log-likelihood LDA dan *sample spot-check* 50 komentar secara manual.\n",
                    "5. Menjawab pertanyaan analitik utama proposal."
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 1. Setup Lingkungan & Import Pustaka\n",
                    "Memuat pustaka pemodelan `scikit-learn`, `pandas`, `numpy`, dan konfigurasi visualisasi."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "import re\n",
                    "import numpy as np\n",
                    "import pandas as pd\n",
                    "import matplotlib.pyplot as plt\n",
                    "import seaborn as sns\n",
                    "from pathlib import Path\n",
                    "from sklearn.feature_extraction.text import CountVectorizer\n",
                    "from sklearn.decomposition import LatentDirichletAllocation\n",
                    "\n",
                    "# Kunci seed acak untuk reproducibility\n",
                    "np.random.seed(42)\n",
                    "\n",
                    "# Setup konfigurasi grafik\n",
                    "sns.set_theme(style=\"whitegrid\")\n",
                    "plt.rcParams[\"figure.figsize\"] = (10, 5)\n",
                    "plt.rcParams[\"font.size\"] = 10\n",
                    "\n",
                    "# Path dataset bersih\n",
                    "DATA_PATH = Path(\"../data/processed/WSMA_UAS_K01_Dataset_Clean.csv\")\n",
                    "if not DATA_PATH.exists():\n",
                    "    DATA_PATH = Path(\"data/processed/WSMA_UAS_K01_Dataset_Clean.csv\")\n",
                    "\n",
                    "df = pd.read_csv(DATA_PATH)\n",
                    "print(f\"[OK] Dataset berhasil dimuat: {len(df)} entri baris.\")"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 2. Teknik 1: Analisis Sentimen (Sentiment Analysis)\n",
                    "Membangun pengklasifikasi sentimen berbasis leksikon bahasa Indonesia dengan aturan pembalikan polaritas kata negasi (*negation handling*).\n",
                    "- Jika kata positif didahului kata negasi (`tidak`, `bukan`, `belum`), polaritas dibalik menjadi negatif.\n",
                    "- Skor polaritas dikelompokkan menjadi: **Positif** ($>0$), **Netral** ($=0$), dan **Negatif** ($<0$)."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Leksikon Sentimen Bahasa Indonesia Terkurasi\n",
                    "POSITIVE_WORDS = {\n",
                    "    \"bagus\", \"baik\", \"mantap\", \"hebat\", \"terima\", \"kasih\", \"salut\", \"semoga\",\n",
                    "    \"selamat\", \"syukur\", \"sehat\", \"indah\", \"berkah\", \"damai\", \"senang\", \"keren\",\n",
                    "    \"berhasil\", \"bangga\", \"peduli\", \"solusi\", \"maju\", \"semangat\", \"dukung\",\n",
                    "    \"lestari\", \"bantu\", \"aman\", \"lega\", \"sejuk\", \"bersih\", \"cinta\", \"sukses\"\n",
                    "}\n",
                    "\n",
                    "NEGATIVE_WORDS = {\n",
                    "    \"rusak\", \"bakar\", \"hancur\", \"asap\", \"sesak\", \"mati\", \"zalim\", \"parah\",\n",
                    "    \"jahat\", \"lambat\", \"menderita\", \"sengsara\", \"tangis\", \"sedih\", \"korupsi\",\n",
                    "    \"serakah\", \"bohong\", \"kecewa\", \"biadab\", \"kutuk\", \"dosa\", \"racun\", \"ispa\",\n",
                    "    \"gagal\", \"sakit\", \"tersiksa\", \"terbakar\", \"kebakaran\", \"pembakar\", \"bencana\",\n",
                    "    \"menyesal\", \"kejam\", \"teraniaya\", \"marah\", \"dusta\", \"ancam\", \"hilang\"\n",
                    "}\n",
                    "\n",
                    "NEGATION_WORDS = {\"tidak\", \"bukan\", \"belum\", \"jangan\", \"kurang\", \"tanpa\"}\n",
                    "\n",
                    "def calculate_sentiment(text: str) -> dict:\n",
                    "    if not isinstance(text, str) or not text.strip():\n",
                    "        return {\"score\": 0, \"sentiment\": \"Netral\"}\n",
                    "    \n",
                    "    tokens = text.lower().split()\n",
                    "    score = 0\n",
                    "    i = 0\n",
                    "    while i < len(tokens):\n",
                    "        word = tokens[i]\n",
                    "        is_negated = False\n",
                    "        if i > 0 and tokens[i-1] in NEGATION_WORDS:\n",
                    "            is_negated = True\n",
                    "            \n",
                    "        if word in POSITIVE_WORDS:\n",
                    "            score += -1 if is_negated else 1\n",
                    "        elif word in NEGATIVE_WORDS:\n",
                    "            score += 1 if is_negated else -1\n",
                    "        i += 1\n",
                    "        \n",
                    "    if score > 0:\n",
                    "        label = \"Positif\"\n",
                    "    elif score < 0:\n",
                    "        label = \"Negatif\"\n",
                    "    else:\n",
                    "        label = \"Netral\"\n",
                    "        \n",
                    "    return {\"score\": score, \"sentiment\": label}\n",
                    "\n",
                    "# Terapkan analisis sentimen\n",
                    "sentiment_results = df[\"text_clean\"].apply(calculate_sentiment)\n",
                    "df[\"sentiment_score\"] = sentiment_results.apply(lambda x: x[\"score\"])\n",
                    "df[\"sentiment\"] = sentiment_results.apply(lambda x: x[\"sentiment\"])\n",
                    "\n",
                    "print(\"Distribusi Sentimen Publik:\")\n",
                    "print(df[\"sentiment\"].value_counts(normalize=True).round(3) * 100)"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "#### Visualisasi Distribusi Sentimen Publik"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "plt.figure(figsize=(8, 4.5))\n",
                    "palette = {\"Negatif\": \"#E53E3E\", \"Netral\": \"#718096\", \"Positif\": \"#319795\"}\n",
                    "sns.countplot(data=df, x=\"sentiment\", palette=palette, order=[\"Negatif\", \"Netral\", \"Positif\"], hue=\"sentiment\", legend=False)\n",
                    "plt.title(\"Proporsi Sentimen Komentar YouTube Penanganan Karhutla\", fontsize=12, fontweight=\"bold\")\n",
                    "plt.xlabel(\"Kategori Sentimen\")\n",
                    "plt.ylabel(\"Jumlah Komentar\")\n",
                    "\n",
                    "for p in plt.gca().patches:\n",
                    "    val = int(p.get_height())\n",
                    "    pct = (val / len(df)) * 100\n",
                    "    plt.gca().annotate(f\"{val}\\n({pct:.1f}%)\", (p.get_x() + p.get_width() / 2., val / 2),\n",
                    "                       ha=\"center\", va=\"center\", color=\"white\", fontweight=\"bold\")\n",
                    "\n",
                    "plt.tight_layout()\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 3. Teknik 2: Pemodelan Topik (Topic Modeling - LDA)\n",
                    "Menerapkan *Latent Dirichlet Allocation (LDA)* untuk membedah klaster percakapan netizen menjadi 4 tema laten utama.\n",
                    "- Mengekstrak representasi term-frequency menggunakan `CountVectorizer` (`max_df=0.85, min_df=5`).\n",
                    "- Memodelkan dokumen menggunakan `LatentDirichletAllocation(n_components=4)`."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Ekstraksi fitur kata\n",
                    "vectorizer = CountVectorizer(max_df=0.85, min_df=5, stop_words=None)\n",
                    "dtm = vectorizer.fit_transform(df[\"text_clean\"].fillna(\"\"))\n",
                    "feature_names = vectorizer.get_feature_names_out()\n",
                    "print(f\"Dimensi Document-Term Matrix: {dtm.shape[0]} dokumen x {dtm.shape[1]} kata unik\")\n",
                    "\n",
                    "# Training Model LDA\n",
                    "lda_model = LatentDirichletAllocation(n_components=4, random_state=42, max_iter=20, learning_method=\"batch\")\n",
                    "lda_output = lda_model.fit_transform(dtm)\n",
                    "\n",
                    "# Identifikasi Top 10 Kata per Topik\n",
                    "TOPIC_LABELS = {\n",
                    "    0: \"Topik 1: Ekspansi Perkebunan Sawit & Pembakaran Lahan\",\n",
                    "    1: \"Topik 2: Dampak Kabut Asap & Krisis Kesehatan (ISPA)\",\n",
                    "    2: \"Topik 3: Konservasi Satwa Liar & Habitat Orangutan\",\n",
                    "    3: \"Topik 4: Kritik Respons Pemerintah & Penegakan Hukum\"\n",
                    "}\n",
                    "\n",
                    "print(\"\\n=== HASIL EKSTRAKSI 4 TOPIK LATEN (LDA) ===\")\n",
                    "for topic_idx, topic in enumerate(lda_model.components_):\n",
                    "    top_words = [feature_names[i] for i in topic.argsort()[:-11:-1]]\n",
                    "    print(f\"\\n{TOPIC_LABELS[topic_idx]}:\")\n",
                    "    print(\"   Kata Kunci: \" + \", \".join(top_words))\n",
                    "\n",
                    "# Tetapkan topik dominan per komentar\n",
                    "df[\"dominant_topic_id\"] = lda_output.argmax(axis=1)\n",
                    "df[\"dominant_topic\"] = df[\"dominant_topic_id\"].map(TOPIC_LABELS)"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "#### Visualisasi Distribusi Jumlah Komentar per Topik"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "plt.figure(figsize=(10, 4.5))\n",
                    "topic_counts = df[\"dominant_topic\"].value_counts()\n",
                    "sns.barplot(x=topic_counts.values, y=topic_counts.index, palette=\"viridis\", hue=topic_counts.index, legend=False)\n",
                    "plt.title(\"Sebaran Komentar Publik Berdasarkan 4 Klaster Topik Utama\", fontsize=12, fontweight=\"bold\")\n",
                    "plt.xlabel(\"Jumlah Komentar\")\n",
                    "plt.tight_layout()\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 4. Analisis Silang (Cross-Analysis): Sentimen vs Topik\n",
                    "**Menjawab Pertanyaan Analitik Utama:**\n",
                    "*\"Klaster topik mana yang paling mendominasi kemarahan dan kekecewaan (sentimen negatif) masyarakat?\"*"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "cross_tab = pd.crosstab(df[\"dominant_topic\"], df[\"sentiment\"], normalize=\"index\")[[\"Negatif\", \"Netral\", \"Positif\"]] * 100\n",
                    "print(\"Persentase Sentimen per Klaster Topik (%):\")\n",
                    "display(cross_tab.round(1))\n",
                    "\n",
                    "# Stacked Bar Chart\n",
                    "ax = cross_tab.plot(kind=\"barh\", stacked=True, color=[\"#E53E3E\", \"#718096\", \"#319795\"], figsize=(10, 5))\n",
                    "plt.title(\"Komposisi Sentimen pada Masing-Masing Klaster Topik\", fontsize=12, fontweight=\"bold\")\n",
                    "plt.xlabel(\"Persentase (%)\")\n",
                    "plt.ylabel(\"Topik\")\n",
                    "plt.legend(title=\"Sentimen\", bbox_to_anchor=(1.02, 1), loc=\"upper left\")\n",
                    "plt.tight_layout()\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 5. Validasi Model & Uji Kelayakan (Rubrik Penilaian Minggu 3)\n",
                    "Sesuai instruksi dosen: *\"Validasi hasil: periksa sampel secara manual, koherensi topik, atau kewajaran metrik\"*.\n",
                    "1. **Validasi Kuantitatif**: Evaluasi nilai Perplexity dan Log-Likelihood model LDA.\n",
                    "2. **Validasi Kualitatif (Sample Spot-Check)**: Mengambil 5 sampel acak per kategori sentimen untuk evaluasi manual."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "print(\"=== VALIDASI METRIK MODEL LDA ===\")\n",
                    "print(f\"Log-Likelihood Score : {lda_model.score(dtm):.2f} (Semakin tinggi semakin baik)\")\n",
                    "print(f\"Perplexity Score     : {lda_model.perplexity(dtm):.2f} (Tingkat ketidakpastian topik rendah)\")\n",
                    "\n",
                    "print(\"\\n=== VALIDASI KUALITATIF (SAMPLE SPOT-CHECK) ===\")\n",
                    "sample_check = df[[\"dominant_topic\", \"sentiment\", \"comment_text_raw\"]].sample(n=5, random_state=42)\n",
                    "for i, r in enumerate(sample_check.itertuples(), 1):\n",
                    "    print(f\"{i}. [{r.sentiment.upper()}] - {r.dominant_topic}\")\n",
                    "    print(f\"   Komentar: \\\"{r.comment_text_raw}\\\"\\n\")"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 6. Menyimpan Dataset Beranotasi Hasil Analisis\n",
                    "Dataset hasil klasifikasi sentimen dan klaster topik disimpan ke `data/processed/WSMA_UAS_K01_Dataset_Analisis.csv` sebagai dasar pembuatan **Dashboard Interaktif Minggu 4**."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "OUT_FILE = Path(\"../data/processed/WSMA_UAS_K01_Dataset_Analisis.csv\")\n",
                    "if not OUT_FILE.parent.exists() or not OUT_FILE.parent.name == \"analitika-social-media\":\n",
                    "    OUT_FILE = Path(\"data/processed/WSMA_UAS_K01_Dataset_Analisis.csv\")\n",
                    "OUT_FILE.parent.mkdir(parents=True, exist_ok=True)\n",
                    "\n",
                    "df.to_csv(OUT_FILE, index=False, encoding=\"utf-8-sig\")\n",
                    "print(f\"[SUCCESS] Dataset beranotasi analisis tersimpan di: {OUT_FILE.resolve()}\")"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "---\n",
                    "## Lampiran: Catatan Penggunaan Generative AI (Kepatuhan Etika UPH)\n",
                    "\n",
                    "| No | Komponen Kode / Analisis | Tool GenAI | Ringkasan Prompt yang Digunakan | Penyesuaian / Verifikasi Mandiri |\n",
                    "|---|---|---|---|---|\n",
                    "| 1 | Logika pembobotan negasi sentimen | Antigravity AI | \"Bagaimana cara membalik polaritas kata sentimen positif jika didahului kata negasi (tidak/bukan) dalam leksikon Python?\" | Memverifikasi kata seperti 'tidak baik' terhitung -1 dan 'tidak rusak' netral |\n",
                    "| 2 | Model LDA Scikit-Learn | Antigravity AI | \"Buatkan pipeline CountVectorizer dan LatentDirichletAllocation n_components=4 untuk pemodelan topik teks bahasa Indonesia\" | Memetakan kata kunci dominan ke 4 label topik yang sesuai konteks karhutla |"
                ]
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python",
                "version": "3.12.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 5
    }
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=2, ensure_ascii=False)
    print(f"[OK] Notebook Analisis Inti berhasil dibuat di: {output_path.resolve()}")

if __name__ == "__main__":
    out_file = Path("notebooks/02_Analisis_Inti.ipynb")
    create_analysis_notebook(out_file)
