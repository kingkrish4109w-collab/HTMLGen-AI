#!/bin/bash
# HTML Quick-Styler Startup Script for Linux/Mac

echo "============================================"
echo "HTML Quick-Styler - AI Web Page Generator"
echo "============================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created."
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install/upgrade dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo ""
    echo "Note: .env file not found. Creating from example..."
    cp .env.example .env
    echo "Please edit .env with your API credentials"
fi

# Launch the application
echo ""
echo "Launching HTML Quick-Styler..."
echo "Open your browser to http://localhost:7860"
echo "Press Ctrl+C to stop the application"
echo ""

python src/app.py
