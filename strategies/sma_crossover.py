import pandas as pd
from .base import Strategy

class SMACrossoverStrategy(Strategy):
    name = "SMA Crossover (9 / 21)"

    def __init__(self, fast_period: int = 9, slow_period: int = 21):
        self.fast_period = fast_period
        self.slow_period = slow_period

    def run(self, candles: list[dict]) -> dict:
        if len(candles) < self.slow_period:
            return {"overlays": [], "markers": [], "metrics": {"total_trades": 0, "win_rate": 0.0, "net_pnl_pct": 0.0}}

        df = pd.DataFrame(candles)
        df["fast_sma"] = df["close"].rolling(window=self.fast_period).mean()
        df["slow_sma"] = df["close"].rolling(window=self.slow_period).mean()

        fast_overlay, slow_overlay, markers = [], [], []
        position = None
        entry_price = 0.0
        trades = []

        for i in range(len(df)):
            row = df.iloc[i]
            t = int(row["time"])
            if pd.notna(row["fast_sma"]):
                fast_overlay.append({"time": t, "value": round(float(row["fast_sma"]), 2)})
            if pd.notna(row["slow_sma"]):
                slow_overlay.append({"time": t, "value": round(float(row["slow_sma"]), 2)})

            if i == 0 or pd.isna(row["slow_sma"]) or pd.isna(df.iloc[i - 1]["slow_sma"]):
                continue

            prev = df.iloc[i - 1]
            # Bullish crossover -> BUY
            if prev["fast_sma"] <= prev["slow_sma"] and row["fast_sma"] > row["slow_sma"] and position is None:
                position = "LONG"
                entry_price = float(row["close"])
                markers.append({
                    "time": t, "position": "belowBar", "color": "#26a69a",
                    "shape": "arrowUp", "text": f"BUY @ {entry_price:.2f}"
                })
            # Bearish crossover -> SELL
            elif prev["fast_sma"] >= prev["slow_sma"] and row["fast_sma"] < row["slow_sma"] and position == "LONG":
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
            "overlays": [
                {"name": f"SMA {self.fast_period}", "color": "#2962ff", "data": fast_overlay},
                {"name": f"SMA {self.slow_period}", "color": "#ff9800", "data": slow_overlay}
            ],
            "markers": markers,
            "metrics": {
                "total_trades": len(trades),
                "win_rate": win_rate,
                "net_pnl_pct": net_pnl_pct
            }
        }
