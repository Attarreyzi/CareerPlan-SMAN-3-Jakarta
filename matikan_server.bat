@echo off
title Matikan Server SMAN 3
color 0c
echo ================================================================
echo    MEMATIKAN SERVER DJANGO DAN CLOUDFLARE TUNNEL
echo ================================================================
echo.
echo Menutup proses cloudflared.exe...
taskkill /F /IM cloudflared.exe >nul 2>&1
echo Menutup proses server di port 8080 dan 8000...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8080') do taskkill /F /PID %%a >nul 2>&1
echo.
echo [BERHASIL] Seluruh proses server dan tunnel telah dimatikan.
echo.
pause

