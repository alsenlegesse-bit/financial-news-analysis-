import yfinance as yf
data = yf.download("AAPL", period="1mo", progress=False)
print(f"Downloaded {len(data)} days of data")
print(data.tail())
