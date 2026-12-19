from abc import ABC, abstractmethod

class DataProvider(ABC):
    @abstractmethod
    def get_candles(self, ticker: str, interval: str = "5m", period: str = "1d") -> list[dict]:
        """Return a list of dicts with keys: time, open, high, low, close, volume"""
        pass
