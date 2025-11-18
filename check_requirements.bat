@echo off
color 0A
title Verifica Requisiti - Discord Bot Dashboard

echo ========================================
echo    VERIFICA REQUISITI SISTEMA
echo ========================================
echo.

echo Controllo Python...
python --version 2>nul
if %errorlevel% neq 0 (
    echo [X] Python NON installato!
    echo     Scarica da: https://www.python.org/downloads/
    set PYTHON_OK=0
) else (
    echo [✓] Python installato
    set PYTHON_OK=1
)
echo.

echo Controllo Node.js...
node --version 2>nul
if %errorlevel% neq 0 (
    echo [X] Node.js NON installato!
    echo     Scarica da: https://nodejs.org/
    set NODE_OK=0
) else (
    echo [✓] Node.js installato
    set NODE_OK=1
)
echo.

echo Controllo Yarn...
yarn --version 2>nul
if %errorlevel% neq 0 (
    echo [X] Yarn NON installato!
    echo     Installa con: npm install -g yarn
    set YARN_OK=0
) else (
    echo [✓] Yarn installato
    set YARN_OK=1
)
echo.

echo Controllo pip...
pip --version 2>nul
if %errorlevel% neq 0 (
    echo [X] pip NON installato!
    set PIP_OK=0
) else (
    echo [✓] pip installato
    set PIP_OK=1
)
echo.

echo ========================================
echo           RIEPILOGO
echo ========================================
echo.

if %PYTHON_OK%==1 if %NODE_OK%==1 if %YARN_OK%==1 if %PIP_OK%==1 (
    echo [✓] TUTTI I REQUISITI SODDISFATTI!
    echo.
    echo Puoi procedere con l'avvio usando:
    echo     start_all.bat
    echo.
) else (
    echo [!] ALCUNI REQUISITI MANCANO
    echo.
    echo Installa i componenti mancanti prima di procedere.
    echo.
)

echo ========================================
echo.
pause
