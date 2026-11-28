# Dockerfile untuk Dashboard WSMA Karhutla (Streamlit)
FROM python:3.12-slim

WORKDIR /app

# Hindari buffering output
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Install curl untuk healthcheck
RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*

# Install dependensi python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy seluruh source code dashboard beserta data
COPY . .

# Expose port default Streamlit
EXPOSE 8505

HEALTHCHECK CMD curl --fail http://localhost:8505/_stcore/health || exit 1

# Jalankan Streamlit
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8505", "--server.address=0.0.0.0", "--server.headless=true"]
