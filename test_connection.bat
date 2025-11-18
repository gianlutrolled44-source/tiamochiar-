"@echo off
title Test Connessione - Discord Bot Dashboard
color 0B

echo ========================================
echo    TEST CONNESSIONE SISTEMA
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
echo Verifica dipendenze Python...
pip show requests >nul 2>&1
if errorlevel 1 (
    echo Installazione dipendenze mancanti...
    pip install requests colorama
)

echo.
echo Esecuzione test di connessione...
echo.

python test_connection.py

echo.
pause
"