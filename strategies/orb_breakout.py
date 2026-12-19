import pandas as pd
from datetime import time
from .base import Strategy

class ORBBreakoutStrategy(Strategy):
    name = "Opening Range Breakout (15m)"

    def __init__(self, range_minutes: int = 15):
        self.range_minutes = range_minutes

    def run(self, candles: list[dict]) -> dict:
        if len(candles) < 5:
            return {"overlays": [], "markers": [], "subchart": None, "metrics": {"total_trades": 0, "win_rate": 0.0, "net_pnl_pct": 0.0}}

        df = pd.DataFrame(candles)
        df["dt"] = pd.to_datetime(df["time"], unit="s", utc=True).dt.tz_convert("America/New_York")
        df["date"] = df["dt"].dt.date
        df["tod"] = df["dt"].dt.time

        market_open = time(9, 30)
        range_end = time(9, 30 + self.range_minutes) if self.range_minutes < 30 else time(10, 0)

        orh_overlay, orl_overlay, markers = [], [], []
        trades = []

        for date_val, day_df in df.groupby("date"):
            range_candles = day_df[(day_df["tod"] >= market_open) & (day_df["tod"] < range_end)]
            if range_candles.empty:
                continue

            orb_high = round(float(range_candles["high"].max()), 2)
            orb_low = round(float(range_candles["low"].min()), 2)

            position = None
            entry_price = 0.0
            traded_today = False

            for idx, row in day_df.iterrows():
                t = int(row["time"])
                if row["tod"] >= market_open:
                    orh_overlay.append({"time": t, "value": orb_high})
                    orl_overlay.append({"time": t, "value": orb_low})

                if row["tod"] < range_end:
                    continue

                close_p = float(row["close"])
                # Breakout above Opening Range High -> BUY (once per day)
                if close_p > orb_high and position is None and not traded_today:
                    position = "LONG"
                    traded_today = True
                    entry_price = close_p
                    markers.append({
                        "time": t, "position": "belowBar", "color": "#26a69a",
                        "shape": "arrowUp", "text": f"ORB BUY @ {entry_price:.2f}"
                    })
                # Breakdown below Opening Range Low -> STOP SELL
                elif close_p < orb_low and position == "LONG":
                    exit_price = close_p
                    pnl_pct = ((exit_price - entry_price) / entry_price) * 100
                    trades.append(pnl_pct)
                    position = None
                    markers.append({
                        "time": t, "position": "aboveBar", "color": "#ef5350",
                        "shape": "arrowDown", "text": f"STOP ({pnl_pct:+.2f}%)"
                    })

            # Close any open intraday ORB trade on the final candle of the day
            if position == "LONG":
                last_row = day_df.iloc[-1]
                exit_price = float(last_row["close"])
                pnl_pct = ((exit_price - entry_price) / entry_price) * 100
                trades.append(pnl_pct)
                markers.append({
                    "time": int(last_row["time"]), "position": "aboveBar", "color": "#ff9800",
                    "shape": "arrowDown", "text": f"EOD ({pnl_pct:+.2f}%)"
                })

        wins = sum(1 for p in trades if p > 0)
        win_rate = round((wins / len(trades)) * 100, 1) if trades else 0.0
        net_pnl_pct = round(sum(trades), 2)

        return {
            "overlays": [
                {"name": "ORB High", "color": "#26a69a", "data": orh_overlay},
                {"name": "ORB Low", "color": "#ef5350", "data": orl_overlay}
            ],
            "markers": markers,
            "subchart": None,
            "metrics": {
                "total_trades": len(trades),
                "win_rate": win_rate,
                "net_pnl_pct": net_pnl_pct
            }
        }
