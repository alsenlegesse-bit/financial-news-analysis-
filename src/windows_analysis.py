import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def download_stock_data(ticker="AAPL", period="6mo"):
    """Download stock data with error handling"""
    try:
        data = yf.download(ticker, period=period, progress=False)
        if data.empty:
            print(f"No data found for {ticker}")
            return None
        print(f"SUCCESS: Downloaded {len(data)} days of {ticker} data")
        return data
    except Exception as e:
        print(f"Error downloading {ticker}: {e}")
        return None

def calculate_indicators(df):
    """Calculate technical indicators"""
    # Moving Averages
    df["SMA_20"] = df["Close"].rolling(window=20).mean()
    df["SMA_50"] = df["Close"].rolling(window=50).mean()
    
    # RSI
    delta = df["Close"].diff()
    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)
    avg_gain = gain.rolling(window=14).mean()
    avg_loss = loss.rolling(window=14).mean()
    rs = avg_gain / avg_loss
    df["RSI"] = 100 - (100 / (1 + rs))
    
    return df

def plot_analysis(df, ticker):
    """Create technical analysis charts"""
    plt.figure(figsize=(12, 10))
    
    # Price and Moving Averages
    plt.subplot(3, 1, 1)
    plt.plot(df.index, df["Close"], label="Close Price", linewidth=2)
    plt.plot(df.index, df["SMA_20"], label="20-day SMA", alpha=0.7)
    plt.plot(df.index, df["SMA_50"], label="50-day SMA", alpha=0.7)
    plt.title(f"{ticker} - Technical Analysis")
    plt.legend()
    plt.grid(True)
    
    # RSI
    plt.subplot(3, 1, 2)
    plt.plot(df.index, df["RSI"], label="RSI", color="orange", linewidth=2)
    plt.axhline(70, linestyle="--", color="red", label="Overbought (70)")
    plt.axhline(30, linestyle="--", color="green", label="Oversold (30)")
    plt.title("Relative Strength Index (RSI)")
    plt.legend()
    plt.grid(True)
    plt.ylim(0, 100)
    
    # Volume
    plt.subplot(3, 1, 3)
    plt.bar(df.index, df["Volume"], alpha=0.3, color="gray")
    plt.title("Trading Volume")
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig("data/processed/technical_analysis.png")
    plt.show()

# Main execution
if __name__ == "__main__":
    print("STARTING TECHNICAL ANALYSIS...")
    
    # Download data
    stock_data = download_stock_data("AAPL", "3mo")
    
    if stock_data is not None:
        # Calculate indicators
        stock_data = calculate_indicators(stock_data)
        
        # Display results
        print("ANALYSIS RESULTS:")
        print("=" * 40)
        latest = stock_data.iloc[-1]
        print(f"Latest Close: ${latest[Close]:.2f}")
        print(f"20-day SMA: ${latest[SMA_20]:.2f}")
        print(f"50-day SMA: ${latest[SMA_50]:.2f}")
        print(f"RSI: {latest[RSI]:.1f}")
        
        # Generate signals
        if latest[RSI] > 70:
            print("SIGNAL: OVERBOUGHT - Consider selling")
        elif latest[RSI] < 30:
            print("SIGNAL: OVERSOLD - Consider buying")
        else:
            print("SIGNAL: NEUTRAL")
            
        # Create visualization
        plot_analysis(stock_data, "AAPL")
        print("ANALYSIS COMPLETE! Chart saved.")
