#!/bin/bash

# Fragrance API Backend Runner

cd "$(dirname "$0")"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "Failed to create venv. Trying with --without-pip..."
        python3 -m venv venv --without-pip
        source venv/bin/activate
        curl -sS https://bootstrap.pypa.io/get-pip.py | python3
    fi
fi

# Activate virtual environment
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
else
    echo "Error: Virtual environment not found. Please create it manually:"
    echo "  python3 -m venv venv"
    exit 1
fi

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Run the server
echo ""
echo "Starting Fragrance API..."
echo "API docs: http://localhost:8000/docs"
echo ""
uvicorn main:app --reload --host 0.0.0.0 --port 8000
