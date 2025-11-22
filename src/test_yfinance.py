import yfinance as yf
import pandas as pd

print("Testing basic stock data download...")

# Try downloading a small amount of data
try:
    data = yf.download("AAPL", period="5d")
    print("SUCCESS! Downloaded Apple stock data")
    print(f"Data shape: {data.shape}")
    print(data.head())
except Exception as e:
    print(f"ERROR: {e}")
