@echo off
echo ========================================
echo    AVVIO HAZARD NUKER (Standalone)
echo ========================================
echo.

cd /d "%~dp0discord_bot"

echo Installazione dipendenze...
pip install -r requirements.txt
echo.

echo Avvio Hazard.py...
echo.
python Hazard.py

pause
