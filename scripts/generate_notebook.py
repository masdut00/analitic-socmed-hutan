"""
Script untuk meng-generate notebooks/01_EDA_dan_Preprocessing.ipynb
secara terstruktur dan terstandarisasi sesuai rubrik UAS WSMA UPH.
Diperbarui untuk membaca dataset penuh (2.920 entri) dan stopwords yang lebih matang.
"""

import json
from pathlib import Path

def create_eda_notebook(output_path: Path):
    nb = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# Project UAS: Web and Social Media Analytics (WSMA)\n",
                    "## Tahap Minggu 2: Data Preprocessing, Exploratory Data Analysis (EDA), & Kamus Data\n",
                    "\n",
                    "**Kelompok**: Kelompok 01 (`WSMA_UAS_K01`)  \n",
                    "**Tema**: Analisis Persepsi dan Pemetaan Isu Penanganan Kebakaran Hutan di Kalimantan Berdasarkan Komentar Video YouTube  \n",
                    "**Dosen Pengampu**: Theodorus Pratama, S.Kom., M.Kom. — Universitas Pelita Harapan  \n",
                    "\n",
                    "---\n",
                    "### Tujuan Notebook Ini:\n",
                    "1. Memuat dataset penuh komentar YouTube hasil ekspansi multi-kata kunci (`WSMA_UAS_K01_Dataset_Full.csv`).\n",
                    "2. Menjalankan pipeline normalisasi teks bahasa Indonesia (slang dictionary, pembersihan regex, preservasi kata negasi, eliminasi filler words).\n",
                    "3. Melakukan Exploratory Data Analysis (EDA) komprehensif terhadap distribusi kata, engagement (like), dan kanal media/kreator.\n",
                    "4. Menyusun kamus data (*data dictionary*) resmi untuk laporan akhir.\n",
                    "5. Menyimpan dataset bersih (`WSMA_UAS_K01_Dataset_Clean.csv`) untuk pemodelan di Minggu 3."
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 1. Inisialisasi Lingkungan & Import Pustaka\n",
                    "Menggunakan dependensi standar yang terisolasi dan penguncian seed acak (`random_state=42`) untuk menjamin aspek *reproducibility*."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "import re\n",
                    "import hashlib\n",
                    "import numpy as np\n",
                    "import pandas as pd\n",
                    "import matplotlib.pyplot as plt\n",
                    "import seaborn as sns\n",
                    "from pathlib import Path\n",
                    "from collections import Counter\n",
                    "\n",
                    "# Konfigurasi visualisasi\n",
                    "sns.set_theme(style=\"whitegrid\")\n",
                    "plt.rcParams[\"figure.figsize\"] = (10, 5)\n",
                    "plt.rcParams[\"font.size\"] = 10\n",
                    "\n",
                    "# Kunci seed acak\n",
                    "np.random.seed(42)\n",
                    "\n",
                    "# Setup relative path menuju dataset penuh\n",
                    "DATA_PATH = Path(\"../data/raw/WSMA_UAS_K01_Dataset_Full.csv\")\n",
                    "if not DATA_PATH.exists():\n",
                    "    DATA_PATH = Path(\"data/raw/WSMA_UAS_K01_Dataset_Full.csv\")\n",
                    "if not DATA_PATH.exists():\n",
                    "    DATA_PATH = Path(\"data/raw/WSMA_UAS_K01_Dataset_Sample.csv\")\n",
                    "\n",
                    "print(f\"[OK] Path dataset aktif: {DATA_PATH.resolve()}\")"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 2. Memuat Dataset Mentah\n",
                    "Membaca dataset hasil scraping dan memeriksa dimensi serta tipe datanya."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "df = pd.read_csv(DATA_PATH)\n",
                    "print(f\"Total baris: {len(df)} entri | Total kolom: {len(df.columns)}\")\n",
                    "print(f\"Jumlah video unik: {df['video_id'].nunique()} video | Jumlah channel unik: {df['channel_title'].nunique()} channel\")\n",
                    "df.info()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Pratinjau 5 baris pertama data\n",
                    "df[[\"channel_title\", \"video_title\", \"user_hash\", \"comment_text_raw\", \"like_count\"]].head()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 3. Pipeline Pembersihan & Normalisasi Teks Bahasa Indonesia\n",
                    "Mengikuti modul `social-media-text-prep`:\n",
                    "- **Lowercasing & Regex Cleaning**: Menghapus URL, hashtag, simbol, karakter non-alfabet.\n",
                    "- **Reduksi Karakter Berulang**: Mengubah `paraaahhh` menjadi `parah`.\n",
                    "- **Normalisasi Kamus Slang**: Mengubah singkatan gaul Indonesia (`yg` -> `yang`, `bgt` -> `banget`, `gak/ga` -> `tidak`).\n",
                    "- **Preservasi Kata Negasi**: Kata penting seperti `tidak`, `bukan`, `belum` TIDAK dihapus agar akurasi sentimen di Minggu 3 terjaga.\n",
                    "- **Filter Filler Words Tambahan**: Menyaring partikel percakapan umum seperti `nya`, `apa`, `sama`, `tapi`."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "SLANG_DICT = {\n",
                    "    \"yg\": \"yang\", \"dgn\": \"dengan\", \"bgt\": \"banget\", \"bgtt\": \"banget\",\n",
                    "    \"ga\": \"tidak\", \"gak\": \"tidak\", \"ngga\": \"tidak\", \"nggak\": \"tidak\",\n",
                    "    \"tdk\": \"tidak\", \"bkn\": \"bukan\", \"blm\": \"belum\", \"krn\": \"karena\",\n",
                    "    \"sdh\": \"sudah\", \"udah\": \"sudah\", \"udh\": \"sudah\", \"tp\": \"tapi\",\n",
                    "    \"klo\": \"kalau\", \"kalo\": \"kalau\", \"kl\": \"kalau\", \"aja\": \"saja\",\n",
                    "    \"bs\": \"bisa\", \"bgtu\": \"begitu\", \"dr\": \"dari\", \"dlm\": \"dalam\",\n",
                    "    \"sy\": \"saya\", \"gw\": \"saya\", \"gue\": \"saya\", \"lo\": \"kamu\",\n",
                    "    \"lu\": \"kamu\", \"km\": \"kamu\", \"trs\": \"terus\", \"org\": \"orang\",\n",
                    "    \"bbrp\": \"beberapa\", \"dpt\": \"dapat\", \"utk\": \"untuk\", \"bener\": \"benar\"\n",
                    "}\n",
                    "\n",
                    "# Stopwords umum bahasa Indonesia + partikel percakapan (Kata negasi dikeluarkan)\n",
                    "STOPWORDS = {\n",
                    "    \"dan\", \"di\", \"ke\", \"dari\", \"ini\", \"itu\", \"ada\", \"adalah\", \"yang\",\n",
                    "    \"untuk\", \"pada\", \"dengan\", \"oleh\", \"tentang\", \"seperti\", \"karena\",\n",
                    "    \"maka\", \"atau\", \"kita\", \"kami\", \"mereka\", \"dia\", \"saya\", \"kamu\",\n",
                    "    \"saja\", \"bisa\", \"sudah\", \"juga\", \"akan\", \"kalau\", \"terus\", \"jadi\",\n",
                    "    \"nya\", \"apa\", \"sama\", \"tapi\", \"deh\", \"sih\", \"lah\", \"dong\", \"kok\",\n",
                    "    \"lagi\", \"mau\", \"harus\", \"udah\", \"buat\", \"bisa\", \"paling\", \"semua\"\n",
                    "}\n",
                    "\n",
                    "def preprocess_text(text: str) -> str:\n",
                    "    if not isinstance(text, str):\n",
                    "        return \"\"\n",
                    "    text = text.lower()\n",
                    "    text = re.sub(r\"https?:\\/\\/\\S+|www\\.\\S+\", \"\", text) # URL\n",
                    "    text = re.sub(r\"@\\w+\", \"\", text) # Mention\n",
                    "    text = re.sub(r\"#(\\w+)\", r\"\\1\", text) # Hashtag\n",
                    "    text = re.sub(r\"(.)\\1{2,}\", r\"\\1\\1\", text) # Pengulangan huruf\n",
                    "    text = re.sub(r\"[^a-zA-Z\\s]\", \" \", text) # Simbol & angka\n",
                    "    \n",
                    "    tokens = text.split()\n",
                    "    tokens = [SLANG_DICT.get(t, t) for t in tokens]\n",
                    "    tokens = [t for t in tokens if t not in STOPWORDS and len(t) > 2]\n",
                    "    return \" \".join(tokens)\n",
                    "\n",
                    "# Terapkan pipeline\n",
                    "df[\"text_clean\"] = df[\"comment_text_raw\"].apply(preprocess_text)\n",
                    "df[\"char_length\"] = df[\"comment_text_raw\"].astype(str).apply(len)\n",
                    "df[\"word_count\"] = df[\"text_clean\"].astype(str).apply(lambda x: len(x.split()))\n",
                    "\n",
                    "# Tampilkan perbandingan sebelum dan sesudah\n",
                    "df[[\"comment_text_raw\", \"text_clean\"]].head(5)"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 4. Exploratory Data Analysis (EDA)\n",
                    "#### 4.1 Distribusi Komentar per Kanal YouTube Teratas\n",
                    "Melihat keberagaman sumber data dari media massa, jurnalis independen, hingga pegiat konservasi satwa."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "plt.figure(figsize=(10, 5))\n",
                    "channel_counts = df[\"channel_title\"].value_counts().head(10)\n",
                    "sns.barplot(x=channel_counts.values, y=channel_counts.index, palette=\"Blues_r\", hue=channel_counts.index, legend=False)\n",
                    "plt.title(\"Top 10 Kanal YouTube Sumber Komentar Karhutla\", fontsize=12, fontweight=\"bold\")\n",
                    "plt.xlabel(\"Jumlah Komentar\")\n",
                    "plt.ylabel(\"Kanal\")\n",
                    "plt.tight_layout()\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "#### 4.2 Top 20 Kata Terbanyak pada Dataset Penuh\n",
                    "Mengidentifikasi topik pembicaraan masyarakat setelah ekspansi kata kunci."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "all_words = \" \".join(df[\"text_clean\"]).split()\n",
                    "word_freq = Counter(all_words).most_common(20)\n",
                    "word_df = pd.DataFrame(word_freq, columns=[\"Kata\", \"Frekuensi\"])\n",
                    "\n",
                    "plt.figure(figsize=(10, 6))\n",
                    "sns.barplot(data=word_df, x=\"Frekuensi\", y=\"Kata\", palette=\"crest\", hue=\"Kata\", legend=False)\n",
                    "plt.title(\"Top 20 Kata Paling Dominan pada Komentar Karhutla Kalimantan (Dataset Penuh)\", fontsize=12, fontweight=\"bold\")\n",
                    "plt.xlabel(\"Frekuensi Kemunculan\")\n",
                    "plt.tight_layout()\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "#### 4.3 Analisis Engagement (Opini Publik dengan Likes Tertinggi)\n",
                    "Melihat aspirasi atau keresahan netizen yang paling banyak disepakati."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "top_liked = df.sort_values(by=\"like_count\", ascending=False).head(5)\n",
                    "for i, row in enumerate(top_liked.itertuples(), 1):\n",
                    "    print(f\"{i}. [Likes: {row.like_count}] ({row.channel_title}) - Video: {row.video_title[:45]}...\")\n",
                    "    print(f\"   Raw  : {row.comment_text_raw}\")\n",
                    "    print(f\"   Clean: {row.text_clean}\\n\")"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 5. Penyusunan Kamus Data (*Data Dictionary*)\n",
                    "Sesuai deliverable resmi Minggu 2 yang wajib dibahas pada sesi kelas."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "data_dict = pd.DataFrame([\n",
                    "    {\"Kolom\": \"video_id\", \"Tipe\": \"String\", \"Deskripsi\": \"Identifier unik video YouTube\", \"Contoh\": df[\"video_id\"].iloc[0]},\n",
                    "    {\"Kolom\": \"video_title\", \"Tipe\": \"String\", \"Deskripsi\": \"Judul video berita/dokumenter\", \"Contoh\": df[\"video_title\"].iloc[0][:35] + \"...\"},\n",
                    "    {\"Kolom\": \"channel_title\", \"Tipe\": \"String\", \"Deskripsi\": \"Kanal penyiar konten\", \"Contoh\": df[\"channel_title\"].iloc[0]},\n",
                    "    {\"Kolom\": \"user_hash\", \"Tipe\": \"String\", \"Deskripsi\": \"ID pembuat komentar ter-anonimisasi (SHA-256)\", \"Contoh\": df[\"user_hash\"].iloc[0]},\n",
                    "    {\"Kolom\": \"comment_text_raw\", \"Tipe\": \"String\", \"Deskripsi\": \"Teks komentar asli netizen\", \"Contoh\": df[\"comment_text_raw\"].iloc[0][:35] + \"...\"},\n",
                    "    {\"Kolom\": \"text_clean\", \"Tipe\": \"String\", \"Deskripsi\": \"Teks setelah normalisasi slang & cleaning\", \"Contoh\": df[\"text_clean\"].iloc[0][:35] + \"...\"},\n",
                    "    {\"Kolom\": \"like_count\", \"Tipe\": \"Integer\", \"Deskripsi\": \"Jumlah like pada komentar (engagement)\", \"Contoh\": int(df[\"like_count\"].iloc[0])},\n",
                    "    {\"Kolom\": \"char_length\", \"Tipe\": \"Integer\", \"Deskripsi\": \"Panjang karakter teks mentah\", \"Contoh\": int(df[\"char_length\"].iloc[0])},\n",
                    "    {\"Kolom\": \"word_count\", \"Tipe\": \"Integer\", \"Deskripsi\": \"Jumlah kata setelah pembersihan\", \"Contoh\": int(df[\"word_count\"].iloc[0])}\n",
                    "])\n",
                    "data_dict"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 6. Menyimpan Dataset Bersih (Dataset Kunci Minggu 2)\n",
                    "Menyimpan hasil ke dalam folder `data/processed/` dengan nama resmi `WSMA_UAS_K01_Dataset_Clean.csv`."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "OUT_DIR = Path(\"../data/processed\")\n",
                    "if not OUT_DIR.parent.exists() or not OUT_DIR.parent.name == \"analitika-social-media\":\n",
                    "    OUT_DIR = Path(\"data/processed\")\n",
                    "OUT_DIR.mkdir(parents=True, exist_ok=True)\n",
                    "\n",
                    "clean_csv = OUT_DIR / \"WSMA_UAS_K01_Dataset_Clean.csv\"\n",
                    "df.to_csv(clean_csv, index=False, encoding=\"utf-8-sig\")\n",
                    "print(f\"[SUCCESS] Dataset bersih tersimpan di: {clean_csv.resolve()}\")"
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
                    "| 1 | Fungsi regex pembersihan teks | Antigravity AI | \"Buatkan regex python untuk menghapus mention, link YouTube, dan mereduksi karakter berulang > 2x\" | Memverifikasi kata negasi seperti 'tidak' dan 'belum' tetap dipertahankan |\n",
                    "| 2 | Struktur Kamus Data & EDA | Antigravity AI | \"Bagaimana membuat tabel kamus data otomatis menggunakan pandas DataFrame?\" | Menyesuaikan tipe data dan deskripsi spesifik untuk dataset karhutla |"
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
    print(f"[OK] Notebook berhasil dibuat di: {output_path.resolve()}")

if __name__ == "__main__":
    out_file = Path("notebooks/01_EDA_dan_Preprocessing.ipynb")
    create_eda_notebook(out_file)
