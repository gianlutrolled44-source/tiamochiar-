@echo off
title Discord Bot Dashboard - Launcher
color 0A

echo ========================================
echo    VENUXX DISCORD BOT DASHBOARD
echo ========================================
echo.
echo Avvio di tutti i servizi...
echo.

echo [1/2] Avvio Backend (FastAPI)...
start "Backend API" cmd /k "%~dp0start_backend.bat"

echo Attendo 5 secondi...
timeout /t 5 /nobreak >nul

echo [2/2] Avvio Frontend (React)...
start "Frontend Dashboard" cmd /k "%~dp0start_frontend.bat"

echo.
echo ========================================
echo    SERVIZI AVVIATI!
echo ========================================
echo.
echo Backend API: http://localhost:8001
echo Frontend Dashboard: http://localhost:3000
echo.
echo Premi un tasto per chiudere questo launcher...
echo I servizi continueranno a funzionare nelle altre finestre.
echo.
pause >nul
