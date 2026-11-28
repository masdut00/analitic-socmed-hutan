# PROPOSAL PROYEK UAS: WEB AND SOCIAL MEDIA ANALYTICS
**Program Studi Sistem Informasi — Universitas Pelita Harapan**  
**Dosen Pengampu**: Theodorus Pratama, S.Kom., M.Kom.

---

### I. IDENTITAS KELOMPOK & PEMBAGIAN PERAN
- **Kelompok**: [Nomor Kelompok, contoh: K01]
- **Tema Proyek**: Isu Publik & Lingkungan Hidup
- **Judul Proyek**: *Analisis Persepsi Publik dan Pemetaan Isu Terhadap Penanganan Kebakaran Hutan di Kalimantan Berdasarkan Komentar Video Berita YouTube*
- **Susunan Tim**:
  1. **[Nama Anggota 1] (NIM: ...)** — *Data Engineer* (Scraping YouTube, data cleaning, anonimisasi, dan penyusunan kamus data).
  2. **[Nama Anggota 2] (NIM: ...)** — *Analyst* (Pemodelan sentimen IndoBERT/Lexicon, pemodelan topik LDA/BERTopic, dan evaluasi koherensi).
  3. **[Nama Anggota 3] (NIM: ...)** — *Visualization Lead* (Perancangan metrik utama dan pembuatan dashboard interaktif satu halaman di Streamlit/Looker Studio).
  4. **[Nama Anggota 4] (NIM: ...)** — *Reporting Lead* (Penyusunan proposal, draf laporan akhir 10–15 halaman, formulasi rekomendasi, dan materi slide presentasi).

---

### II. LATAR BELAKANG & URGENSI
Kebakaran hutan dan lahan (karhutla) di wilayah Kalimantan merupakan bencana ekologis dan kemanusiaan tahunan yang berdampak signifikan pada kesehatan masyarakat (lonjakan kasus ISPA akibat kabut asap), aktivitas pendidikan, dan stabilitas ekonomi regional. Di platform media sosial, khususnya YouTube, video pemberitaan dari media massa nasional (seperti Kompas TV, CNN Indonesia, dan Narasi Newsroom) menjadi ruang publik virtual tempat masyarakat menyampaikan keresahan, kritik terhadap lambatnya respons pemadaman, hingga tuntutan penegakan hukum bagi korporasi pembakar lahan.

Melalui pendekatan *Web and Social Media Analytics* (WSMA), perbincangan netizen di kolom komentar dapat diekstraksi untuk membedah opini publik secara objektif, mengukur sentimen dominan, dan mengidentifikasi klaster permasalahan paling mendesak yang disuarakan oleh masyarakat terdampak.

---

### III. PERTANYAAN ANALITIK UTAMA
> *"Bagaimana persepsi dan sentimen publik di YouTube terhadap efektivitas penanganan kebakaran hutan di Kalimantan, serta apa saja klaster topik permasalahan utama yang paling banyak disuarakan oleh masyarakat?"*

Pertanyaan ini spesifik dan dapat diukur secara kuantitatif melalui dua cabang analisis:
1. Berapa rasio perbandingan sentimen publik (Negatif, Netral, Positif) terhadap peristiwa dan penanganan karhutla?
2. Apa saja klaster isu utama yang terbentuk dari opini netizen, dan klaster topik mana yang menghasilkan sentimen negatif tertinggi?

---

### IV. RENCANA AKUISISI & SUMBER DATA
- **Platform Sumber**: YouTube (Kolom komentar dari video berita resmi dan liputan investigasi karhutla Kalimantan).
- **Kanal Target**: Kompas TV, CNN Indonesia, Metro TV, dan Narasi Newsroom (video rilis periode musim kemarau/kebakaran hutan).
- **Target Volume Data**:
  - **Sampel Awal (Minggu 1)**: Minimal 500 komentar dari 2–3 video berita (dilampirkan pada berkas `WSMA_UAS_K[no]_Dataset_Sample.csv`).
  - **Dataset Penuh (Minggu 2)**: Target ±5.000 entri komentar dari 15–20 video liputan mendalam.
- **Kepatuhan Etika Data**:
  - Seluruh nama akun/komentator disamarkan menggunakan fungsi hash *SHA-256 salted* (`USER_xxxx`) sebelum diproses ke tahap analisis.
  - Hanya mengambil komentar publik tanpa mengumpulkan data pribadi (PII) privat.

---

### V. RENCANA PENERAPAN DUA TEKNIK ANALISIS (MINGGU 3)
1. **Teknik 1: Analisis Sentimen (Sentiment Analysis)**
   - *Tujuan*: Mengklasifikasikan polaritas komentar publik menjadi 3 kategori: Positif, Netral, dan Negatif.
   - *Metode*: Model berbasis leksikon Indonesia atau transfer learning IndoBERT.
   - *Validasi*: *Manual spot-check* terhadap 50 sampel data acak untuk memastikan akurasi konteks bahasa gaul/sarkasme lokal.
2. **Teknik 2: Pemodelan Topik (Topic Modeling - LDA / BERTopic)**
   - *Tujuan*: Menemukan tema laten percakapan publik secara otomatis (misal: klaster keluhan kabut asap & anak sekolah, klaster mafia tanah/sawit, dan klaster kinerja pemadam kebakaran).
   - *Metode*: Latent Dirichlet Allocation (LDA) atau transformer-based BERTopic.
   - *Validasi*: Evaluasi nilai *Topic Coherence Score ($C_v$)* untuk menentukan jumlah topik paling optimal secara statistik.

---

### VI. EKSPEKTASI LUARAN & MANFAAT PRAKTIS
- **Dashboard Interaktif**: Dashboard 1 halaman (Streamlit / Looker Studio) yang menampilkan 4–6 metrik kunci (distribusi sentimen harian, wordcloud topik per klaster sentimen, video paling banyak memicu kemarahan publik, dan tingkat engagement).
- **Penerima Manfaat**:
  - *Pemangku Kebijakan (BPBD, KLHK, & Pemda)*: Mengetahui respons riil masyarakat dan titik keluhan paling mendesak (misal distribusi bantuan masker atau evakuasi).
  - *Media & Publik*: Memberikan wawasan berbasis data empiris mengenai dinamika perhatian publik terhadap isu keberlanjutan lingkungan.
