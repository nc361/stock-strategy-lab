import pandas as pd
from .base import Strategy

class VWAPBounceStrategy(Strategy):
    name = "VWAP Bounce (Intraday)"

    def run(self, candles: list[dict]) -> dict:
        if len(candles) < 5:
            return {"overlays": [], "markers": [], "metrics": {"total_trades": 0, "win_rate": 0.0, "net_pnl_pct": 0.0}}

        df = pd.DataFrame(candles)
        df["dt"] = pd.to_datetime(df["time"], unit="s", utc=True).dt.tz_convert("America/New_York")
        df["date"] = df["dt"].dt.date
        df["typical_price"] = (df["high"] + df["low"] + df["close"]) / 3.0
        df["tp_vol"] = df["typical_price"] * df["volume"]

        # Reset VWAP calculation at the start of each trading day
        df["cum_tp_vol"] = df.groupby("date")["tp_vol"].cumsum()
        df["cum_vol"] = df.groupby("date")["volume"].cumsum()
        df["vwap"] = df["cum_tp_vol"] / df["cum_vol"].replace(0, float("nan"))

        vwap_overlay, markers = [], []
        position = None
        entry_price = 0.0
        trades = []

        for i in range(len(df)):
            row = df.iloc[i]
            t = int(row["time"])
            if pd.notna(row["vwap"]):
                vwap_overlay.append({"time": t, "value": round(float(row["vwap"]), 2)})

            if i == 0 or pd.isna(row["vwap"]) or pd.isna(df.iloc[i - 1]["vwap"]):
                continue

            prev = df.iloc[i - 1]
            # Price reclaims VWAP from below -> BUY
            if prev["close"] <= prev["vwap"] and row["close"] > row["vwap"] and position is None:
                position = "LONG"
                entry_price = float(row["close"])
                markers.append({
                    "time": t, "position": "belowBar", "color": "#26a69a",
                    "shape": "arrowUp", "text": f"BUY @ {entry_price:.2f}"
                })
            # Price loses VWAP -> SELL
            elif prev["close"] >= prev["vwap"] and row["close"] < row["vwap"] and position == "LONG":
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
                {"name": "VWAP", "color": "#ab47bc", "data": vwap_overlay}
            ],
            "markers": markers,
            "metrics": {
                "total_trades": len(trades),
                "win_rate": win_rate,
                "net_pnl_pct": net_pnl_pct
            }
        }
