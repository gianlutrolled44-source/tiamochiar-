@echo off
REM Start Dashboard CLI

cd /app
set BACKEND_URL=http://localhost:8001/api
python dashboard.py
pause
