import pandas as pd
import yfinance as yf

tickers = ["^IXIC", "GLD"]


def check_sideways(ticker, period="1d", interval="5m", gap_threshold_pct=0.05):
    df = yf.download(ticker, period=period, interval=interval, progress=False)
    if df.empty:
        return f"{ticker}: no data"

