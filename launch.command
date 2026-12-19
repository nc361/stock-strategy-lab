#!/usr/bin/env bash
cd "$(dirname "$0")"

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Installing dependencies..."
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

# Open browser after a short delay while server starts
(sleep 1.5 && open http://127.0.0.1:8000) &
uvicorn app:app --host 127.0.0.1 --port 8000
