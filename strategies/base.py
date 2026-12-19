from abc import ABC, abstractmethod

class Strategy(ABC):
    name: str = "Base Strategy"

    @abstractmethod
    def run(self, candles: list[dict]) -> dict:
        """
        Return a dict with:
        - overlays: list of {name, color, data: [{time, value}]}
        - markers: list of {time, position, color, shape, text}
        - metrics: {total_trades, win_rate, net_pnl_pct}
        """
        pass
