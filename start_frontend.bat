@echo off
echo ========================================
echo    AVVIO FRONTEND - React Dashboard
echo ========================================
echo.

cd /d "%~dp0frontend"

echo Installazione dipendenze Node.js...
call yarn install
echo.

echo Avvio React sulla porta 3000...
echo.
echo Il browser si aprira automaticamente su http://localhost:3000
echo.
call yarn start

pause
