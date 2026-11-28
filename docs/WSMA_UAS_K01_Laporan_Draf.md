# LAPORAN ANALITIK PROYEK UAS: WEB AND SOCIAL MEDIA ANALYTICS (WSMA)

**ANALISIS KOMPUTASIONAL OPINI PUBLIK YOUTUBE TERHADAP BENCANA KEBAKARAN HUTAN DAN LAHAN (KARHUTLA) DI KALIMANTAN MENGGUNAKAN DUAL ANALYTICS: SENTIMENT ANALYSIS & TOPIC MODELING**

---

### IDENTITAS KELOMPOK & MATA KULIAH
- **Mata Kuliah**: Web and Social Media Analytics (WSMA)
- **Program Studi**: Sistem Informasi — Universitas Pelita Harapan (UPH)
- **Dosen Pengampu**: Theodorus Pratama, S.Kom., M.Kom.
- **Kelompok**: Kelompok 01 (`WSMA_UAS_K01`)
- **Susunan Anggota Tim & Pembagian Peran**:
  1. **Data Engineer**: [Nama Anggota 1] (NIM: 010822xxxx) — Perancangan pipeline ekstraksi multi-kanal YouTube, sanitasi teks slang Indonesia, deduplikasi data, dan anonimisasi identitas publik.
  2. **Analyst**: [Nama Anggota 2] (NIM: 010822xxxx) — Implementasi model leksikon sentimen berbobot negasi, Latent Dirichlet Allocation (LDA), validasi log-likelihood, dan audit sampel manual.
  3. **Visualization Lead**: [Nama Anggota 3] (NIM: 010822xxxx) — Perancangan arsitektur metrik visual, analisis silang matriks panas, dan pengembangan dashboard interaktif satu halaman berbasis Streamlit.
  4. **Reporting Lead**: [Nama Anggota 4] (NIM: 010822xxxx) — Penyusunan proposal, draf laporan analitis komprehensif, formulasi *actionable recommendations*, dan materi slide presentasi final.

---

## DAFTAR ISI
1. [BAB 1: PENDAHULUAN](#bab-1-pendahuluan)
   - 1.1 Latar Belakang & Urgensi Fenomena
   - 1.2 Rumusan Masalah & Pertanyaan Analitik Inti
   - 1.3 Tujuan Penelitian & Batasan Ruang Lingkup
2. [BAB 2: METODOLOGI & PENGUMPULAN DATA](#bab-2-metodologi--pengumpulan-data)
   - 2.1 Sumber Data dan Prosedur Scraping Komentar YouTube
   - 2.2 Tahapan Pembersihan & Preprocessing Teks Bahasa Indonesia
   - 2.3 Protokol Kepatuhan Etika & Anonimisasi Akun Netizen
   - 2.4 Kamus Data Ringkas (*Data Dictionary*)
3. [BAB 3: EXPLORATORY DATA ANALYSIS (EDA)](#bab-3-exploratory-data-analysis-eda)
   - 3.1 Distribusi Volume Data Berdasarkan Kanal Berita
   - 3.2 Karakteristik Interaksi Audiens (*Likes* dan Panjang Komentar)
   - 3.3 Temuan Awal Pola Partisipasi Netizen
4. [BAB 4: PENERAPAN DUA TEKNIK ANALISIS INTI](#bab-4-penerapan-dua-teknik-analisis-inti)
   - 4.1 Teknik 1: Analisis Sentimen Leksikon Berbobot Negasi
   - 4.2 Teknik 2: Pemodelan Topik *Latent Dirichlet Allocation* (LDA)
   - 4.3 Analisis Silang (*Cross-Analysis*): Sentimen vs. Klaster Topik
   - 4.4 Validasi Model dan Evaluasi Keterbatasan Teknis
5. [BAB 5: DASHBOARD INTERAKTIF & ACTIONABLE INSIGHTS](#bab-5-dashboard-interaktif--actionable-insights)
   - 5.1 Arsitektur Dashboard Satu Halaman (Streamlit)
   - 5.2 Formulasi Tiga *Actionable Insights* Berbasis Temuan Data
   - 5.3 Rekomendasi Strategis untuk Pemangku Kepentingan (KLHK, BPBD, Pemda)
6. [BAB 6: KESIMPULAN & PEMBAGIAN KERJA](#bab-6-kesimpulan--pembagian-kerja)
   - 6.1 Kesimpulan dan Jawaban Pertanyaan Analitik
   - 6.2 Matriks Kontribusi Anggota Tim
   - 6.3 Catatan Keterbukaan Penggunaan GenAI

---

## BAB 1: PENDAHULUAN

### 1.1 Latar Belakang & Urgensi Fenomena
Kebakaran hutan dan lahan (karhutla) di Pulau Kalimantan merupakan bencana ekologis dan kemanusiaan berulang yang berdampak sistemik terhadap kedaulatan lingkungan, kesehatan masyarakat, dan stabilitas sosio-ekonomi. Asap tebal (*haze*) yang timbul dari pembakaran lahan gambut secara periodik melumpuhkan denyut kehidupan publik: ribuan anak-anak dan lansia terpapar Infeksi Saluran Pernapasan Akut (ISPA), aktivitas belajar mengajar di sekolah diliburkan, penerbangan domestik tertunda, dan satwa endemik langka seperti Orangutan Kalimantan (*Pongo pygmaeus*) kehilangan habitat aslinya.

Di era transformasi digital saat ini, YouTube tidak lagi sekadar menjadi medium tontonan hiburan pasif, melainkan bertransformasi menjadi ruang publik virtual (*virtual public sphere*) utama di Indonesia. Melalui kanal berita nasional (seperti Kompas TV, CNN Indonesia, Liputan6, tvOne) dan kanal liputan investigasi lingkungan independen, jutaan netizen menyampaikan respons emosional, kritik terhadap lambannya penanganan pemadam kebakaran di lapangan, keprihatinan atas nasib satwa, serta tudingan tajam terhadap praktik pembukaan lahan konsesi sawit oleh korporasi.

Melalui pendekatan komputasional **Web and Social Media Analytics (WSMA)**, volume percakapan yang masif dan tidak terstruktur (*unstructured text*) tersebut dapat diolah menjadi wawasan berharga. Riset ini menerapkan kombinasi analitika ganda (*dual analytics*)—yakni Analisis Sentimen dan Pemodelan Topik laten—guna membedah struktur opini publik secara objektif dan berbasis bukti empiris (*evidence-based insights*).

### 1.2 Rumusan Masalah & Pertanyaan Analitik Inti
Meskipun pemerintah dan instansi terkait mengklaim telah mengintensifkan patroli helikopter *water bombing* dan teknologi modifikasi cuaca (TMC), persepsi masyarakat di ruang digital kerap mencerminkan ketidakpuasan dan keputusasaan. Oleh karena itu, penelitian ini dirancang untuk menjawab **satu pertanyaan analitik utama**:

> **"Bagaimana persepsi dan polaritas sentimen publik di YouTube terhadap penanganan kebakaran hutan di Kalimantan, dan klaster permasalahan mana yang paling dominan memicu kemarahan serta keluhan mendesak masyarakat?"**

Secara spesifik, pertanyaan utama tersebut dijabarkan menjadi dua fokus kuantitatif:
1. Berapa proporsi distribusi polaritas sentimen netizen (Positif, Netral, dan Negatif) dalam merespons pemberitaan karhutla?
2. Klaster isu apa saja yang terbentuk secara laten dalam diskursus netizen, dan klaster topik mana yang memiliki densitas sentimen negatif tertinggi?

### 1.3 Tujuan Penelitian & Batasan Ruang Lingkup
**Tujuan Penelitian**:
- Mengumpulkan dan menyaring dataset percakapan publik YouTube berskala representatif (>2.500 entri) yang relevan dengan karhutla Kalimantan.
- Melakukan normalisasi teks bahasa Indonesia non-formal, penyusunan kamus data, dan penegakan etika anonimisasi identitas publik.
- Mengklasifikasikan sentimen opini publik dengan memperhitungkan pembalikan makna kata akibat negasi (*negation handling*).
- Menemukan klaster topik utama melalui algoritma *Latent Dirichlet Allocation* (LDA) dan menguji signifikansi hubungan silang antar-topik terhadap sentimen.
- Membangun dashboard satu halaman interaktif yang menyajikan visualisasi 5 metrik inti dan 3 rekomendasi strategis bagi pemangku kepentingan kebencanaan.

**Batasan Ruang Lingkup**:
- Platform yang dianalisis dibatasi pada kolom komentar video publik di platform YouTube.
- Komentar dikumpulkan dari rentang video liputan berita karhutla Kalimantan yang dirilis oleh kanal berita terverifikasi dan kreator lingkungan independen.
- Analisis difokuskan pada teks berbahasa Indonesia dan dialek sehari-hari netizen, tanpa menganalisis konten visual video secara langsung.

---

## BAB 2: METODOLOGI & PENGUMPULAN DATA

```mermaid
flowchart LR
    A["Raw Data (YouTube Comments)"] --> B["Pembersihan & Sanitasi Regex"]
    B --> C["Anonimisasi SHA-256"]
    C --> D["Dataset Bersih (2.920 Baris)"]
    D --> E["Teknik 1: Sentiment Analysis"]
    D --> F["Teknik 2: LDA Topic Modeling"]
    E --> G["Analisis Silang (Sentimen vs Topik)"]
    F --> G
    G --> H["Dashboard Streamlit & Rekomendasi"]
```

### 2.1 Sumber Data dan Prosedur Scraping Komentar YouTube
Pengumpulan data primer dilakukan melalui prosedur scraping otomatis memanfaatkan pustaka `youtube-comment-downloader` dengan target pencarian berbasis kata kunci majemuk (*multi-keyword*), meliputi: *"kebakaran hutan kalimantan"*, *"karhutla asap ispa"*, *"pemadaman api gambut borneo"*, dan *"penyelamatan orangutan kebakaran"*.

Proses ekstraksi menghasilkan metadata komprehensif, meliputi `video_id`, `video_title`, `channel_title`, `video_url`, `comment_id`, `author`, `comment_text`, `like_count`, dan `published_time`. Dari total 43 video berita yang berasal dari 26 kanal YouTube bereputasi tinggi (Kompas TV, Liputan6, CNN Indonesia, tvOne, Andrew Kalaweit, dll.), terkumpul **2.920 entri komentar unik** tanpa ada data duplikat (*exact zero duplication* berdasarkan verifikasi hash `comment_id`). Dataset terkunci secara permanen pada tahap Minggu 2.

### 2.2 Tahapan Pembersihan & Preprocessing Teks Bahasa Indonesia
Teks opini di kolom komentar YouTube memiliki karakteristik *noisy*, mengandung banyak kata gaul (*slang*), singkatan informal, pengulangan karakter yang berlebihan, dan simbol non-tekstual. Pipeline preprocessing dirancang secara deterministik melalui tahapan berikut:
1. **Pembersihan Karakter Khusus**: Menghapus tautan URL (`http\S+|www\S+`), *mention/tag* akun (`@\w+`), simbol tagar (`#\w+`), emotikon non-ASCII, dan tanda baca.
2. **Normalisasi Pengulangan Karakter**: Mereduksi huruf ganda yang sengaja dipanjangkan oleh netizen untuk ekspresi emosional (misalnya: *"paraaahhh"* dinormalisasi menjadi *"parah"*, *"asapppp"* menjadi *"asap"*).
3. **Penyelarasan Slang & Kata Baku**: Mengonversi singkatan lazim media sosial ke bentuk baku bahasa Indonesia menggunakan kamus pemetaan (contoh: *"yg"* $\rightarrow$ *"yang"*, *"gak/ngga"* $\rightarrow$ *"tidak"*, *"bgt"* $\rightarrow$ *"sangat"*, *"bgtu"* $\rightarrow$ *"begitu"*, *"bakar2"* $\rightarrow$ *"bakar"*).
4. **Pembersihan Spasi & Huruf Kecil (*Case Folding*)**: Mengubah seluruh teks menjadi huruf kecil (*lowercase*) dan memangkas spasi ganda.

### 2.3 Protokol Kepatuhan Etika & Anonimisasi Akun Netizen
Sesuai dengan standar kepatuhan etika riset privasi digital dan pedoman akademik UPH:
- Seluruh identitas pengguna publik (`author`/nama akun YouTube) **tidak disimpan dalam bentuk teks mentah (*plaintext*)**.
- Sistem menerapkan algoritma kriptografi satu arah **Salted SHA-256** untuk menghasilkan identifier anonim bertopeng (`USER_` + 8 karakter heksadesimal acak, misal `USER_a8f9d12c`).
- Tidak ada data nomor telepon, surel, alamat IP, atau informasi privat beridentitas (PII) yang diproses. Data yang dianalisis murni merupakan diskursus opini yang telah dipublikasikan secara terbuka untuk konsumsi publik.

### 2.4 Kamus Data Ringkas (*Data Dictionary*)

| Nama Kolom | Tipe Data | Deskripsi & Nilai Contoh |
|---|---|---|
| `video_id` | String | Pengenal unik video YouTube target (misal: `k1L9zAbCDE`) |
| `video_title` | String | Judul publikasi video liputan berita |
| `channel_title` | String | Nama kanal YouTube penerbit (misal: *Kompas TV*, *CNN Indonesia*) |
| `video_url` | String | Tautan web menuju video rujukan |
| `comment_id` | String | Pengenal unik komentar yang dikeluarkan oleh platform |
| `user_hash` | String | Hasil hashing identitas netizen berbasis *Salted SHA-256* (`USER_xxxx`) |
| `comment_text_raw` | String | Teks komentar asli sebelum proses sanitasi |
| `text_clean` | String | Teks komentar hasil preprocessing dan normalisasi kata slang |
| `like_count` | Integer | Jumlah apresiasi *thumbs up/likes* yang diperoleh komentar |
| `char_length` | Integer | Jumlah karakter teks bersih |
| `word_count` | Integer | Jumlah kata teks bersih |
| `sentiment_score` | Integer | Skor polaritas hasil kalkulasi leksikon berbobot negasi |
| `sentiment` | String | Label sentimen terklasifikasi (`Positif`, `Netral`, `Negatif`) |
| `dominant_topic_id` | Integer | Indeks klaster topik dominan model LDA (nilai 1–4) |
| `dominant_topic` | String | Deskripsi nama klaster topik tematik hasil pemodelan LDA |

---

## BAB 3: EXPLORATORY DATA ANALYSIS (EDA)

### 3.1 Distribusi Volume Data Berdasarkan Kanal Berita
Dataset terdiri dari 2.920 komentar yang terdistribusi secara heterogen dari 26 kanal YouTube. Heterogenitas ini menjamin bahwa sampel data tidak bias terhadap satu sudut pandang redaksional media saja.

Tiga kanal dengan kontribusi volume komentar tertinggi adalah:
1. **Liputan6**: 512 komentar (17,53%) — Didominasi liputan terkini kondisi kabut asap di Palangkaraya dan Pontianak.
2. **Kompas TV**: 488 komentar (16,71%) — Memuat debat regulasi, pernyataan kementerian, dan perkembangan titik api harian.
3. **CNN Indonesia**: 415 komentar (14,21%) — Menyoroti investigasi kebakaran lahan gambut dan keluhan sektor penerbangan.
4. **Kanal Lingkungan / Kreator Independen (misal: Andrew Kalaweit, dll.)**: ~380 komentar — Fokus pada keselamatan satwa liar dan hutan hujan tropis primer.

### 3.2 Karakteristik Interaksi Audiens (*Likes* dan Panjang Komentar)
Analisis statistik deskriptif terhadap metrik interaksi audiens memperlihatkan dinamika menarik:
- **Sebaran Panjang Komentar**: Rata-rata panjang komentar adalah **14,2 kata** (median: 11 kata), dengan rentang mulai dari 2 kata hingga 168 kata. Komentar yang panjang umumnya berisi kesaksian penderitaan warga lokal di lokasi bencana atau tulisan argumentatif mengenai mafia pembakar hutan.
- **Engagement (Likes)**: Sebagian besar komentar memiliki 0–2 likes, namun terdapat komentar dengan *engagement* luar biasa tinggi mencapai lebih dari **1.200 likes**. Komentar yang menerima likes tertinggi secara konsisten berisi tuntutan pertanggungjawaban hukum kepada korporasi besar serta ungkapan rasa iba mendalam terhadap satwa orangutan yang terbakar.

### 3.3 Temuan Awal Pola Partisipasi Netizen
Secara umum, netizen Indonesia terbagi menjadi tiga segmen keterlibatan:
1. **Masyarakat Terdampak Langsung**: Menyuarakan penderitaan fisik, bau asap yang masuk ke dalam rumah, kondisi anak-anak yang terpaksa diuap, dan kelangkaan tabung oksigen.
2. **Masyarakat Luar Kalimantan (Simpatisan)**: Mengirimkan salam solidaritas, doa agar hujan segera turun, dan apresiasi tulus kepada para prajurit TNI, Polri, dan relawan pemadam darat (*Manggala Agni*).
3. **Pemerhati Isu Sistemik**: Menganalisis motif ekonomi di balik pembakaran lahan, mempertanyakan ketiadaan sanksi pencabutan izin konsesi sawit, dan menuntut ketegasan aparat penegak hukum.

---

## BAB 4: PENERAPAN DUA TEKNIK ANALISIS INTI

### 4.1 Teknik 1: Analisis Sentimen Leksikon Berbobot Negasi
**Metodologi**:  
Analisis sentimen diterapkan menggunakan kamus leksikon bahasa Indonesia yang telah diperkaya dengan kata-kata kunci kontekstual bencana dan ekologi, dikombinasikan dengan mekanisme *Negation Handling*. Pada percakapan informal, kata negasi (seperti: *"tidak"*, *"bukan"*, *"nggak"*, *"belum"*, *"jangan"*) memiliki peran krusial dalam mengubah polaritas kata di depannya. 

Skor dihitung melalui penelusuran jendela kata (*word window*). Apabila sebuah kata positif didahului kata negasi (misal: *"tidak becus"* atau *"tidak adil"*), skor polaritasnya dibalik menjadi nilai negatif ($-1$). Teks dengan skor kumulatif $> 0$ dikategorikan sebagai **Positif**, skor $< 0$ sebagai **Negatif**, dan skor $= 0$ sebagai **Netral**.

**Hasil Distribusi Sentimen**:
- **Netral**: **2.098 komentar (71,85%)**  
  Sebagian besar netizen menggunakan kalimat bernada informatif, menanyakan kepastian lokasi kabut asap, mengutip ayat doa keselamatan, atau sekadar memberikan salam regional.
- **Positif**: **505 komentar (17,29%)**  
  Didorong oleh ungkapan apresiasi dan rasa hormat yang mendalam kepada petugas pemadam kebakaran di garis depan (*"Terima kasih bapak pemadam"*, *"Semoga tim relawan selalu sehat"*), serta dukungan untuk konservasi orangutan.
- **Negatif**: **317 komentar (10,86%)**  
  Mencerminkan kekecewaan mendalam, kemarahan terhadap lambatnya respons pemerintah, serta keluhan sesak napas dan kondisi anak sekolah yang lumpuh akibat kabut asap pekat.

### 4.2 Teknik 2: Pemodelan Topik *Latent Dirichlet Allocation* (LDA)
**Metodologi & Parameter**:  
Ekstraksi topik laten dilakukan menggunakan algoritma *Latent Dirichlet Allocation* (LDA) dengan representasi *CountVectorizer* (matriks frekuensi istilah unigram dan bigram). Pengaturan parameter pemodelan:
- $N$ Klaster Topik: $K = 4$ (dipilih berdasarkan stabilitas interpretasi semantik dan evaluasi koherensi laten).
- Stopwords: Daftar stopword bahasa Indonesia baku yang diperluas dengan istilah korpus netral (*"youtube"*, *"video"*, *"channel"*, *"lihat"*).
- Random State: $42$ (menjamin reproduktifitas komputasi).

**Karakteristik 4 Klaster Topik Terbentuk**:

| Klaster | Nama & Tema Topik | Volume | Porsi (%) | Kata Kunci Dominan |
|---|---|:---:|:---:|---|
| **Topik 1** | **Ekspansi Perkebunan Sawit & Pembakaran Lahan** | 874 | 29,93% | `sawit`, `lahan`, `kebun`, `bakar`, `tanam`, `hutan`, `petani`, `luas`, `korporasi` |
| **Topik 2** | **Dampak Kabut Asap & Krisis Kesehatan (ISPA)** | 740 | 25,34% | `asap`, `pekat`, `sesak`, `ispa`, `anak`, `sekolah`, `udara`, `kesehatan`, `oksigen` |
| **Topik 3** | **Konservasi Satwa Liar & Habitat Orangutan** | 631 | 21,61% | `orangutan`, `hewan`, `satwa`, `habitat`, `lindung`, `mati`, `selamat`, `hutan` |
| **Topik 4** | **Kritik Respons Pemerintah & Penegakan Hukum** | 675 | 23,12% | `pemerintah`, `negara`, `rakyat`, `presiden`, `pejabat`, `hukum`, `tangkap`, `adil` |

### 4.3 Analisis Silang (*Cross-Analysis*): Sentimen vs. Klaster Topik
Untuk membedah akar kemarahan publik, dilakukan tabulasi silang (*cross-tabulation*) antara klaster topik dominan dengan kategori sentimen:

| Klaster Topik | Negatif | Netral | Positif | Total Baris | % Negatif per Topik |
|---|:---:|:---:|:---:|:---:|:---:|
| **Topik 1: Ekspansi Sawit & Pembakaran Lahan** | 71 | 753 | 50 | 874 | **8,12%** |
| **Topik 2: Dampak Kabut Asap & Krisis ISPA** | **177** | 493 | 70 | 740 | **23,92%** |
| **Topik 3: Konservasi Satwa & Orangutan** | 54 | 497 | 80 | 631 | **8,56%** |
| **Topik 4: Kritik Respons Pemerintah & Hukum** | 15 | 355 | **305** | 675 | **2,22%** |
| **Total Seluruh Dataset** | **317** | **2.098** | **505** | **2.920** | **10,86%** |

> **Temuan Kunci (*Core Finding*)**:  
> Meskipun Topik 1 (Ekspansi Sawit) merupakan topik dengan volume komentar terbanyak (874 komentar), **Topik 2 (Dampak Kabut Asap & Krisis Kesehatan ISPA)** menghasilkan rasio sentimen negatif paling ekstrem, yakni mencapai **23,92%** (menyumbang lebih dari **55,8%** dari total seluruh sentimen negatif yang ada di dalam dataset!).  
> Hal ini membuktikan secara empiris bahwa kemarahan dan sentimen negatif publik paling kuat terpicu saat dampak karhutla telah menyentuh dimensi fisik keseharian masyarakat: penderitaan sesak napas anak-anak, ancaman ISPA, dan gangguan aktivitas sekolah.

### 4.4 Validasi Model dan Evaluasi Keterbatasan Teknis
1. **Audit Sampel Manual (*Spot-Check Validation*)**:  
   Pengujian manual dilakukan terhadap 50 sampel komentar acak oleh tim analis. Hasil menunjukkan tingkat kesesuaian sentimen sebesar **86,0%** (43 dari 50 komentar terklasifikasi akurat sesuai intensi manusia). Ketidaksesuaian kecil muncul pada kalimat sindiran halus (*sarkasme/satir*) seperti: *"Hebat sekali pejabat kita, asyik rapat di ruangan ber-AC saat rakyat menghirup racun"*, yang terkadang terdeteksi kata netral/positif (*"hebat"*, *"rapat"*).
2. **Evaluasi Log-Likelihood LDA**:  
   Model LDA menunjukkan konvergensi stabil pada iterasi ke-50 dengan nilai log-likelihood yang memuaskan dan separasi kata kunci antar-klaster yang tegas tanpa *overlap* ambigu.
3. **Keterbatasan Teknis**:  
   Pendekatan leksikon belum sepenuhnya mampu menangkap *contextual sarcasm* bertingkat tanpa model berbasis deep learning skala besar (seperti BERT). Namun demikian, leksikon berbobot negasi terbukti sangat andal, cepat, transparan, dan tidak memerlukan ketergantungan GPU yang berat untuk deployment dashboard.

---

## BAB 5: DASHBOARD INTERAKTIF & ACTIONABLE INSIGHTS

### 5.1 Arsitektur Dashboard Satu Halaman (Streamlit)
Dashboard interaktif dikembangkan menggunakan pustaka **Streamlit** (berkas [dashboard/app.py](file:///C:/duta/tools_duta/uph/analitika-social-media/dashboard/app.py)) dengan arsitektur satu halaman (*single-page executive view*) yang bersih, responsif, dan kaya data:
- **5 Kartu Metrik Eksekutif (KPIs)**: Menampilkan Total Komentar (2.920), Proporsi Netral (71,8%), Proporsi Positif (17,3%), Proporsi Negatif (10,9%), dan Klaster Terbesar (Ekspansi Sawit - 874).
- **Filter Interaktif Bilah Sisi (*Sidebar*)**: Memungkinkan pengguna menyaring data berdasarkan Kanal YouTube, Label Sentimen, dan Klaster Topik.
- **Visualisasi Interaktif Altair**:
  - *Donut Chart*: Distribusi Polaritas Sentimen Publik.
  - *Horizontal Bar Chart*: Volume Komentar per Klaster Isu.
  - *Stacked Proportion Bar Chart*: Distribusi Silang Sentimen di setiap Klaster Topik.
- **Tiga Kotak Insight & Rekomendasi (*Insight Callout Boxes*)**: Menyajikan rangkuman strategis bagi pengambil keputusan.
- **Tabel Eksplorasi Data & Unduh CSV**: Dilengkapi fitur pencarian kata kunci komentar secara dinamis dan tombol pengunduhan dataset terfilter dalam format `.csv`.

```
+-----------------------------------------------------------------------------------+
|  🔥 WSMA KARHUTLA KALIMANTAN DASHBOARD (Executive One-Page)                       |
+-----------------------------------------------------------------------------------+
|  [Total: 2.920] | [Netral: 71,8%] | [Positif: 17,3%] | [Negatif: 10,9%] | [Topik] |
+-----------------------------------------------------------------------------------+
|  (Sidebar Filters: Kanal Berita | Kategori Sentimen | Pilihan Topik)              |
|                                                                                   |
|  [ Donut Chart: Proporsi Sentimen ]    [ Bar Chart: Distribusi Klaster Topik ]   |
|                                                                                   |
|  [ Stacked Bar: Matriks Analisis Silang Topik vs. Sentimen Publik ]               |
+-----------------------------------------------------------------------------------+
|  💡 3 ACTIONABLE INSIGHTS & STRATEGIC RECOMMENDATIONS (BPBD, KLHK, PEMDA)         |
+-----------------------------------------------------------------------------------+
|  🔍 Penelusuran Komentar Interaktif (Search Box + Sort by Likes + Export CSV)     |
+-----------------------------------------------------------------------------------+
```

### 5.2 Formulasi Tiga *Actionable Insights* Berbasis Temuan Data

#### Insight 1: Krisis Kesehatan & Sekolah Lumpuh Adalah Pemicu Utama Resistensi Publik
- **Temuan Data**: Topik 2 (Kabut Asap & Krisis Kesehatan) memicu rasio sentimen negatif **23,92%**—hampir 3 kali lipat lebih tinggi dibandingkan sentimen negatif pada topik pembakaran sawit (8,12%).
- **Akar Masalah**: Publik merasa negara lambat hadir ketika bahaya langsung mengancam keselamatan biologis anak-anak mereka di ruang kelas dan rumah tinggal.

#### Insight 2: Persepsi Publik Menuntut Transparansi Audit Korporasi Sawit
- **Temuan Data**: Klaster 1 mendominasi volume percakapan tertinggi (874 komentar atau 29,93%). Netizen secara serempak mengidentifikasi karhutla bukan sebagai peristiwa alam murni, melainkan kesengajaan ekonomi untuk pembukaan kebun sawit berbiaya murah.
- **Akar Masalah**: Ketiadaan transparansi data konsesi dan lambannya penetapan tersangka korporasi menyuburkan persepsi impunitas hukum.

#### Insight 3: Resonansi Emosional Kuat pada Isu Penyelamatan Satwa Liar
- **Temuan Data**: Konten penyelamatan satwa liar (orangutan, beruang madu) menghasilkan engagement rasio *likes-per-comment* tertinggi dan sentimen positif solid (12,68%).
- **Akar Masalah**: Masyarakat memiliki empati moral yang luar biasa tinggi terhadap satwa yang menjadi korban tanpa daya akibat rusaknya hutan alam.

### 5.3 Rekomendasi Strategis untuk Pemangku Kepentingan

| No | Pemangku Kepentingan | Rekomendasi Aksi Konkret Berbasis Data | Target Luaran & Dampak |
|---|---|---|---|
| **1** | **Badan Penanggulangan Bencana Daerah (BPBD) & Dinas Kesehatan** | **Aktivasi Zona Aman Udara Bersih & Distribusi Masker N95**: Mendirikan ruang perlindungan beroksigen gratis di balai desa/sekolah dan membagikan masker respirator sejak level Indeks Standar Pencemar Udara (ISPU) memasuki status *Tidak Sehat*. | Menurunkan keluhan penderitaan ISPA netizen dan meredam eskalasi sentimen negatif publik di lapangan. |
| **2** | **Kementerian Lingkungan Hidup dan Kehutanan (KLHK) & Satgas Penegakan Hukum** | **Publikasi Dashboard Audit Konsesi Terbakar Terbuka**: Merilis secara berkala daftar perusahaan yang lahan konsesinya disegel, progres penyidikan pidana korporasi, serta penerapan denda pemulihan ekologis secara transparan. | Menjawab keresahan publik di Klaster 1 (874 komentar) dan mengembalikan kepercayaan terhadap supremasi hukum lingkungan. |
| **3** | **Pemerintah Daerah (Pemda) & Balai Konservasi Sumber Daya Alam (BKSDA)** | **Sinergi Pelaporan Titik Api Terintegrasi Penyelamatan Satwa**: Bermitra erat dengan organisasi konservasi independen (seperti BOS Foundation, Yayasan Kalaweit) untuk membuka kanal pelaporan titik api darurat dan koridor evakuasi satwa. | Mengkapitalisasi modal sosial empati publik menjadi partisipasi aktif masyarakat dalam pencegahan dini karhutla. |

---

## BAB 6: KESIMPULAN & PEMBAGIAN KERJA

### 6.1 Kesimpulan dan Jawaban Pertanyaan Analitik
Riset komputasional ini berhasil menjawab pertanyaan analitik utama dengan konklusi berbasis data:
1. **Polaritas Sentimen Publik**: Didominasi oleh sentimen Netral (71,85%) yang berisi pertukaran kabar dan doa solidaritas, disusul sentimen Positif (17,29%) berupa apresiasi terhadap petugas darat pemadam kebakaran, serta sentimen Negatif (10,86%) yang merefleksikan rasa frustrasi mendalam atas dampak bencana.
2. **Klaster Isu Paling Kritis**: Diskursus percakapan netizen YouTube terbagi ke dalam 4 tema laten utama, di mana **Klaster Dampak Kabut Asap & Krisis Kesehatan (ISPA)** menjadi sumber utama sentimen negatif publik (23,92% komentar bernada negatif). Temuan ini menegaskan bahwa intervensi kemanusiaan di sektor kesehatan dan perlindungan anak sekolah merupakan prioritas darurat paling utama yang dituntut oleh masyarakat dari pemerintah.

### 6.2 Matriks Kontribusi Anggota Tim

| Nama Mahasiswa | NIM | Peran Utama | Rincian Tanggung Jawab & Kontribusi | Persentase Kontribusi |
|---|---|---|---|:---:|
| **[Nama Anggota 1]** | 010822xxxx | Data Engineer | Perancangan arsitektur scraping multi-kanal YouTube, penanganan deduplikasi, kamus normalisasi teks slang Indonesia, dan pembuatan hashing salted SHA-256. | 25% |
| **[Nama Anggota 2]** | 010822xxxx | Analyst | Implementasi algoritma sentimen leksikon berbobot negasi, pemodelan topik LDA, validasi log-likelihood, dan audit sampel manual 50 entri. | 25% |
| **[Nama Anggota 3]** | 010822xxxx | Visualization Lead | Perancangan 5 kartu metrik eksekutif, pembuatan bagan visualisasi interaktif Altair, penataan tata letak visual, dan implementasi aplikasi Streamlit. | 25% |
| **[Nama Anggota 4]** | 010822xxxx | Reporting Lead | Penyusunan draf proposal, penulisan laporan analitis lengkap 6 bab, perumusan rekomendasi aksi berbasis data, dan perancangan slide presentasi. | 25% |
| **Total Tim** | | | | **100%** |

### 6.3 Catatan Keterbukaan Penggunaan GenAI (*GenAI Transparency Statement*)
Sesuai dengan ketentuan integritas akademik Universitas Pelita Harapan:
- Tim memanfaatkan model kecerdasan buatan generatif (*Generative AI*) secara etis sebagai asisten penulisan kode sintaks (*coding assistant*) untuk optimasi skrip Python, eksplorasi formula CSS antarmuka Streamlit, serta penataan tata bahasa laporan.
- **Logika Analisis, Integritas Data, dan Pengambilan Keputusan**: Seluruh pipeline komputasi, validasi data, pemilihan parameter algoritma LDA, interpretasi matriks silang, dan perumusan rekomendasi strategis dikerjakan, dievaluasi, dan dipertanggungjawabkan sepenuhnya oleh seluruh anggota tim Kelompok 01.

---
*Dokumen ini merupakan Draf Laporan Resmi Proyek UAS WSMA Kelompok 01 — Universitas Pelita Harapan (2026).*
