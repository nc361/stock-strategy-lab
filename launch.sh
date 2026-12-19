#!/usr/bin/env bash
cd "$(dirname "$0")"

# Start uvicorn in the background if port 8000 isn't already active
if ! curl -s http://127.0.0.1:8000 > /dev/null; then
    source venv/bin/activate
    nohup uvicorn app:app --host 127.0.0.1 --port 8000 > /tmp/stock_strategy_lab.log 2>&1 &
    sleep 1.5
fi

xdg-open http://127.0.0.1:8000
