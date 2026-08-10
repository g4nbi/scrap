import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

print("Menyiapkan browser headless...")
chrome_options = Options()
chrome_options.add_argument('--headless')
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--disable-dev-shm-usage')

driver = webdriver.Chrome(options=chrome_options)

print("Mengunjungi situs Akunmu.id...")
driver.get("https://akunmu.id/")
time.sleep(8) # Tunggu 8 detik biar webnya loading full

produk_list = []
# Cari elemen produk (menggunakan kata kunci umum di class)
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
    # Simpan ke CSV
    df.to_csv("hasil_scraping.csv", index=False)
    print(f"Sukses! Menemukan {len(df)} data. Tersimpan di hasil_scraping.csv")
else:
    # Bikin file CSV kosong biar GitHub nggak error kalau gagal nemu elemen
    pd.DataFrame([{"Detail Layanan": "Gagal mengambil data hari ini"}]).to_csv("hasil_scraping.csv", index=False)
    print("Gagal menemukan struktur produk, layout web mungkin berubah.")

driver.quit()
