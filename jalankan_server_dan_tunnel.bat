@echo off
title SMAN 3 Jakarta - Server & Cloudflare Tunnel
color 0b
echo ================================================================
echo    SMAN 3 JAKARTA - CAREER PLANNING & MULTI-ROLE SYSTEM
echo              SERVER & CLOUDFLARE PUBLIC TUNNEL
echo ================================================================
echo.
echo [1/2] Menyalakan Server Django (Lokal)...
start "SMAN 3 Django Server" /min cmd /c "python backend/manage.py runserver 127.0.0.1:8000"
timeout /t 3 /nobreak >nul

echo [2/2] Menghubungkan ke Cloudflare Tunnel Publik...
echo.
echo ================================================================
echo  PETUNJUK PENGGUNAAN:
echo  1. Tunggu beberapa detik sampai Cloudflare menampilkan link:
echo     https://xxxx-xxxx.trycloudflare.com
echo  2. Salin (copy) link tersebut dan kirim ke Tim UI / Analis Anda.
echo  3. JANGAN TUTUP jendela ini selama tim Anda sedang mengakses.
echo  4. Untuk mematikan server, tekan Ctrl+C di jendela ini.
echo ================================================================
echo.
.\cloudflared.exe tunnel --url http://127.0.0.1:8000
