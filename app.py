from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from data_providers.yahoo import YahooDataProvider
from strategies.sma_crossover import SMACrossoverStrategy
from strategies.vwap_bounce import VWAPBounceStrategy
from strategies.rsi_reversion import RSIReversionStrategy
from strategies.orb_breakout import ORBBreakoutStrategy
from strategies.macd_volume import MACDVolumeStrategy

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
provider = YahooDataProvider()

STRATEGIES = {
    "sma_crossover": SMACrossoverStrategy(fast_period=9, slow_period=21),
    "vwap_bounce": VWAPBounceStrategy(),
    "rsi_reversion": RSIReversionStrategy(period=14, oversold=30.0, overbought=70.0),
    "orb_breakout": ORBBreakoutStrategy(range_minutes=15),
    "macd_volume": MACDVolumeStrategy()
}

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/api/candles")
async def get_candles(ticker: str = "AAPL", interval: str = "5m", period: str = "5d", strategy: str = "sma_crossover"):
    candles = provider.get_candles(ticker=ticker.upper(), interval=interval, period=period)
    strat_result = {"overlays": [], "markers": [], "subchart": None, "metrics": None}
    if strategy in STRATEGIES and candles:
        strat_result = STRATEGIES[strategy].run(candles)
    return {"ticker": ticker.upper(), "candles": candles, "strategy": strat_result}
