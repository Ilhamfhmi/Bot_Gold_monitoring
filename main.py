import time
import requests # Cuma buat kirim Telegram
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# --- KONFIGURASI ---
TOKEN = "8564485123:AAGi_ARGL-AWquNogam5B8HjGVhdyns9g2c"
CHAT_ID = "8278187989"
URL = "https://www.logammulia.com/id/purchase/gold"

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {'chat_id': CHAT_ID, 'text': message}
    try:
        requests.post(url, data=data)
        print("[✓] Notifikasi Telegram terkirim!")
    except Exception as e:
        print(f"[!] Gagal kirim Telegram: {e}")

def get_driver():
    """Setting Browser Chrome agar terlihat seperti manusia asli"""
    chrome_options = Options()
    
    # --- PENTING ---
    # Kalau mau browsernya TIDAK MUNCUL (Ghost Mode), hilangkan tanda pagar di bawah:
    # chrome_options.add_argument("--headless") 
    
    # Anti-Bot Detection
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    # Mencegah error log yang berisik
    chrome_options.add_argument("--log-level=3")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver

def check_stock():
    current_time = time.strftime('%H:%M:%S')
    print(f"[*] [{current_time}] Membuka Browser...", end=" ")
    
    driver = None
    try:
        driver = get_driver()
        driver.get(URL)
        
        # Beri waktu 10 detik agar web loading sempurna
        time.sleep(10)
        
        # Ambil Source Code HTML dari browser
        page_source = driver.page_source.lower()
        
        # --- LOGIKA DETEKSI ---
        # Gunakan 'emas' untuk TEST (Notif pasti bunyi)
        # Gunakan 'tambahkan ke keranjang' untuk MODE ASLI
        
        keyword_ready = "emas" 
        
        if keyword_ready in page_source:
            print("ADA BARANG! [$$$]")
            
            pesan = (
                "🚨 **STATUS: DETECTED!** 🚨\n\n"
                f"Bot berhasil menembus web Antam via Selenium.\n"
                f"Kata kunci '{keyword_ready}' ditemukan.\n\n"
                f"Link: {URL}"
            )
            send_telegram(pesan)
            return True
        else:
            print("Stok Kosong [-]")
            return False

    except Exception as e:
        print(f"\n[!] Error Driver: {e}")
        return False
    finally:
        # Tutup browser setelah selesai cek (biar RAM hemat)
        if driver:
            driver.quit()

# --- UTAMA ---
if __name__ == "__main__":
    print("--- ANTAM BOT (SELENIUM VERSION) ---")
    print("Bot akan membuka browser Chrome sendiri. Jangan kaget.")
    
    while True:
        try:
            found = check_stock()
            
            if found:
                print("\n[INFO] Test Berhasil! Ubah keyword jadi 'tambahkan ke keranjang' untuk lanjut.")
                # Kita break dulu karena ini masih mode test 'emas'
                break 
            else:
                # Jeda 60 detik sebelum buka browser lagi
                print("    -> Menunggu 60 detik...")
                time.sleep(60)
                
        except KeyboardInterrupt:
            print("\nBot dimatikan.")
            break