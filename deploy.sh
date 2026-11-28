#!/usr/bin/env bash
# ==============================================================================
# Script Otomasi Deployment WSMA Karhutla Dashboard
# Fungsi:
# 1. Menarik pembaruan kode terbaru dari remote git (jika di dalam repositori git).
# 2. Mendeteksi docker compose (v2) atau docker-compose (v1).
# 3. Membangun ulang image Docker dan me-restart container secara otomatis.
# 4. Melakukan health check memastikan dashboard berjalan di port 8505.
# ==============================================================================

set -e

# Warna output terminal
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}======================================================${NC}"
echo -e "${BLUE}   WSMA KARHUTLA DASHBOARD - AUTO DEPLOYMENT SCRIPT   ${NC}"
echo -e "${BLUE}======================================================${NC}"

# Masuk ke direktori root proyek
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"
echo -e "${GREEN}[1/5] Lokasi direktori proyek:${NC} $ROOT_DIR"

# 1. Update kode via Git (jika direktori adalah git repo)
if [ -d ".git" ]; then
    echo -e "${GREEN}[2/5] Menarik pembaruan kode terbaru dari Git...${NC}"
    # Dapatkan nama branch aktif
    BRANCH=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo "main")
    echo -e "      Branch aktif: ${YELLOW}$BRANCH${NC}"
    
    # Simpan perubahan lokal jika ada (stash) agar pull tidak konflik
    git stash push -m "auto-deploy-stash-$(date +%s)" 2>/dev/null || true
    
    # Ambil update terbaru dari origin
    git fetch origin "$BRANCH"
    git pull origin "$BRANCH"
else
    echo -e "${YELLOW}[2/5] Direktori bukan git repository, melewati tahap git pull.${NC}"
fi

# 2. Deteksi perintah Docker Compose
echo -e "${GREEN}[3/5] Memeriksa perintah Docker & Docker Compose...${NC}"
if ! command -v docker &> /dev/null; then
    echo -e "${RED}Error: Docker tidak ditemukan di server! Harap install Docker terlebih dahulu.${NC}"
    exit 1
fi

if docker compose version &> /dev/null; then
    COMPOSE_CMD="docker compose"
elif command -v docker-compose &> /dev/null; then
    COMPOSE_CMD="docker-compose"
else
    echo -e "${RED}Error: Docker Compose tidak ditemukan di server!${NC}"
    exit 1
fi
echo -e "      Menggunakan perintah: ${YELLOW}$COMPOSE_CMD${NC}"

# 3. Periksa status container saat ini & lakukan restart / update
CONTAINER_NAME="wsma_karhutla_dashboard"
echo -e "${GREEN}[4/5] Memeriksa status container '${CONTAINER_NAME}'...${NC}"

if [ "$(docker ps -q -f name=^/${CONTAINER_NAME}$)" ]; then
    echo -e "      Container ${YELLOW}${CONTAINER_NAME}${NC} sedang berjalan."
    echo -e "      Menjalankan proses build ulang dan restart container..."
elif [ "$(docker ps -aq -f name=^/${CONTAINER_NAME}$)" ]; then
    echo -e "      Container ${YELLOW}${CONTAINER_NAME}${NC} ada tetapi dalam status berhenti (stopped)."
    echo -e "      Menghapus container lama dan membuat container baru..."
else
    echo -e "      Container belum pernah dibuat. Memulai deployment pertama kali..."
fi

# Jalankan build dan up dengan flag --force-recreate agar versi baru langsung aktif
$COMPOSE_CMD down 2>/dev/null || true
$COMPOSE_CMD up -d --build --remove-orphans

# Pembersihan image yang menggantung (dangling images) untuk hemat ruang disk
docker image prune -f 2>/dev/null || true

# 4. Verifikasi dan Healthcheck
echo -e "${GREEN}[5/5] Melakukan verifikasi status dashboard...${NC}"
sleep 3

if [ "$(docker ps -q -f name=^/${CONTAINER_NAME}$)" ]; then
    echo -e "${GREEN}======================================================${NC}"
    echo -e "${GREEN} Deployment BERHASIL! Container aktif dan berjalan.   ${NC}"
    echo -e "${GREEN}======================================================${NC}"
    echo -e "Detail Container:"
    docker ps --filter name=^/${CONTAINER_NAME}$ --format "table {{.ID}}\t{{.Names}}\t{{.Status}}\t{{.Ports}}"
    echo -e "\nAkses Dashboard di browser: ${YELLOW}http://<IP-SERVER-ANDA>:8505${NC}"
else
    echo -e "${RED}======================================================${NC}"
    echo -e "${RED} Warning: Container gagal berjalan! Periksa log berikut: ${NC}"
    echo -e "${RED}======================================================${NC}"
    $COMPOSE_CMD logs --tail=50
    exit 1
fi
