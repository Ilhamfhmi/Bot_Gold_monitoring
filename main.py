import os
import time
import requests
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- KONFIGURASI KEAMANAN ---
# Load variabel dari file .env
load_dotenv()

# Ambil data rahasia (Pastikan file .env sudah diisi)
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
URL = os.getenv("TARGET_URL", "https://www.logammulia.com/id/purchase/gold")
INTERVAL = int(os.getenv("CHECK_INTERVAL", 60))

# Cek apakah token sudah ada
if not TELEGRAM_TOKEN or not CHAT_ID:
    print("❌ ERROR: Token Telegram atau Chat ID belum diset di file .env!")
    print("   Silakan buat file .env dan isi konfigurasinya dulu.")
    exit()

def send_telegram_notification(message):
    """Mengirim pesan ke Telegram menggunakan API"""
    send_url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    try:
        response = requests.post(send_url, json=payload)
        if response.status_code == 200:
            print("✅ Notifikasi terkirim ke Telegram!")
        else:
            print(f"⚠️ Gagal kirim notifikasi: {response.text}")
    except Exception as e:
        print(f"⚠️ Error koneksi Telegram: {e}")

def get_driver():
    """Setup Chrome Driver dengan opsi Anti-Bot"""
    chrome_options = Options()
    # chrome_options.add_argument("--headless")  # Hapus komentar ini jika ingin jalan di background (tanpa window)
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    # User Agent penting agar tidak dianggap bot
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.212 Safari/537.36")
    
    driver = webdriver.Chrome(options=chrome_options)
    return driver

def check_stock():
    """Fungsi utama pengecekan stok"""
    driver = get_driver()
    print(f"🕵️  Memulai pemantauan di: {URL}")
    
    try:
        driver.get(URL)
        
        # Tunggu sampai elemen body dimuat (menghindari error belum loading)
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        page_source = driver.page_source
        
        # Kata kunci indikator (sesuaikan dengan website target)
        keyword_ready = "Tambah ke Keranjang" # Contoh jika tombol beli aktif
        
        if keyword_ready in page_source:
            pesan = (
                f"🚨 **STOK DITEMUKAN!** 🚨\n\n"
                f"Segera cek website sekarang!\n"
                f"🔗 [Link Pembelian]({URL})"
            )
            print("🎉 Stok ditemukan! Mengirim notifikasi...")
            send_telegram_notification(pesan)
        else:
            print(f"⏳ ({time.strftime('%H:%M:%S')}) Stok belum tersedia...")
            
    except Exception as e:
        print(f"❌ Terjadi kesalahan saat scraping: {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    print("🤖 Bot Gold Monitoring Berjalan...")
    print("Tekan CTRL+C untuk berhenti.")
    
    while True:
        check_stock()
        time.sleep(INTERVAL)