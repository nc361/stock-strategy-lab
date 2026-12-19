import yfinance as yf
from .base import DataProvider

class YahooDataProvider(DataProvider):
    def get_candles(self, ticker: str, interval: str = "5m", period: str = "1d") -> list[dict]:
        df = yf.download(tickers=ticker, interval=interval, period=period, progress=False)
        if df.empty:
            return []

        # Flatten MultiIndex columns if yfinance returns them
        if hasattr(df.columns, "levels"):
            df.columns = df.columns.get_level_values(0)

        candles = []
        for timestamp, row in df.iterrows():
            candles.append({
                "time": int(timestamp.timestamp()),
                "open": round(float(row["Open"]), 2),
                "high": round(float(row["High"]), 2),
                "low": round(float(row["Low"]), 2),
                "close": round(float(row["Close"]), 2),
                "volume": int(row["Volume"])
            })
        return candles
