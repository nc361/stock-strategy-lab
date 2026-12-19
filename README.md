# Stock Strategy Lab

[![Download for Windows](https://shields.io)](https://github.com/nc361/stock-strategy-lab/stock-strategy-lab/releases/latest/download/Stock-Strategy-Lab-Windows.exe)
[![Download for macOS](https://shields.io)](https://github.com/nc361/stock-strategy-lab/stock-strategy-lab/releases/latest/download/Stock-Strategy-Lab-macOS)
[![Download for Linux](https://shields.io)](https://github.com/nc361/stock-strategy-lab/stock-strategy-lab/releases/latest/download/Stock-Strategy-Lab-Linux)

> **Non-Technical Quick Launch (No Python Needed):** Click your system button above, then double-click the downloaded file to launch the simulator in your web browser.
> - **Windows:** If SmartScreen appears, click **More info -> Run anyway**.
> - **macOS:** Right-click the downloaded file and select **Open** on first launch.
> - **Linux:** Right-click -> **Properties -> Permissions -> Allow executing file as program**, then double-click.

---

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

### Windows Quick Start
1. Make sure [Python 3](https://python.org) is installed (check **"Add Python to PATH"** during setup).
2. Download or clone this repository and double-click **`launch.bat`** (it automatically creates the virtual environment, installs dependencies on first run, and opens `http://127.0.0.1:8000`).

### macOS Quick Start
1. Make sure Python 3 is installed (`python3 --version` in Terminal).
2. Download or clone this repository and double-click **`launch.command`** (on first run, right-click -> **Open** if macOS prompts for permission; it will automatically set up `venv`, install dependencies, and open `http://127.0.0.1:8000`).

### Optional: Add a Desktop Icon (Windows, macOS, Linux)
Run `python3 create_desktop_icon.py` once inside the project folder to place a clickable **Stock Strategy Lab** shortcut on your Desktop.
