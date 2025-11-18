#!/bin/bash

echo "========================================"
echo "   VENUXX DISCORD BOT DASHBOARD"
echo "========================================"
echo ""
echo "Avvio di tutti i servizi..."
echo ""

# Colori
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

cd "$(dirname "$0")"

echo "${YELLOW}[1/3] Installazione dipendenze backend...${NC}"
cd backend
pip install -r requirements.txt > /dev/null 2>&1
echo "${GREEN}✓ Backend dependencies installed${NC}"

cd ..

echo "${YELLOW}[2/3] Installazione dipendenze frontend...${NC}"
cd frontend
yarn install > /dev/null 2>&1
echo "${GREEN}✓ Frontend dependencies installed${NC}"

cd ..

echo "${YELLOW}[3/3] Avvio servizi...${NC}"
echo ""

# Avvio backend in background
echo "Avvio Backend API (porta 8001)..."
cd backend
uvicorn server:app --host 0.0.0.0 --port 8001 --reload > /tmp/backend.log 2>&1 &
BACKEND_PID=$!
echo "Backend PID: $BACKEND_PID"
cd ..

sleep 3

# Avvio frontend in background
echo "Avvio Frontend Dashboard (porta 3000)..."
cd frontend
yarn start > /tmp/frontend.log 2>&1 &
FRONTEND_PID=$!
echo "Frontend PID: $FRONTEND_PID"
cd ..

echo ""
echo "========================================"
echo "   ${GREEN}SERVIZI AVVIATI!${NC}"
echo "========================================"
echo ""
echo "Backend API: http://localhost:8001"
echo "Frontend Dashboard: http://localhost:3000"
echo ""
echo "Backend PID: $BACKEND_PID"
echo "Frontend PID: $FRONTEND_PID"
echo ""
echo "Per fermare i servizi:"
echo "  kill $BACKEND_PID $FRONTEND_PID"
echo ""
echo "Logs:"
echo "  Backend: tail -f /tmp/backend.log"
echo "  Frontend: tail -f /tmp/frontend.log"
echo ""

# Mantieni lo script in esecuzione
echo "Premi CTRL+C per fermare tutti i servizi..."
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT
wait
