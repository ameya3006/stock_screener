import yfinance as yf
import pandas as pd 
from ta.momentum import RSIIndicator
from tabulate import tabulate

stocks = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ITC.NS"]

results = []

for stock in stocks:
    data = yf.download(stock, period="3mo", interval="1d")

    if data.empty:
        continue

    data.columns = data.columns.get_level_values(0)

    if 'Close' not in data or 'Volume' not in data:
        continue

    rsi = RSIIndicator(close=data['Close']).rsi().dropna()
    if rsi.empty:
        continue

    latest_rsi = rsi.iloc[-1]
    latest_price = data['Close'].iloc[-1]
    latest_volume = data['Volume'].iloc[-1]

    if latest_rsi < 40 and latest_volume > 1000000:
        results.append([stock, round(latest_price, 2), round(latest_rsi, 2), latest_volume])

if results:
    print(tabulate(results, headers=["Stock", "Price", "RSI", "Volume"]))
else:
    print("No stocks matched the criteria.")
    
    



