import os
import random
import time
import requests

# ================= KONFIGURASI PENGGUNA =================
AUTH_TOKEN = os.getenv("LOQUA_AUTH_TOKEN", "Bearer MASUKKAN_TOKEN_BEARER_ANDA_DI_SINI")
WALLET_ADDRESS = "0xMASUKKAN_ALAMAT_SUI_ANDA"

# Target jumlah pengiriman pesan harian (minimal 50)
TARGET_CHAT_COUNT = 50 

# Jeda acak antar-pesan dalam detik (misal: 6 sampai 15 detik agar aman)
MIN_DELAY_SECONDS = 6
MAX_DELAY_SECONDS = 15

# ================= ENDPOINT API =================
BASE_URL = "https://api.loqua.net/api/v1"
CHECKIN_URL = f"{BASE_URL}/checkin"
CHAT_URL = f"{BASE_URL}/chat/messages"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Authorization": AUTH_TOKEN,
    "Content-Type": "application/json",
    "Origin": "https://loqua.net",
    "Referer": "https://loqua.net/#web-messages",
}

# Kumpulan variasi pesan organik
ORGANIC_MESSAGES = [
    "Sui network latency feels very consistent today.",
    "Checking in for daily activity. Keep building!",
    "The zkLogin interface is smooth, really liking the UX.",
    "Looking forward to the agent runtime expansion.",
    "Fast settlement on Sui testnet as usual.",
    "GM all, staying active on the agentic network!",
    "Transactions are clearing smoothly right now.",
    "Exploring the latest updates on the roadmap.",
    "Great community engagement in this chat.",
    "Loving the privacy features integrated here.",
    "Decentralized storage layer integration will be huge.",
    "Another productive day testing the ecosystem.",
    "zk-proof generation speed is impressively fast.",
    "Good day everyone, how is your testnet experience?",
    "Agent-to-agent communication looks promising."
]

def execute_daily_checkin():
    print("\n[+] Menjalankan Daily Check-in...")
    payload = {"address": WALLET_ADDRESS}
    try:
        response = requests.post(CHECKIN_URL, json=payload, headers=HEADERS, timeout=20)
        if response.status_code in [200, 201]:
            print(f"[✓] Check-in berhasil! Respons server: {response.text}")
        else:
            print(f"[!] Check-in gagal (Kode HTTP {response.status_code}): {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"[X] Gagal terhubung ke server saat check-in: {e}")

def send_single_chat(index, total):
    selected_message = random.choice(ORGANIC_MESSAGES)
    payload = {
        "address": WALLET_ADDRESS,
        "message": selected_message
    }
    
    try:
        response = requests.post(CHAT_URL, json=payload, headers=HEADERS, timeout=20)
        if response.status_code in [200, 201]:
            print(f"[{index}/{total}] [✓] Pesan terkirim: \"{selected_message}\"")
            return True
        elif response.status_code == 429:
            print(f"[{index}/{total}] [!] Terkena Rate Limit (429). Menunggu jeda darurat 30 detik...")
            time.sleep(30)
            return False
        else:
            print(f"[{index}/{total}] [!] Gagal kirim (Kode HTTP {response.status_code}): {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"[{index}/{total}] [X] Error koneksi: {e}")
        return False

def run_chat_routine(target_count):
    print(f"\n[+] Memulai rutinitas Global Chat ({target_count} pesan)...")
    successful_chats = 0
    attempt = 1

    while successful_chats < target_count:
        success = send_single_chat(successful_chats + 1, target_count)
        if success:
            successful_chats += 1
            
            # Berikan jeda acak hanya jika belum mencapai target akhir
            if successful_chats < target_count:
                delay = random.randint(MIN_DELAY_SECONDS, MAX_DELAY_SECONDS)
                time.sleep(delay)
        else:
            # Jeda singkat jika ada kegagalan sebelum mencoba ulang
            time.sleep(5)
            
        attempt += 1
        if attempt > target_count * 2:
            print("[X] Terlalu banyak kegagalan, menghentikan loop chat.")
            break

    print(f"\n[✓] Selesai: {successful_chats}/{target_count} pesan berhasil dikirim.")

if __name__ == "__main__":
    print(f"=== Memulai Task Loqua [{time.strftime('%Y-%m-%d %H:%M:%S')}] ===")
    
    # 1. Eksekusi Check-in Harian
    execute_daily_checkin()
    
    # Beri jeda 5 detik sebelum mulai chat
    time.sleep(5)
    
    # 2. Eksekusi Perulangan Chat Minimal 50 Kali
    run_chat_routine(TARGET_CHAT_COUNT)
    
    print(f"=== Semua Task Selesai [{time.strftime('%Y-%m-%d %H:%M:%S')}] ===")