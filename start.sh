#!/bin/bash

echo "[INIT]:  Location Navigator Setup"
echo "======================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[NOT INSTALLED]:  Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "[FOUND]: Python package found: $(python3 --version)"

# Creation of  virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "[SETUP]: Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "[SETUP] : Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "[UPGRADE] : Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "[INSTALLING]:  Installing dependencies..."
pip install -r requirements.txt

# Run the application
echo "[SUCCESS] : Starting Room Navigator..."
python3 main.py
