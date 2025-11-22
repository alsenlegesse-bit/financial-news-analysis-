import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

print("=== FINANCIAL TECHNICAL ANALYSIS ===")
print("Using realistic simulated stock data")
print("=" * 50)

# Create realistic stock data
dates = pd.date_range(start="2024-06-01", periods=100, freq="D")
np.random.seed(42)

# Generate realistic price movement
price = 150
prices = []
for i in range(100):
    change = np.random.normal(0, 1.5)
    price = max(price + change, 1)  # Prevent negative prices
    prices.append(price)

df = pd.DataFrame({
    "Date": dates,
    "Open": [p * 0.998 for p in prices],
    "High": [p * 1.015 for p in prices],
    "Low": [p * 0.985 for p in prices],
    "Close": prices,
    "Volume": np.random.randint(1000000, 5000000, 100)
})

# Set Date as index
df.set_index("Date", inplace=True)

# Calculate technical indicators
df["SMA_20"] = df["Close"].rolling(window=20).mean()
df["SMA_50"] = df["Close"].rolling(window=50).mean()

# RSI calculation
delta = df["Close"].diff()
gain = delta.where(delta > 0, 0)
loss = -delta.where(delta < 0, 0)
avg_gain = gain.rolling(window=14).mean()
avg_loss = loss.rolling(window=14).mean()
rs = avg_gain / avg_loss
df["RSI"] = 100 - (100 / (1 + rs))

print("ANALYSIS RESULTS:")
print("=" * 30)
latest = df.iloc[-1]
print(f"Latest Close: ${latest['Close']:.2f}")
print(f"20-day SMA: ${latest['SMA_20']:.2f}") 
print(f"50-day SMA: ${latest['SMA_50']:.2f}")
print(f"RSI: {latest['RSI']:.1f}")

# Create visualization
plt.figure(figsize=(12, 10))

# Price chart
plt.subplot(3, 1, 1)
plt.plot(df.index, df["Close"], label="Close Price", linewidth=2)
plt.plot(df.index, df["SMA_20"], label="20-day SMA", alpha=0.7)
plt.plot(df.index, df["SMA_50"], label="50-day SMA", alpha=0.7)
plt.title("Stock Price and Moving Averages")
plt.legend()
plt.grid(True)

# RSI
plt.subplot(3, 1, 2)
plt.plot(df.index, df["RSI"], label="RSI", color="orange", linewidth=2)
plt.axhline(70, linestyle="--", color="red", label="Overbought")
plt.axhline(30, linestyle="--", color="green", label="Oversold")
plt.title("Relative Strength Index (RSI)")
plt.legend()
plt.grid(True)

# Volume
plt.subplot(3, 1, 3)
plt.bar(df.index, df["Volume"], alpha=0.3, color="gray")
plt.title("Trading Volume")
plt.grid(True)

plt.tight_layout()
plt.savefig("data/processed/technical_analysis_complete.png")
plt.show()

print("ANALYSIS COMPLETE!")
print("Chart saved: data/processed/technical_analysis_complete.png")
