import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

print("Testing yfinance with correct parameters...")

# Use correct parameters for yfinance
try:
    data = yf.download("AAPL", period="3mo", progress=False)
    print(f"✅ SUCCESS! Downloaded {len(data)} days of Apple stock data")
    print(data.head())
    
    # Calculate basic indicators
    data["SMA_20"] = data["Close"].rolling(window=20).mean()
    data["SMA_50"] = data["Close"].rolling(window=50).mean()
    
    print("\\nTechnical Indicators Calculated:")
    print(f"Latest Close: ${data[Close].iloc[-1]:.2f}")
    print(f"20-day SMA: ${data[SMA_20].iloc[-1]:.2f}")
    print(f"50-day SMA: ${data[SMA_50].iloc[-1]:.2f}")
    
except Exception as e:
    print(f"❌ Error: {e}")
