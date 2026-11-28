# BAHAN PRESENTASI PROGRES 5 MENIT (CHECKPOINT MINGGU 3)
**Mata Kuliah**: Web and Social Media Analytics (WSMA) — Universitas Pelita Harapan  
**Kelompok**: Kelompok 01 (`WSMA_UAS_K01`)  
**Tema**: Analisis Persepsi dan Pemetaan Isu Penanganan Kebakaran Hutan di Kalimantan Berdasarkan Komentar Video Berita YouTube  
**Dosen Pengampu**: Theodorus Pratama, S.Kom., M.Kom.  

---

### SLIDE 1: JUDUL & PEMBAGIAN PERAN TIM (Waktu: ~30 Detik)
- **Judul Riset**: *"Analisis Komputasional Opini Publik YouTube Terhadap Bencana Karhutla Kalimantan Menggunakan Dual Analytics: Sentiment Analysis & Topic Modeling"*
- **Susunan Peran Anggota**:
  - **Data Engineer**: [Nama Anggota 1] — Pipeline ekstraksi multi-keyword YouTube, sanitasi teks slang Indonesia, dan deduplikasi data.
  - **Analyst**: [Nama Anggota 2] — Pemodelan leksikon sentimen berbobot negasi & Latent Dirichlet Allocation (LDA).
  - **Visualization Lead**: [Nama Anggota 3] — Visualisasi sebaran topik, matriks silang, dan perancangan dashboard Minggu 4.
  - **Reporting Lead**: [Nama Anggota 4] — Dokumentasi proposal, draf laporan analitis, dan materi checkpoint.

---

### SLIDE 2: PERTANYAAN ANALITIK & STATUS DATASET TERKUNCI (Waktu: ~1 Menit)
- **Pertanyaan Analitik Utama**:
  > *"Bagaimana sentimen publik terhadap penanganan karhutla di Kalimantan, dan klaster isu mana yang paling banyak menuai keluhan/kemarahan masyarakat?"*
- **Status Dataset Minggu 2 (Terkunci)**:
  - **Total Data Bersih**: **2.920 baris komentar** (0 duplikasi via verifikasi *comment_id* unik).
  - **Keberagaman Sumber**: 43 video berita & liputan dari 26 kanal YouTube berbeda (Liputan6, Kompas TV, tvOne, CNN, Andrew Kalaweit, dll.).
  - **Kepatuhan Etika**: 100% identitas akun publik telah di-hash menggunakan *salted SHA-256* (`USER_xxxx`).

---

### SLIDE 3: HASIL TEKNIK 1 — ANALISIS SENTIMEN (Waktu: ~1 Menit)
- **Metode**: Leksikon Sentimen Bahasa Indonesia dengan *Negation Handling* (kata negasi membalik polaritas kata positif/negatif).
- **Proporsi Sentimen Komentar Netizen**:
  - **Netral (71,8%)**: Sebagian besar komentar berupa narasi diskusi, berbagi info lokasi titik api, dan doa/salam.
  - **Positif (17,3%)**: Dukungan kepada tim pemadam karhutla di lapangan, relawan satwa, dan harapan pemulihan alam.
  - **Negatif (10,9%)**: Ekspresi kemarahan, keluhan sesak napas, penderitaan anak-anak, dan kritik tajam atas kelambanan penanganan.

---

### SLIDE 4: HASIL TEKNIK 2 — PEMODELAN TOPIK LDA (Waktu: ~1 Menit)
- **Metode**: *Latent Dirichlet Allocation (LDA)* dengan 4 klaster laten:
  1. **Klaster 1: Ekspansi Perkebunan Sawit & Pembakaran Lahan** (874 komentar — *Topik Terbesar*)
     - *Kata Kunci*: `sawit`, `lahan`, `kebun`, `bakar`, `tanam`, `hutan`, `petani`, `luas`
  2. **Klaster 2: Dampak Kabut Asap & Krisis Kesehatan (ISPA)** (740 komentar)
     - *Kata Kunci*: `asap`, `pekat`, `sesak`, `ispa`, `anak`, `sekolah`, `udara`, `kesehatan`
  3. **Klaster 3: Konservasi Satwa Liar & Habitat Orangutan** (631 komentar)
     - *Kata Kunci*: `orangutan`, `hewan`, `satwa`, `habitat`, `lindung`, `mati`, `selamat`
  4. **Klaster 4: Kritik Respons Pemerintah & Penegakan Hukum** (675 komentar)
     - *Kata Kunci*: `pemerintah`, `negara`, `rakyat`, `presiden`, `pejabat`, `hukum`, `tangkap`

---

### SLIDE 5: TEMUAN SILANG (CROSS-ANALYSIS) & RENCANA MINGGU 4 (Waktu: ~1.5 Menit)
- **Temuan Kunci (Cross-Analysis Sentimen vs Topik)**:
  - **Klaster 2 (Kabut Asap & ISPA)** menyumbang persentase **sentimen negatif tertinggi (23,9%)** dibandingkan topik lainnya!
  - *Interpretasi*: Penderitaan fisik masyarakat (sesak napas dan sekolah anak yang lumpuh) adalah pemicu utama kemarahan publik terhadap bencana karhutla.
- **Rencana Minggu 4 (Dashboard & Draf Laporan)**:
  - Membangun dashboard satu halaman berbasis **Streamlit** memuat 5 metrik utama.
  - Merumuskan 3 *Actionable Recommendations* untuk mitigasi dampak kabut asap bagi dinas terkait.
