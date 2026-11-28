---
name: reproducible-notebook-audit
description: Use when auditing, refactoring, or testing Jupyter notebooks before submission to ensure zero-error execution under Restart and Run All
---

# Reproducible Notebook Audit & Verification

## Overview
Protokol pengujian dan audit mutu teknis untuk Jupyter Notebook sebelum dikumpulkan. Memastikan seluruh notebook bebas error eksekusi, mematuhi persyaratan *Restart and Run All*, serta memenuhi standar dokumentasi GenAI UPH.

---

## When to Use
- Menguji notebook EDA pada Minggu 2 sebelum dikumpulkan.
- Menguji notebook analisis inti pada Minggu 3 dan Minggu 5.
- Memeriksa kebersihan dependensi dan portabilitas kode antar laptop anggota kelompok.

---

## The 6-Point Audit Checklist

Setiap notebook wajib lolos 6 kriteria audit sebelum dikumpulkan:

- [ ] **1. Sequential Execution**: Nomor eksekusi sel berurutan rapi `[1], [2], [3], ...` tanpa sel yang melompat (*out-of-order*).
- [ ] **2. Relative Paths Only**: Tidak ada *hardcoded path* lokal (seperti `C:\Users\Nama\...` atau `/Users/laptop/...`). Gunakan relative path (`data/raw/...`, `data/processed/...`).
- [ ] **3. Pinned Seeds (Reproducibility)**: Seluruh pemodelan acak (LDA, train-test split, sample) mengunci nilai seed (`random_state=42` atau `seed=42`).
- [ ] **4. Clean Dependencies (`requirements.txt`)**: Seluruh pustaka eksternal (`pandas`, `gensim`, `transformers`, `seaborn`, dll.) terdaftar dengan jelas.
- [ ] **5. GenAI Prompt Documentation Cell**: Terdapat sel markdown khusus di akhir notebook yang mencatat prompt AI yang digunakan, tujuannya, dan penyesuaian yang dilakukan.
- [ ] **6. Output Hygiene**: Tidak menyisakan pesan error tersembunyi, peringatan deprecation berkepanjangan, atau dump teks mentah yang berantakan.

---

## Sel Dokumentasi GenAI Wajib (Format UPH)

Tambahkan sel Markdown di akhir setiap notebook:

```markdown
## Lampiran: Catatan Penggunaan Generative AI
Sesuai dengan ketentuan etika akademik proyek WSMA UPH, berikut adalah catatan prompt AI yang digunakan dalam pengembangan notebook ini:

| No | Komponen Kode / Analisis | Tool GenAI | Ringkasan Prompt yang Digunakan | Penyesuaian / Verifikasi Mandiri |
|---|---|---|---|---|
| 1 | Pembersihan teks regex | ChatGPT / Claude | "Buatkan fungsi regex python untuk membersihkan mention, URL, dan pengulangan huruf > 2 kali pada tweet bahasa Indonesia" | Menguji regex terhadap 10 sampel teks lokal dan memverifikasi kata negasi tetap aman |
| 2 | Hyperparameter LDA | Antigravity | "Bagaimana cara looping coherence score C_v untuk Gensim LdaMulticore?" | Menyesuaikan pass=10 dan workers sesuai kapasitas CPU tim |
```

---

## Uji Otomatis via Terminal

Sebelum menyerahkan notebook (`.ipynb`), jalankan pengujian simulasi *Restart and Run All* melalui terminal:

```powershell
# Uji eksekusi notebook dari awal sampai akhir tanpa GUI
jupyter nbconvert --to notebook --execute "WSMA_UAS_K[no]_[luaran].ipynb" --output "test_run.ipynb"
```

Jika perintah di atas selesai dengan kode status `0` tanpa *CellExecutionError*, notebook terverifikasi 100% aman untuk dinilai oleh dosen.

---

## Kesalahan Umum & Solusi

1. **Path Berkas Menggunakan Direktori Komputer Pribadi**:
   - *Salah*: `pd.read_csv("C:/Users/Budi/Documents/dataset.csv")`
   - *Solusi*: Simpan dataset di dalam folder proyek:
     ```python
     from pathlib import Path
     DATA_DIR = Path("data")
     df = pd.read_csv(DATA_DIR / "dataset_bersih.csv")
     ```

2. **Perintah `pip install` Aktif di Sel Notebook**:
   - *Salah*: Membiarkan `!pip install transformers` berjalan di tengah notebook.
   - *Solusi*: Buat sel setup di awal atau buat file `requirements.txt` terpisah.

3. **Plot Grafik Tidak Muncul Setelah Kernel Restart**:
   - *Salah*: Bergantung pada variabel global dari sel sebelumnya yang terhapus.
   - *Solusi*: Pastikan setiap sel visualisasi mengimpor `matplotlib.pyplot as plt` atau didefinisikan secara independen.
