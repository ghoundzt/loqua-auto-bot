# Loqua Network Auto Check-In & Global Chat Bot

Bot otomasi berbasis Python dan Playwright untuk menyelesaikan tugas harian Daily Check-in dan berinteraksi di Global Chat (50+ pesan organik) pada platform Loqua Network (loqua.net). Menggunakan browser Chromium otomatis dengan sesi tersimpan (persistent session) sehingga tidak memerlukan login ulang atau penanganan enkripsi manual.
---
## Fitur Utama
Otomatisasi Check-In Harian: Mendeteksi dan menekan tombol Daily Check-in untuk klaim +300 poin.

Target Chat Harian Organik: Mengirim pesan acak bervariasi dengan target yang dapat disesuaikan (default: 50 pesan).

Anti-Spam & Human-like Delay: Jeda waktu acak (random delay) antar-pengiriman pesan untuk mencegah rate limit (HTTP 429).

Persistensi Sesi: Menyimpan data browser/dompet di direktori lokal (./loqua_user_profile), cukup login/hubungkan dompet satu kali di awal.

E2EE Native Bypass: Memanfaatkan peramban langsung agar enkripsi client-side (ciphertext, nonce, dan signature) diproses otomatis oleh Web Loqua.

---

### Prasyarat Sistem
Linux (Ubuntu 20.04/22.04/24.04 atau Debian-based)

Python 3.10+

Akses Internet dan Hak Akses sudo

### Panduan Instalasi Langkah-demi-Langkah
1. Persiapan Folder Proyek
Buka terminal dan buat folder kerja baru:

```Bash
mkdir -p ~/loqua-bot
cd ~/loqua-bot
```

### 2. Konfigurasi Virtual Environment (venv)

2. Gunakan virtual environment untuk mencegah error externally-managed-environment (PEP 668):

```Bash
# Instal paket python-venv sistem
sudo apt update && sudo apt install -y python3-venv
```

#### Buat lingkungan virtual bernama 'venv'
```
python3 -m venv venv
```

## Aktifkan virtual environment
```
source venv/bin/activate
```
(Prompt terminal akan memiliki awalan (venv) saat aktif).

3. Instalasi Playwright & Chromium Headless
Pasang pustaka Playwright dan dependensi browser Chromium:

```Bash
# Instal modul python
pip install playwright

# Unduh binary browser Chromium
playwright install chromium

# Instal dependensi sistem operasi Linux untuk Chromium
playwright install-deps chromium
```

Pembuatan Script Bot
Buat file baru bernama loqua_browser_bot.py:

```Bash
nano loqua_browser_bot.py
```

copy paste code .py

Simpan file dengan shortcut:

Tekan Ctrl + O lalu tekan Enter.

Tekan Ctrl + X untuk keluar dari nano.

###Cara Menjalankan Bot
1. Inisialisasi Pertama (Login Akun)
Jalankan bot dengan mode GUI (headless=False):

```Bash
python loqua_browser_bot.py`
```
Jendela browser Chromium akan terbuka.

---

Hubungkan wallet Sui / zkLogin Anda ke web Loqua secara manual.

Setelah terhubung, biarkan bot menyelesaikan tugasnya. Sesi login akan tersimpan otomatis ke folder loqua_user_profile.

### 2. Eksekusi Harian Berikutnya
Untuk eksekusi harian berikutnya, cukup jalankan:

```Bash
cd ~/loqua-bot
source venv/bin/activate
python loqua_browser_bot.py
```

Pengaturan Lanjutan (Opsional)
Mode Background / VPS (Tanpa Jendela):
Edit file loqua_browser_bot.py dan ubah parameter browser:

Python
headless=True
Mengubah Jumlah Chat atau Jeda Waktu:
Sesuaikan variabel berikut di bagian atas script:

Python
TARGET_CHAT_COUNT = 50   # Target total chat
MIN_DELAY = 10           # Detik minimal
MAX_DELAY = 20           # Detik maksimal
Otomasi Terjadwal (Crontab):
Buka crontab:

```Bash
crontab -e
```
Jadwalkan eksekusi otomatis setiap hari pukul 08.00 pagi:

Bash
0 8 * * * /home/username/loqua-bot/venv/bin/python /home/username/loqua-bot/loqua_browser_bot.py >> /home/username/loqua-bot/bot.log 2>&1
(Ganti /home/username/ sesuai dengan nama user direktori Linux Anda).


