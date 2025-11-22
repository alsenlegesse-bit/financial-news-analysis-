import yfinance as yf
print("Testing yfinance...")
data = yf.download("AAPL", period="1mo")
print("Success! Loaded Apple stock data")
