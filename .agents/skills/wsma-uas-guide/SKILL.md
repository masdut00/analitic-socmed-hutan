---
name: wsma-uas-guide
description: Use when planning milestones, drafting deliverables (proposal, checkpoint, report, presentation), or verifying compliance with UPH WSMA project rubrics
---

# WSMA UAS Project Guide

## Overview
Panduan operasional dan standar mutu untuk penyelesaian Project UAS mata kuliah **Web and Social Media Analytics (WSMA)** Program Studi Sistem Informasi, Universitas Pelita Harapan (UPH). Dosen Pengampu: Theodorus Pratama, S.Kom., M.Kom.

Proyek ini berlangsung selama 5 minggu dalam format tim (3–4 orang).

---

## Struktur Tim & Pembagian Peran
Setiap tim terdiri dari 3–4 mahasiswa dengan peran:
- **Data Engineer**: Akses data (scraping/API), pembersihan, normalisasi, dan pembuatan kamus data.
- **Analyst**: Pemodelan data, eksekusi dua teknik analitika (NLP/SNA/Web Analytics), dan validasi statistik.
- **Visualization Lead**: Perancangan 4–6 metrik utama dan implementasi dashboard interaktif satu halaman.
- **Reporting Lead**: Dokumentasi draf & laporan final 10–15 halaman, perumusan insight/rekomendasi, dan slide presentasi.

---

## Peta Jalan 5 Minggu & Deliverables

| Minggu | Target Tahap | Aktivitas Utama | Deliverables Wajib & Bobot |
|---|---|---|---|
| **1** | Rumuskan Masalah & Siapkan Data | • Tentukan tema (Brand / Isu Publik / Situs Web / Eksplorasi LLM)<br>• Susun 1 pertanyaan analitik spesifik & terukur<br>• Uji akses sumber data & ambil sampel min. 500 entri | **Proposal 2 Halaman + Sampel Data**<br>*(Bobot: 10%)* |
| **2** | Bersihkan & Jelajahi Data | • Kumpulkan dataset penuh (±5.000 teks / 3 bulan interaksi)<br>• Kunci dataset di awal minggu<br>• Bersihkan data & anonimisasi identitas publik<br>• Eksekusi Exploratory Data Analysis (EDA) komprehensif | **Notebook EDA + Dataset Bersih (CSV) + Kamus Data** |
| **3** | Analisis Inti & Checkpoint | • Terapkan 2 teknik analitika sesuai proposal<br>• Validasi hasil (koherensi topik, uji manual sampel, metrik)<br>• Hubungkan hasil dengan pertanyaan analitik | **Notebook Analisis + Slide Presentasi 5 Menit**<br>*(Bobot: 15% - Sesi Kelas)* |
| **4** | Dashboard & Insight | • Tetapkan 4–6 metrik utama yang menjawab masalah<br>• Bangun dashboard 1 halaman (Streamlit/Looker Studio/Power BI)<br>• Rumuskan minimal 3 actionable insights & rekomendasi bisnis | **Draf Laporan 10–15 Hal (PDF) + Link Dashboard**<br>*(Konsultasi Draf)* |
| **5** | Finalisasi & Presentasi | • Revisi sesuai masukan dosen<br>• Verifikasi notebook (*Restart and Run All* bebas error)<br>• Latihan presentasi 10–15 menit dan tanya jawab | **Laporan Final (PDF) + Notebook + Dataset & Kamus + Link Dashboard + Slide**<br>*(Sesi Penilaian Akhir)* |

---

## Komposisi Penilaian
- **Proposal (Minggu 1)**: 10%
- **Checkpoint Progres (Minggu 3)**: 15%
- **Laporan & Notebook**: 30%
- **Dashboard Interaktif**: 20%
- **Presentasi & Tanya Jawab**: 15%
- **Proses Kerja & Peer Assessment**: 10%

---

## Standar Penamaan Berkas
Wajib menggunakan pola penamaan resmi UPH:
```
WSMA_UAS_K[no]_[luaran]
```
Contoh untuk Kelompok 3:
- `WSMA_UAS_K03_Proposal.pdf`
- `WSMA_UAS_K03_Dataset_Sample.csv`
- `WSMA_UAS_K03_Notebook_EDA.ipynb`
- `WSMA_UAS_K03_Dataset_Clean.csv`
- `WSMA_UAS_K03_Kamus_Data.pdf`
- `WSMA_UAS_K03_Slide_Checkpoint.pdf`
- `WSMA_UAS_K03_Laporan_Final.pdf`
- `WSMA_UAS_K03_Slide_Final.pdf`

---

## Template Struktur Proposal 2 Halaman (Minggu 1)
1. **Identitas Tim**: Nama Kelompok, Daftar Anggota, NIM, dan Pembagian Peran.
2. **Latar Belakang & Urgensi**: Fenomena di media sosial/web dan mengapa menarik diteliti.
3. **Pertanyaan Analitik Utama**: 1 pertanyaan spesifik, terukur, dan dapat dijawab dengan data.
4. **Rencana Sumber & Akuisisi Data**:
   - Platform (X/Twitter, Instagram, YouTube, Web Portal, dll.)
   - Estimasi volume data (target ±5.000 entri)
   - Bukti sampel 500 entri yang berhasil diunduh.
5. **Rencana 2 Teknik Analitika**: Teknik 1 (misal: Sentiment Analysis) & Teknik 2 (misal: Topic Modeling LDA/BERTopic).
6. **Ekspektasi Output & Manfaat**: Siapa penerima manfaat (stakeholder) dan jenis insight yang diharapkan.

---

## Template Struktur Laporan 10–15 Halaman (Minggu 4 & 5)
- **Bab 1: Pendahuluan**
  - Latar belakang fenomena
  - Rumusan masalah & 1 pertanyaan analitik inti
  - Tujuan & batasan penelitian
- **Bab 2: Metodologi & Pengumpulan Data**
  - Sumber data dan proses ekstraksi (API/Scraping)
  - Preprocessing & pembersihan teks (kamus slang, stopword, anonimisasi)
  - Kamus data ringkas
- **Bab 3: Exploratory Data Analysis (EDA)**
  - Distribusi volume dan tren waktu aktivitas
  - Karakteristik interaksi audiens & visualisasi kunci
- **Bab 4: Penerapan Dua Teknik Analisis Inti**
  - Implementasi Teknik 1 (metodologi, hyperparameter, output)
  - Implementasi Teknik 2 (metodologi, hyperparameter, output)
  - Validasi hasil dan keterbatasan teknis
- **Bab 5: Dashboard & Actionable Insights**
  - Arsitektur 4–6 metrik dashboard satu halaman
  - Minimal 3 *Actionable Insights* berbasis data
  - Rekomendasi strategis untuk pemangku kepentingan
- **Bab 6: Kesimpulan & Pembagian Kerja**
  - Rangkuman jawaban pertanyaan analitik
  - Matriks kontribusi anggota & lampiran catatan prompt GenAI

---

## Aturan Integritas Akademik & Etika Riset
1. **Etika Data**: Hanya data publik. Seluruh username, mention, nomor kontak, atau PII wajib di-hash atau disamarkan.
2. **Transparansi GenAI**: Setiap prompt AI yang digunakan untuk coding/analisis wajib dicatat di lampiran (tujuan prompt + prompt yang dipakai).
3. **Version Control**: Seluruh progres pengerjaan di-commit ke Git (GitHub/Colab) sebagai bukti kontribusi anggota tim.
4. **Reproducibility**: Notebook harus berhasil dijalankan secara berurutan dengan opsi *Restart and Run All*.
