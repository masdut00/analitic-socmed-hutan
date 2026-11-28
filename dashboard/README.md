# WSMA Karhutla Analytics Dashboard

Dashboard interaktif berbasis **Streamlit** untuk visualisasi analitika persepsi publik dan klaster isu kebakaran hutan di Kalimantan (YouTube Comments Analytics) — Proyek UAS Web & Social Media Analytics UPH.

---

## 1. Menjalankan di Komputer Lokal (Local Machine)

Gunakan virtual environment yang sudah ada di komputer Anda (`C:\duta\venv`):

```powershell
# Pastikan berada di folder proyek
cd C:\duta\tools_duta\uph\analitika-social-media

# Jalankan dashboard via venv
& "C:\duta\venv\Scripts\streamlit.exe" run dashboard/app.py
```

Aplikasi otomatis terbuka di browser pada alamat:  
👉 **`http://localhost:8505`**

---

## 2. Deploy ke Server VPS (Docker Compose)

Folder `dashboard/` ini sudah dibuat **self-contained** (lengkap dengan data, Dockerfile, dan docker-compose.yml) sehingga sangat mudah di-deploy di VPS Linux/Ubuntu:

### Langkah Deploy di VPS:
1. Salin / git clone folder `dashboard` ke VPS Anda:
   ```bash
   scp -r dashboard user@IP_VPS:/home/user/
   ```
2. Masuk ke folder dashboard di VPS:
   ```bash
   cd dashboard
   ```
3. Jalankan dengan Docker Compose:
   ```bash
   docker compose up -d --build
   ```
4. Dashboard otomatis aktif di background! Akses melalui browser:  
   👉 **`http://IP_VPS_ANDA:8505`**

### Perintah Berguna di VPS:
- **Melihat status log**: `docker compose logs -f`
- **Menghentikan container**: `docker compose down`
- **Restart container**: `docker compose restart`
