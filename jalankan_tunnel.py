# -*- coding: utf-8 -*-
"""
jalankan_tunnel.py
Menjalankan Server Django SMAN 3 dan Cloudflare Tunnel secara otomatis,
mendeteksi link publik, dan langsung membukanya di browser.
"""

import os
import sys
import re
import time
import subprocess
import webbrowser

def main():
    print("=" * 65)
    print("   SMAN 3 JAKARTA - CAREER PLANNING & MULTI-ROLE SYSTEM")
    print("             SERVER & CLOUDFLARE PUBLIC TUNNEL")
    print("=" * 65)

    root_dir = os.path.dirname(os.path.abspath(__file__))
    cloudflared_path = os.path.join(root_dir, "cloudflared.exe")

    if not os.path.exists(cloudflared_path):
        print("❌ Error: cloudflared.exe tidak ditemukan di folder utama.")
        input("Tekan Enter untuk keluar...")
        return

    # Bersihkan cloudflared lama jika ada
    os.system("taskkill /F /IM cloudflared.exe >nul 2>&1")

    PORT = "8080"
    print(f"\n[1/2] Menyalakan Server Django SMAN 3 (Port {PORT})...")
    django_proc = subprocess.Popen(
        [sys.executable, os.path.join(root_dir, "backend", "manage.py"), "runserver", f"127.0.0.1:{PORT}"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        cwd=root_dir
    )

    time.sleep(2)
    print(f"[2/2] Menghubungkan ke Cloudflare Tunnel Publik (Target Port {PORT})...")

    cf_proc = subprocess.Popen(
        [cloudflared_path, "tunnel", "--url", f"http://127.0.0.1:{PORT}"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        cwd=root_dir
    )

    url_found = None
    url_regex = re.compile(r"https://[a-zA-Z0-9-]+\.trycloudflare\.com")

    try:
        for line in cf_proc.stdout:
            match = url_regex.search(line)
            if match and not url_found:
                candidate = match.group(0)
                # Abaikan api.trycloudflare.com karena itu endpoint internal Cloudflare
                if "api.trycloudflare.com" in candidate.lower():
                    continue
                url_found = candidate
                print("\n" + "=" * 65)
                print("🎉 BERHASIL TERHUBUNG KE CLOUDFLARE TUNNEL!")
                print("=" * 65)
                print(f"\n👉 LINK RESMI AKTIF : {url_found}\n")
                print("=" * 65)
                print("✓ Membuka link secara otomatis di browser...")
                print("✓ Salin link di atas dan kirimkan ke Tim UI & Analis Anda!")
                print("✓ JANGAN TUTUP jendela ini selama tim Anda sedang mengakses.")
                print("✓ Tekan Ctrl + C untuk mematikan server.")
                print("=" * 65 + "\n")
                try:
                    webbrowser.open(url_found)
                except Exception:
                    pass
                # Terus kuras buffer stdout agar proses tunnel tidak hang
                for _ in cf_proc.stdout:
                    pass
                break

        # Tetap berjalan di latar belakang
        cf_proc.wait()

    except KeyboardInterrupt:
        print("\n\nMematikan server dan tunnel...")
    finally:
        try:
            cf_proc.terminate()
            cf_proc.kill()
        except Exception:
            pass
        try:
            django_proc.terminate()
            django_proc.kill()
        except Exception:
            pass
        # Bersihkan cloudflared dan proses port 8080 di Windows
        os.system("taskkill /F /IM cloudflared.exe >nul 2>&1")
        print("✓ Server Django SMAN 3 dan Cloudflare Tunnel telah dimatikan secara bersih.")

if __name__ == "__main__":
    main()

