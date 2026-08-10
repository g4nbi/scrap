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
chrome_options.add_argument('--disable-gpu')
chrome_options.add_argument('--window-size=1920,1080')
chrome_options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

driver = webdriver.Chrome(options=chrome_options)
driver.set_page_load_timeout(30)

print("1. Mengambil daftar link semua produk...")
try:
    driver.get("https://akunmu.id/products/netflix") # Mengakses katalog / halaman produk
except Exception as e:
    print(f"Warning saat loading utama: {e}")

time.sleep(5)

# Cari semua tag <a> yang menuju ke halaman detail produk (/products/...)
product_links = []
links = driver.find_elements(By.TAG_NAME, "a")
for a in links:
    href = a.get_attribute("href")
    if href and "/products/" in href and href not in product_links:
        product_links.append(href)

print(f"Ditemukan {len(product_links)} link halaman produk untuk dibuka.")

hasil_lengkap = []

# 2. Buka setiap link produk satu per satu
for idx, link in enumerate(product_links, 1):
    print(f"[{idx}/{len(product_links)}] Membuka: {link}")
    try:
        driver.get(link)
        time.sleep(4) # Tunggu halaman produk loading
        
        # Ambil Judul Layanan
        try:
            nama_produk = driver.find_element(By.XPATH, "//h1 | //h2").text.strip()
        except:
            nama_produk = link.split("/")[-1].capitalize()

        # Ambil seluruh blok teks informasi & skema harga yang tampil
        try:
            konten_detail = driver.find_element(By.XPATH, "//main | //div[contains(@class, 'content') or contains(@class, 'detail')]").text.strip()
        except:
            konten_detail = driver.find_element(By.TAG_NAME, "body").text.strip()

        hasil_lengkap.append({
            "Nama Produk": nama_produk,
            "URL": link,
            "Detail Teks Lengkap": konten_detail
        })
    except Exception as err:
        print(f"Gagal membuka {link}: {err}")
        continue

driver.quit()

# 3. Simpan Hasil
df = pd.DataFrame(hasil_lengkap)

if not df.empty:
    df.to_csv("hasil_scraping.csv", index=False)
    print(f"\nSelesai! Berhasil mengekstrak {len(df)} halaman detail produk ke 'hasil_scraping.csv'.")
else:
    pd.DataFrame([{"Status": "Gagal mengambil detail produk"}]).to_csv("hasil_scraping.csv", index=False)
    print("\nTidak ada data yang berhasil diambil.")
