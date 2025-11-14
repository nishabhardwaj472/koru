#!/bin/bash

echo "🏥 Starting KURO Production App..."
echo ""
echo "Installing dependencies..."
pip3 install fastapi uvicorn python-multipart

echo ""
echo "🚀 Launching KURO..."
python3 kuro_production_app.py
