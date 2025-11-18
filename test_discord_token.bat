@echo off
title Discord Token Validator
color 0B

echo ========================================
echo    DISCORD TOKEN VALIDATOR
echo ========================================
echo.

REM Verifica che Python sia installato
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRORE] Python non trovato!
    echo Installa Python 3.8+ da python.org
    echo.
    pause
    exit /b 1
)

REM Verifica dipendenze Python
pip show requests >nul 2>&1
if errorlevel 1 (
    echo Installazione dipendenze mancanti...
    pip install requests colorama
)

echo.
python test_discord_token.py

echo.
pause
