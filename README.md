# Stock Strategy Lab

An interactive, local-first stock trading strategy simulator and paper-trading desk built with **FastAPI**, **Pandas**, **yfinance**, and **TradingView Lightweight Charts**.

## Key Features
- **Modular Data Provider Layer (`data_providers/`):** Abstract `DataProvider` interface with `YahooDataProvider` (`yfinance`).
- **5 Built-In Trading Strategies (`strategies/`):** SMA Crossover (9/21), Intraday VWAP Bounce, RSI Reversion (14) with sub-pane oscillator, 15m Opening Range Breakout (ORB), and MACD + Volume Confirmation.
- **Side-by-Side Comparison:** Toggleable **2nd Sim** pane to compare two strategies simultaneously.
- **Bar-by-Bar Replay Mode:** Step forward candle-by-candle (`+1 Bar` or auto-`Play`) to practice entries without seeing future bars.
- **Mock Trade Desk ($10k Paper Account):** Long & Short execution, live P&L tracking, on-chart markers, automated **Stop-Loss** & **Take-Profit** triggers, and **Flatten All**.

## Quick Start
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```
Open `http://127.0.0.1:8000` in your browser (or run `./launch.sh` on Linux).
