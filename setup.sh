#!/bin/bash

echo "========================================"
echo " Browser Operator Setup (Linux/Mac)"
echo "========================================"
echo

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 is not installed. Please install Python 3.9+"
    exit 1
fi

echo "[1/3] Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo "[2/3] Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo "[3/3] Installing Playwright browsers..."
playwright install chromium

echo
echo "========================================"
echo " Setup Complete!"
echo "========================================"
echo
echo "Next steps:"
echo "  1. Set your API key:"
echo "     export GOOGLE_API_KEY=your-api-key"
echo
echo "  2. Activate virtual environment:"
echo "     source venv/bin/activate"
echo
echo "  3. Run the tool:"
echo "     python main.py \"your task\""
echo
