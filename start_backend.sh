#!/bin/bash

echo "========================================"
echo "   AVVIO BACKEND - Discord Bot API"
echo "========================================"
echo ""

cd "$(dirname "$0")/backend"

echo "Installazione dipendenze Python..."
pip install -r requirements.txt
echo ""

echo "Avvio server FastAPI sulla porta 8001..."
echo ""
uvicorn server:app --host 0.0.0.0 --port 8001 --reload
