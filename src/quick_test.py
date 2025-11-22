import yfinance as yf
import pandas as pd

print("Testing different download methods...")

# Method 1: Use start and end dates
try:
    data = yf.download("AAPL", start="2024-01-01", end="2024-11-22")
    print(f"METHOD 1 SUCCESS: {len(data)} days")
except Exception as e:
    print(f"Method 1 failed: {e}")

# Method 2: Use period with days
try:
    data = yf.download("AAPL", period="60d")
    print(f"METHOD 2 SUCCESS: {len(data)} days")
    print(data.head())
except Exception as e:
    print(f"Method 2 failed: {e}")

# Method 3: Try different ticker
try:
    data = yf.download("MSFT", period="1mo")
    print(f"METHOD 3 SUCCESS (MSFT): {len(data)} days")
except Exception as e:
    print(f"Method 3 failed: {e}")
