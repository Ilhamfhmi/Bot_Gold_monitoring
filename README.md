# 🪙 Antam Gold Sniper Bot

![Python Version](https://img.shields.io/badge/python-3.10%2B-blue?style=for-the-badge&logo=python)
![Selenium](https://img.shields.io/badge/Selenium-4.0%2B-43B02A?style=for-the-badge&logo=selenium)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

**Antam Gold Sniper Bot** adalah bot otomatisasi berbasis Python untuk memantau ketersediaan stok Emas Batangan di website resmi Logam Mulia (Antam).

Bot ini menggunakan **Selenium** untuk mensimulasikan browser dan mengecek stok secara berkala. Jika stok tersedia, bot akan langsung mengirimkan notifikasi **Real-Time** ke Telegram Anda, lengkap dengan link pembelian.

---

## 🚀 Fitur Utama

- **Automated Monitoring:** Mengecek halaman katalog secara terus-menerus dengan interval waktu yang bisa diatur.
- **Anti-Bot Bypass:** Menggunakan *User-Agent* khusus dan teknik *browsing* yang menyerupai manusia untuk menghindari blokir (Error 403).
- **Instant Notification:** Terintegrasi dengan Telegram Bot API. Pesan masuk detik itu juga saat stok *Ready*.
- **Headless Mode:** Bisa berjalan di background (tanpa membuka jendela browser) untuk penggunaan di server/VPS.
- **Error Handling:** Otomatis mencoba ulang (retry) jika terjadi gangguan koneksi internet.

---

## 🛠️ Tech Stack

| Komponen | Teknologi | Deskripsi |
| :--- | :--- | :--- |
| **Language** | Python 3.10+ | Bahasa pemrograman utama |
| **Automation** | Selenium Webdriver | Engine untuk kontrol browser |
| **Notification** | Requests | Mengirim HTTP request ke API Telegram |
| **Config** | Python-dotenv | Manajemen variabel lingkungan (.env) |

---

## ⚙️ Cara Instalasi & Penggunaan

Ikuti langkah-langkah berikut untuk menjalankan bot di komputer Anda:

### 1. Clone Repository
Download source code project ini ke komputer lokal Anda:
```bash
git clone [https://github.com/Ilhamfhmi/Bot_Gold_monitoring.git](https://github.com/Ilhamfhmi/Bot_Gold_monitoring.git)
cd Bot_Gold_monitoring
```

### 2. Install Dependencies
Pastikan Python sudah terinstall, lalu install library yang dibutuhkan:
```bash
pip install -r requirements.txt
```

### 3. Konfigurasi Environment (.env)
Buat file baru bernama `.env` di dalam folder project, lalu isi dengan data berikut:
```env
TELEGRAM_BOT_TOKEN=token_bot_telegram_kamu
TELEGRAM_CHAT_ID=chat_id_telegram_kamu
TARGET_URL=[https://www.logammulia.com/id/purchase/gold](https://www.logammulia.com/id/purchase/gold)
CHECK_INTERVAL=60
```
> **Note:** `CHECK_INTERVAL` adalah jeda waktu (dalam detik) antar pengecekan.

### 4. Jalankan Bot
Ketik perintah berikut di terminal:
```bash
python main.py
```

---

## 📸 Preview Notifikasi

Contoh pesan yang akan masuk ke Telegram Anda:

> 🚨 **STOK DITEMUKAN!**
>
> **Produk:** Emas Batangan 10 gr
> **Harga:** Rp 10.500.000
> **Status:** Ready Stock
>
> [Klik Link Pembelian]

---

## ⚠️ Disclaimer

Project ini dibuat hanya untuk tujuan **Edukasi**.
Pengembang tidak bertanggung jawab atas penyalahgunaan bot ini atau pemblokiran IP yang mungkin terjadi akibat request yang berlebihan ke website target. Gunakan interval waktu yang wajar.

---

Made with ❤️ by [Ilham Fahmi](https://github.com/Ilhamfhmi)
