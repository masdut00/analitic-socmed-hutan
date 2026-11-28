---
name: social-media-analytics-core
description: Use when implementing, evaluating, or extracting insights from dual analytic techniques (sentiment analysis, topic modeling, or social network analysis) on social media data
---

# Social Media Analytics: Dual Techniques & Insight Generation

## Overview
Pedoman perancangan, implementasi, validasi, dan penarikan kesimpulan dari **dua teknik analitika data komplementer** untuk media sosial sesuai rubrik evaluasi mata kuliah WSMA UPH.

---

## When to Use
- Mengimplementasikan 2 teknik analisis pada Minggu 3.
- Mengukur validitas model (*coherence score*, validasi sampel manual, akurasi/F1).
- Menghubungkan output data science dengan pertanyaan analitik utama.
- Menyusun minimal 3 *actionable insights* berbasis data pada Minggu 4.

---

## Pilihan Pasangan Dua Teknik Analisis

| Pasangan | Teknik 1 | Teknik 2 | Sinergi Analisis yang Dihasilkan |
|---|---|---|---|
| **Rekomendasi Utama (A)** | **Analisis Sentimen** (Positif, Negatif, Netral) | **Pemodelan Topik** (LDA / BERTopic) | Mengidentifikasi persepsi audiens sekaligus mengetahui *topik spesifik apa* yang memicu sentimen negatif vs positif. |
| **Alternatif Relasional (B)** | **Pemodelan Topik** (Tema Pembicaraan) | **Social Network Analysis (SNA)** | Menemukan kelompok opini/klaster dan mengidentifikasi *siapa akun paling berpengaruh (influencer/buzzer)* di tiap topik. |
| **Alternatif Web-Social (C)** | **Analisis Sentimen / Volume Buzz** | **Web Traffic / Conversion Analytics** | Menganalisis korelasi antara lonjakan percakapan di media sosial dengan kunjungan situs web. |

---

## Panduan Implementasi Teknik

### 1. Teknik Analisis Sentimen (NLP)
Gunakan pendekatan berbasis leksikon Indonesia atau model Transformer (IndoBERT/Hugging Face):

```python
# Pola validasi hasil sentimen
import pandas as pd

def audit_sentiment_quality(df: pd.DataFrame, sample_size: int = 50):
    """
    Mengambil sampel acak untuk pemeriksaan manual (manual spot-check)
    sesuai target validasi Minggu 3.
    """
    sample = df[['text_clean', 'predicted_sentiment']].sample(n=sample_size, random_state=42)
    print(f"Distribusi Sentimen:\n{df['predicted_sentiment'].value_counts(normalize=True)}")
    return sample
```

### 2. Pemodelan Topik (LDA / BERTopic)
Tentukan jumlah topik ($K$) yang optimal menggunakan **Coherence Score ($C_v$)**:

```python
from gensim.models.coherencemodel import CoherenceModel
from gensim.corpora import Dictionary
from gensim.models import LdaMulticore

def evaluate_lda_coherence(texts, dictionary, corpus, k_range=[3, 5, 7, 10]):
    """
    Menguji nilai koherensi untuk menentukan jumlah topik yang objektif.
    """
    coherence_scores = []
    models = []
    for k in k_range:
        lda = LdaMulticore(corpus=corpus, id2word=dictionary, num_topics=k, random_state=42, passes=10)
        cm = CoherenceModel(model=lda, texts=texts, dictionary=dictionary, coherence='c_v')
        score = cm.get_coherence()
        coherence_scores.append((k, score))
        models.append(lda)
        print(f"Topik K={k} -> Coherence Score: {score:.4f}")
    return coherence_scores, models
```

---

## Standar Validasi Hasil (Wajib untuk Checkpoint Minggu 3)
1. **Validasi Kuantitatif**: Laporkan metrik formal (misal: *C_v coherence score* untuk pemodelan topik, atau akurasi/F1 jika menggunakan data berlabel).
2. **Validasi Kualitatif (Sample Spot-Check)**: Periksa minimal 30–50 sampel secara manual untuk menilai apakah prediksi model masuk akal (*face validity*).
3. **Penyelarasan Masalah**: Buktikan bahwa output kedua teknik secara langsung menjawab pertanyaan analitik yang dirumuskan di proposal Minggu 1.

---

## Kerangka Perumusan 3 Actionable Insights (Minggu 4)
Setiap insight dalam laporan dan dashboard wajib mengikuti pola **3 Elemen**:
1. **Fakta Data (*What Happened*)**: Didukung angka pasti (persentase, volume, atau klaster).
2. **Akar Masalah / Konteks (*Why It Happened*)**: Analisis mengapa fenomena tersebut muncul berdasarkan konten percakapan audiens.
3. **Rekomendasi Tindakan (*Actionable Recommendation*)**: Tindakan nyata yang dapat dieksekusi oleh pemangku kepentingan (*brand manager, public policy, webmaster*).

### Contoh Format Insight:
> **Insight 1: Sentimen Negatif Terkonsentrasi pada Topik Layanan Pelanggan (CS)**
> - *Fakta*: Dari 5.200 postingan, 38% bersentimen negatif. 72% dari sentimen negatif tersebut terkumpul pada Topik #2 (Kata kunci: lambat, antri, balasan, cs).
> - *Mengapa*: Respons bot otomatis di jam kerja menyebabkan frustrasi pengguna yang dialihkan tanpa solusi.
> - *Rekomendasi*: Tambahkan alur eskalasi ke staf manusia dalam waktu maksimal 15 menit pada jam operasional 08.00–17.00 WIB untuk mereduksi 40% volume keluhan publik.

---

## Kesalahan Umum & Solusi
- **Memilih Jumlah Topik Secara Asal**:
  - *Salah*: Menentukan 5 topik tanpa dasar pengujian.
  - *Solusi*: Tampilkan grafik perbandingan nilai $C_v$ Coherence Score untuk rentang topik yang diuji.
- **Teknik Kedua Tidak Saling Terhubung**:
  - *Salah*: Menjalankan sentimen dan topik secara terpisah tanpa menghubungkan sentimen per topik.
  - *Solusi*: Tampilkan matriks korelasi: *Berapa persen sentimen positif/negatif pada masing-masing topik?*
- **Rekomendasi Normatif Tanpa Angka**:
  - *Salah*: "Perusahaan harus meningkatkan pelayanan media sosial."
  - *Solusi*: Berikan rekomendasi spesifik dengan metrik terukur.
