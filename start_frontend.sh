#!/bin/bash

echo "========================================"
echo "   AVVIO FRONTEND - React Dashboard"
echo "========================================"
echo ""

cd "$(dirname "$0")/frontend"

echo "Installazione dipendenze Node.js..."
yarn install
echo ""

echo "Avvio React sulla porta 3000..."
echo ""
echo "Il browser si aprira automaticamente su http://localhost:3000"
echo ""
yarn start
