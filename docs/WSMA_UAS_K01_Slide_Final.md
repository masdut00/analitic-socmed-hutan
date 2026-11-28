# BAHAN PRESENTASI AKHIR (SLIDE FINAL 10–15 MENIT)
**Mata Kuliah**: Web and Social Media Analytics (WSMA) — Universitas Pelita Harapan (UPH)  
**Dosen Pengampu**: Theodorus Pratama, S.Kom., M.Kom.  
**Kelompok**: Kelompok 01 (`WSMA_UAS_K01`)  
**Tema**: Analisis Komputasional Opini Publik YouTube Terhadap Bencana Karhutla Kalimantan Menggunakan Dual Analytics (Sentiment Analysis & Topic Modeling)

---

## DAFTAR SLIDE & ESTIMASI WAKTU

| No. Slide | Judul Slide / Pokok Bahasan | Estimasi Durasi | Pembicara Disarankan |
|:---:|---|:---:|---|
| **Slide 1** | Judul Riset & Identitas Tim Kerja | ~1 Menit | Seluruh Anggota |
| **Slide 2** | Urgensi Fenomena & Pertanyaan Analitik Utama | ~1.5 Menit | Reporting Lead |
| **Slide 3** | Metodologi Data Pipeline & Kepatuhan Etika | ~1.5 Menit | Data Engineer |
| **Slide 4** | Exploratory Data Analysis (EDA) & Profil Dataset | ~1.5 Menit | Data Engineer |
| **Slide 5** | Teknik 1: Sentiment Analysis (Leksikon Berbobot Negasi) | ~2 Menit | Analyst |
| **Slide 6** | Teknik 2: Topic Modeling (Latent Dirichlet Allocation) | ~2 Menit | Analyst |
| **Slide 7** | Temuan Kunci Analisis Silang (Sentimen vs. Topik) | ~2 Menit | Analyst / Lead |
| **Slide 8** | Demonstrasi Dashboard Interaktif (Streamlit 1 Halaman) | ~2 Menit | Visualization Lead |
| **Slide 9** | Tiga Actionable Insights & Rekomendasi Pemangku Kepentingan | ~2 Menit | Reporting Lead |
| **Slide 10** | Kesimpulan, Dampak Proyek, & Sesi Tanya Jawab (Q&A) | ~1.5 Menit | Seluruh Anggota |

---

### SLIDE 1: JUDUL RISET & IDENTITAS TIM KERJA
- **Judul Proyek**:  
  *"Analisis Komputasional Opini Publik YouTube Terhadap Bencana Kebakaran Hutan dan Lahan di Kalimantan Menggunakan Dual Analytics: Sentiment Analysis & Topic Modeling"*
- **Mata Kuliah**: Web and Social Media Analytics (WSMA) — Semester Ganjil 2026/2027
- **Institusi**: Program Studi Sistem Informasi, Fakultas Ilmu Komputer, Universitas Pelita Harapan
- **Susunan Anggota Tim & Pembagian Peran**:
  - **Data Engineer**: `[Nama Anggota 1] (NIM: 010822xxxx)` — Akuisisi multi-keyword YouTube, sanitasi kata slang, deduplikasi, dan enkripsi privasi *Salted SHA-256*.
  - **Analyst**: `[Nama Anggota 2] (NIM: 010822xxxx)` — Pemodelan leksikon sentimen berbobot negasi, LDA 4 klaster, evaluasi log-likelihood, dan audit sampel manual.
  - **Visualization Lead**: `[Nama Anggota 3] (NIM: 010822xxxx)` — Desain arsitektur visual satu halaman, visualisasi interaktif Altair, dan perancangan aplikasi Streamlit.
  - **Reporting Lead**: `[Nama Anggota 4] (NIM: 010822xxxx)` — Formulasi proposal, penyusunan naskah laporan komprehensif 6 bab, formulasi wawasan bisnis, dan materi presentasi.

---

### SLIDE 2: URGENSI FENOMENA & PERTANYAAN ANALITIK UTAMA
- **Latar Belakang Krisis Ekologis**:
  - Karhutla Kalimantan bukan sekadar isu kebakaran lahan rutin, melainkan krisis kemanusiaan multidimensi: bahaya kabut asap beracun, lonjakan pasien ISPA anak, sekolah diliburkan, dan ancaman kepunahan habitat Orangutan.
  - Ruang publik YouTube menjadi arena virtual utama masyarakat untuk meluapkan amarah, saling mengabarkan kondisi titik api, dan mengkritik penegakan hukum.
- **Pertanyaan Analitik Inti (*Core Analytical Question*)**:
  > *"Bagaimana polaritas sentimen publik di YouTube terhadap efektivitas penanganan karhutla di Kalimantan, dan klaster permasalahan mana yang paling dominan memicu kemarahan serta keprihatinan masyarakat?"*
- **Dua Sasaran Terukur**:
  1. Mengukur proporsi polaritas sentimen netizen (Positif, Netral, Negatif).
  2. Mengidentifikasi klaster tema pembicaraan laten dan menguji klaster mana yang menghasilkan rasio sentimen negatif paling ekstrem.

---

### SLIDE 3: METODOLOGI DATA PIPELINE & KEPATUHAN ETIKA
- **Akuisisi Data Multi-Kanal**:
  - Penarikan komentar dari 43 video liputan berita di 26 kanal YouTube terpercaya (Kompas TV, Liputan6, CNN Indonesia, tvOne, Narasi, Andrew Kalaweit).
  - Menggunakan teknik multi-keyword penargetan spesifik seputar karhutla, kabut asap, ISPA, dan penyelamatan satwa.
- **Pembersihan & Preprocessing Teks**:
  - Pembersihan noise regex (URL, emoji, mention `@`, tanda baca berulang).
  - Normalisasi kata slang & pemetaan singkatan lokal bahasa Indonesia (*"yg"*, *"bgt"*, *"ga"*, *"bakar2"*).
  - Reduksi pemanjangan vokal (*word elongation reduction*, misal: *"paraaah"* $\rightarrow$ *"parah"*).
- **Penegakan Etika Privasi (*Data Ethics Compliance*)**:
  - 100% nama pengguna publik dienkripsi dengan *Salted SHA-256* (`USER_xxxx`).
  - Nol pelanggaran privasi: tidak menyimpan *Personal Identifiable Information (PII)*.

---

### SLIDE 4: EXPLORATORY DATA ANALYSIS (EDA) & PROFIL DATASET
- **Dataset Terkunci & Bersih**:
  - **2.920 baris komentar unik** (*zero duplication* berdasarkan verifikasi ID komentar).
  - Terdiri dari interaksi masyarakat terdampak lokal, pemerhati lingkungan, dan masyarakat nasional.
- **Karakteristik Interaksi Audiens**:
  - **Rata-rata Panjang Teks**: 14,2 kata per komentar (rentang 2 hingga 168 kata).
  - **Engagement Likes**: Mayoritas 0–2 likes, namun terdapat komentar viral bernada kritik tajam dan kepedulian satwa yang menembus **>1.200 likes**.
- **Sebaran Kontribusi Kanal**:
  - *Liputan6* (17,5%), *Kompas TV* (16,7%), *CNN Indonesia* (14,2%), didukung kreator lingkungan independen. Memastikan perspektif data netral dan beragam.

---

### SLIDE 5: TEKNIK 1 — ANALISIS SENTIMEN (LEKSIKON BERBOBOT NEGASI)
- **Metode & Penanganan Negasi**:
  - Menggunakan kamus leksikon bahasa Indonesia kontekstual bencana ekologis.
  - Menerapkan *Negation Rule Engine*: kata negasi (*"tidak"*, *"bukan"*, *"nggak"*, *"belum"*) secara komputasional membalik skor kata di depannya (misal: *"tidak becus"* bernilai $-1$).
- **Hasil Klasifikasi Sentimen Publik**:
  - **Netral (71,85% — 2.098 komentar)**: Diskusi umum, pertukaran info lokasi kabut asap, dan doa/salam solidaritas antar-warga.
  - **Positif (17,29% — 505 komentar)**: Apresiasi tulus dan rasa hormat kepada petugas pemadam kebakaran darat (TNI/Polri/Manggala Agni) serta relawan konservasi satwa.
  - **Negatif (10,86% — 317 komentar)**: Keluhan kepedihan fisik sesak napas, kekecewaan atas penanganan darurat, dan kecaman atas impunitas hukum pembakar lahan.
- **Validasi Kualitas**: Uji petik manual (*spot-check*) 50 sampel data acak membuktikan akurasi penentuan sentimen sebesar **86,0%**.

---

### SLIDE 6: TEKNIK 2 — PEMODELAN TOPIK (LATENT DIRICHLET ALLOCATION)
- **Konfigurasi Algoritma**: *Latent Dirichlet Allocation (LDA)* dengan $K = 4$ klaster topik optimal berdasarkan koherensi semantik.
- **Empat Klaster Isu Utama**:
  1. **Topik 1: Ekspansi Perkebunan Sawit & Pembakaran Lahan (29,93% — 874 Komentar)**  
     - *Kata Kunci*: `sawit`, `lahan`, `kebun`, `bakar`, `tanam`, `hutan`, `petani`, `korporasi`  
     - *Fokus*: Dugaan motif ekonomi pembukaan lahan perkebunan sawit skala besar.
  2. **Topik 2: Dampak Kabut Asap & Krisis Kesehatan ISPA (25,34% — 740 Komentar)**  
     - *Kata Kunci*: `asap`, `pekat`, `sesak`, `ispa`, `anak`, `sekolah`, `udara`, `oksigen`  
     - *Fokus*: Penderitaan fisik warga, kelumpuhan sekolah, dan ancaman racun udara.
  3. **Topik 3: Konservasi Satwa Liar & Habitat Orangutan (21,61% — 631 Komentar)**  
     - *Kata Kunci*: `orangutan`, `hewan`, `satwa`, `habitat`, `lindung`, `mati`, `selamat`  
     - *Fokus*: Kepedulian moral terhadap fauna endemik yang terbakar dan kehilangan tempat tinggal.
  4. **Topik 4: Kritik Respons Pemerintah & Penegakan Hukum (23,12% — 675 Komentar)**  
     - *Kata Kunci*: `pemerintah`, `negara`, `rakyat`, `presiden`, `pejabat`, `hukum`, `tangkap`  
     - *Fokus*: Evaluasi ketegasan aparat hukum dan tuntutan transparansi sanksi pidana.

---

### SLIDE 7: TEMUAN KUNCI ANALISIS SILANG (CROSS-ANALYSIS)
- **Matriks Silang: Klaster Topik vs. Polaritas Sentimen**:
  - *Topik 1 (Sawit)*: 8,12% Negatif | 86,16% Netral | 5,72% Positif (Total: 874)
  - *Topik 2 (Kabut Asap & ISPA)*: **23,92% Negatif** | 66,62% Netral | 9,46% Positif (Total: 740)
  - *Topik 3 (Konservasi Satwa)*: 8,56% Negatif | 78,76% Netral | 12,68% Positif (Total: 631)
  - *Topik 4 (Respons Pemerintah)*: 2,22% Negatif | 52,59% Netral | 45,19% Positif (Total: 675)
- **Insight Penting**:
  - Walaupun pembicaraan korporasi sawit memiliki volume terbesar (874 baris), **Topik 2 (Kabut Asap & ISPA) memicu rasio kemarahan negatif tertinggi (23,92%)**—menyumbang lebih dari 55,8% dari seluruh komentar negatif netizen!
  - **Kesimpulan**: Isu ancaman biologis terhadap anak-anak dan kelumpuhan ruang belajar merupakan *titik didih* toleransi emosional masyarakat.

---

### SLIDE 8: DEMONSTRASI DASHBOARD INTERAKTIF (STREAMLIT)
- **Fitur Utama Aplikasi Dashboard**:
  - **5 KPI Metric Cards**: Ringkasan data eksekutif (Total Komentar, Proporsi Sentimen, dan Klaster Dominan).
  - **Sidebar Filter Responsif**: Menyaring data berdasarkan kanal media, polaritas sentimen, atau klaster topik tertentu.
  - **Visualisasi Interaktif Altair**:
    - Donut Chart sentimen publik.
    - Bar chart volume distribusi topik.
    - Stacked proportion chart analisis silang topik vs. sentimen.
  - **Data Explorer & Filter Search**: Penelusuran kata kunci komentar netizen secara *real-time* disertai fitur unduh CSV hasil filter.
  - **Container-Ready**: Terpaket rapi menggunakan Docker (`Dockerfile` & `docker-compose.yml`) untuk kemudahan implementasi server.

---

### SLIDE 9: TIGA ACTIONABLE INSIGHTS & REKOMENDASI STRATEGIS
1. **Rekomendasi 1 (Mitigasi Kesehatan — BPBD & Dinas Kesehatan)**:
   - *Aksi*: Mendirikan posko oksigen gratis di puskesmas/sekolah serta membagikan masker standar N95 secara door-to-door begitu ISPU melewati ambang sehat.
   - *Dampak*: Menyelamatkan generasi rentan dan meredam eskalasi keluhan negatif publik di ranah digital.
2. **Rekomendasi 2 (Penegakan Hukum — KLHK & Satgas Terpadu)**:
   - *Aksi*: Mempublikasikan dashboard audit konsesi perkebunan yang disegel secara berkala dan mengumumkan penetapan sanksi denda lingkungan bagi korporasi.
   - *Dampak*: Menjawab kecurigaan netizen pada Klaster 1 (874 komentar) dan mengembalikan marwah wibawa regulasi negara.
3. **Rekomendasi 3 (Konservasi Kolaboratif — Pemda & BKSDA)**:
   - *Aksi*: Membentuk satuan gugus tugas bersama yayasan penyelamatan satwa independen (BOS Foundation / Kalaweit) untuk evakuasi darurat satwa terdampak api.
   - *Dampak*: Memanfaatkan tingginya simpati dan dukungan publik menjadi gerakan gotong-royong mitigasi bencana.

---

### SLIDE 10: KESIMPULAN & SESI TANYA JAWAB (Q&A)
- **Rangkuman Eksekutif**:
  - Opini netizen YouTube terbukti kaya akan sinyal analitik berharga: 71,8% netral informatif, 17,3% apresiatif, dan 10,9% kritik negatif.
  - Kemarahan publik terkonsentrasi pada krisis kesehatan ISPA anak dan kelumpuhan sekolah (23,9% negatif).
  - Dashboard interaktif dan paket analitik ini siap menjadi instrumen pendukung keputusan (*decision support system*) berbasis data bagi instansi penanggulangan karhutla.
- **Keterbukaan Akademik**:
  - Seluruh kode komputasi, visualisasi, dan dataset telah diverifikasi memenuhi standar reprodusibilitas akademik UPH (*zero error execution*).
- **Penutup**:
  > *"Terima kasih kepada Dosen Pengampu Bapak Theodorus Pratama, S.Kom., M.Kom. Kami menyambut pertanyaan, tanggapan, dan masukan dari Bapak Dosen serta rekan-rekan mahasiswa."*

---
*(Bahan Tayang Presentasi UAS WSMA Kelompok 01 — UPH 2026)*
