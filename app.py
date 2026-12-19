from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from data_providers.yahoo import YahooDataProvider

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
provider = YahooDataProvider()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/api/candles")
async def get_candles(ticker: str = "AAPL", interval: str = "5m", period: str = "1d"):
    candles = provider.get_candles(ticker=ticker.upper(), interval=interval, period=period)
    return {"ticker": ticker.upper(), "candles": candles}
