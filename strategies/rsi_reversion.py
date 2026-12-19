import pandas as pd
from .base import Strategy

class RSIReversionStrategy(Strategy):
    name = "RSI Reversion (14)"

    def __init__(self, period: int = 14, oversold: float = 30.0, overbought: float = 70.0):
        self.period = period
        self.oversold = oversold
        self.overbought = overbought

    def run(self, candles: list[dict]) -> dict:
        if len(candles) <= self.period:
            return {"overlays": [], "markers": [], "subchart": None, "metrics": {"total_trades": 0, "win_rate": 0.0, "net_pnl_pct": 0.0}}

        df = pd.DataFrame(candles)
        delta = df["close"].diff()
        gain = delta.clip(lower=0)
        loss = -delta.clip(upper=0)

        avg_gain = gain.ewm(alpha=1 / self.period, min_periods=self.period, adjust=False).mean()
        avg_loss = loss.ewm(alpha=1 / self.period, min_periods=self.period, adjust=False).mean()
        rs = avg_gain / avg_loss.replace(0, float("nan"))
        df["rsi"] = 100 - (100 / (1 + rs))
        df["rsi"] = df["rsi"].fillna(50.0)

        rsi_data, markers = [], []
        position = None
        entry_price = 0.0
        trades = []

        for i in range(len(df)):
            row = df.iloc[i]
            t = int(row["time"])
            rsi_val = round(float(row["rsi"]), 2)
            if i >= self.period:
                rsi_data.append({"time": t, "value": rsi_val})

            if i <= self.period:
                continue

            prev_rsi = float(df.iloc[i - 1]["rsi"])
            # Crosses back up above Oversold (30) -> BUY
            if prev_rsi < self.oversold and rsi_val >= self.oversold and position is None:
                position = "LONG"
                entry_price = float(row["close"])
                markers.append({
                    "time": t, "position": "belowBar", "color": "#26a69a",
                    "shape": "arrowUp", "text": f"BUY @ {entry_price:.2f}"
                })
            # Reaches or crosses Overbought (70) -> SELL
            elif rsi_val >= self.overbought and position == "LONG":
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
                "title": f"RSI ({self.period})",
                "color": "#26c6da",
                "data": rsi_data,
                "levels": [self.oversold, self.overbought]
            },
            "metrics": {
                "total_trades": len(trades),
                "win_rate": win_rate,
                "net_pnl_pct": net_pnl_pct
            }
        }
