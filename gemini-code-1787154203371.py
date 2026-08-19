import random
import time
from playwright.sync_api import sync_playwright

# ================= KONFIGURASI =================
TARGET_CHAT_COUNT = 50        # Jumlah pesan harian yang ingin dikirim
MIN_DELAY = 6                 # Jeda minimal antar-pesan (detik)
MAX_DELAY = 12                # Jeda maksimal antar-pesan (detik)

# Direktori penyimpanan cache sesi login akun
USER_DATA_DIR = "./loqua_user_profile"

# Bank pesan organik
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

def run_loqua_bot():
    with sync_playwright() as p:
        # Set headless=True jika ingin berjalan tanpa antarmuka GUI di server VPS
        browser = p.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=False,
            args=["--no-sandbox", "--disable-dev-shm-usage"]
        )
        
        page = browser.new_page()
        print("[+] Membuka halaman Loqua...")
        
        page.goto("https://loqua.net/#web-messages", wait_until="domcontentloaded", timeout=60000)
        
        print("[*] Menunggu antarmuka termuat...")
        page.wait_for_timeout(7000)

        # 1. Eksekusi Check-in Harian
        print("[+] Memeriksa tombol Daily Check-in...")
        try:
            checkin_btn = page.locator("button:has-text('Check In'), button:has-text('Daily Check-in')").first
            if checkin_btn.is_visible():
                checkin_btn.click()
                print("[✓] Tombol Check-in berhasil diklik.")
                page.wait_for_timeout(3000)
            else:
                print("[-] Tombol check-in tidak terlihat atau sudah selesai hari ini.")
        except Exception as e:
            print(f"[!] Info Check-in: {e}")

        # 2. Eksekusi Kirim Chat Organik
        print(f"\n[+] Memulai pengiriman {TARGET_CHAT_COUNT} pesan chat...")
        chat_input = page.locator("textarea, input[placeholder*='message'], input[placeholder*='Chat'], input[type='text']").last

        for i in range(1, TARGET_CHAT_COUNT + 1):
            msg = random.choice(ORGANIC_MESSAGES)
            try:
                chat_input.click()
                chat_input.fill(msg)
                page.keyboard.press("Enter")
                print(f"[{i}/{TARGET_CHAT_COUNT}] [✓] Terkirim: \"{msg}\"")
            except Exception as err:
                print(f"[{i}/{TARGET_CHAT_COUNT}] [!] Gagal kirim: {err}")
            
            # Jeda acak antar-pesan
            if i < TARGET_CHAT_COUNT:
                delay = random.randint(MIN_DELAY, MAX_DELAY)
                time.sleep(delay)

        print("\n=== Seluruh task harian berhasil diselesaikan! ===")
        browser.close()

if __name__ == "__main__":
    run_loqua_bot()