import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

print("Menyiapkan browser headless dengan penyamaran...")
chrome_options = Options()
chrome_options.add_argument('--headless')
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--disable-dev-shm-usage')
chrome_options.add_argument('--disable-gpu') # Mencegah hang di server
chrome_options.add_argument('--window-size=1920,1080') # Memberi ukuran layar standar
# Menyamar sebagai browser komputer biasa agar tidak diblokir
chrome_options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

driver = webdriver.Chrome(options=chrome_options)
# Paksa berhenti loading jika website nyangkut lebih dari 30 detik
driver.set_page_load_timeout(30) 

print("Mengunjungi situs Akunmu.id...")
try:
    driver.get("https://akunmu.id/")
except Exception as e:
    print(f"Loading kelamaan atau diblokir, coba paksa lanjut... Error: {e}")

time.sleep(8) 

produk_list = []
print("Mencari data produk...")
elemen_produk = driver.find_elements(By.XPATH, "//*[contains(@class, 'product') or contains(@class, 'card') or contains(@class, 'item')]")

for produk in elemen_produk:
    try:
        teks = produk.text.strip()
        if teks != "" and len(teks) > 10 and "\n" in teks:
            produk_list.append({"Detail Layanan": teks})
    except:
        continue

df = pd.DataFrame(produk_list).drop_duplicates()

if not df.empty:
    df.to_csv("hasil_scraping.csv", index=False)
    print(f"Sukses! Menemukan {len(df)} data. Tersimpan di hasil_scraping.csv")
else:
    pd.DataFrame([{"Detail Layanan": "Gagal mengambil data hari ini (mungkin kena blokir Cloudflare)"}]).to_csv("hasil_scraping.csv", index=False)
    print("Gagal menemukan struktur produk, layout web berubah atau IP GitHub diblokir.")

driver.quit()
