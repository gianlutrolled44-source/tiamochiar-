#!/bin/bash
# Start Dashboard CLI

cd /app
export BACKEND_URL="http://localhost:8001/api"
python3 dashboard.py
