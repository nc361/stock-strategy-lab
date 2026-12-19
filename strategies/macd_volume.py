import pandas as pd
from .base import Strategy

class MACDVolumeStrategy(Strategy):
    name = "MACD + Volume Confirm"

    def __init__(self, fast: int = 12, slow: int = 26, signal: int = 9, vol_window: int = 20):
        self.fast = fast
        self.slow = slow
        self.signal = signal
        self.vol_window = vol_window

    def run(self, candles: list[dict]) -> dict:
        if len(candles) <= self.slow + self.signal:
            return {"overlays": [], "markers": [], "subchart": None, "metrics": {"total_trades": 0, "win_rate": 0.0, "net_pnl_pct": 0.0}}

        df = pd.DataFrame(candles)
        ema_fast = df["close"].ewm(span=self.fast, adjust=False).mean()
        ema_slow = df["close"].ewm(span=self.slow, adjust=False).mean()
        df["macd"] = ema_fast - ema_slow
        df["signal"] = df["macd"].ewm(span=self.signal, adjust=False).mean()
        df["avg_vol"] = df["volume"].rolling(window=self.vol_window).mean()

        macd_data, signal_data, markers = [], [], []
        position = None
        entry_price = 0.0
        trades = []

        for i in range(len(df)):
            row = df.iloc[i]
            t = int(row["time"])
            if i >= self.slow:
                macd_data.append({"time": t, "value": round(float(row["macd"]), 4)})
                signal_data.append({"time": t, "value": round(float(row["signal"]), 4)})

            if i <= self.slow or pd.isna(row["avg_vol"]):
                continue

            prev = df.iloc[i - 1]
            vol_confirmed = float(row["volume"]) > float(row["avg_vol"])

            # Bullish MACD crossover + Volume > 20-period average -> BUY
            if prev["macd"] <= prev["signal"] and row["macd"] > row["signal"] and vol_confirmed and position is None:
                position = "LONG"
                entry_price = float(row["close"])
                markers.append({
                    "time": t, "position": "belowBar", "color": "#26a69a",
                    "shape": "arrowUp", "text": f"MACD BUY @ {entry_price:.2f}"
                })
            # Bearish MACD crossover -> SELL
            elif prev["macd"] >= prev["signal"] and row["macd"] < row["signal"] and position == "LONG":
                exit_price = float(row["close"])
                pnl_pct = ((exit_price - entry_price) / entry_price) * 100
                trades.append(pnl_pct)
                position = None
                markers.append({
                    "time": t, "position": "aboveBar", "color": "#ef5350",
                    "shape": "arrowDown", "text": f"SELL ({pnl_pct:+.2f}%)"
                })

        wins = sum(1 for p in trades if p > 0)
        win_rate = round((wins / len(trades)) * 100, 1) if trades else 0.0
        net_pnl_pct = round(sum(trades), 2)

        return {
            "overlays": [],
            "markers": markers,
            "subchart": {
                "title": f"MACD ({self.fast},{self.slow},{self.signal})",
                "color": "#2962ff",
                "data": macd_data,
                "signal_data": signal_data,
                "levels": [0]
            },
            "metrics": {
                "total_trades": len(trades),
                "win_rate": win_rate,
                "net_pnl_pct": net_pnl_pct
            }
        }
