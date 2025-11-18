@echo off
echo ========================================
echo    AVVIO DISCORD BOT (Standalone)
echo ========================================
echo.

cd /d "%~dp0discord_bot"

echo Installazione dipendenze...
pip install -r requirements.txt
echo.

echo Avvio bot.py...
echo.
python bot.py

pause
