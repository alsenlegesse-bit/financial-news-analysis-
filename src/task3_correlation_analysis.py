import pandas as pd
import numpy as np
from textblob import TextBlob
from scipy.stats import pearsonr
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

print("=== Task 3: News Sentiment and Stock Correlation Analysis ===")

class NewsStockCorrelation:
    def __init__(self, news_data, stock_data):
        self.news_data = news_data
        self.stock_data = stock_data
        self.merged_data = None
        
    def prepare_news_data(self):
        print("1. Preparing news data...")
        self.news_data['date'] = pd.to_datetime(self.news_data['date']).dt.date
        
        print("2. Performing sentiment analysis on headlines...")
        self.news_data['sentiment'] = self.news_data['headline'].apply(
            lambda x: TextBlob(str(x)).sentiment.polarity
        )
        
        daily_sentiment = self.news_data.groupby('date').agg({
            'sentiment': 'mean',
            'headline': 'count'
        }).rename(columns={'headline': 'article_count'})
        
        return daily_sentiment
    
    def prepare_stock_data(self):
        print("3. Preparing stock data...")
        self.stock_data['Date'] = pd.to_datetime(self.stock_data['Date'])
        stock_data = self.stock_data.set_index('Date').sort_index()
        stock_data['daily_return'] = stock_data['Close'].pct_change() * 100
        daily_returns = stock_data[['daily_return']].copy()
        daily_returns.index = daily_returns.index.date
        return daily_returns
    
    def merge_datasets(self):
        print("4. Merging datasets...")
        daily_sentiment = self.prepare_news_data()
        daily_returns = self.prepare_stock_data()
        
        self.merged_data = daily_sentiment.merge(
            daily_returns, 
            left_index=True, 
            right_index=True, 
            how='inner'
        )
        
        print(f"   Merged data shape: {self.merged_data.shape}")
        return self.merged_data
    
    def calculate_correlation(self):
        if self.merged_data is None:
            self.merge_datasets()
        
        clean_data = self.merged_data.dropna()
        
        if len(clean_data) < 2:
            print("Not enough data points for correlation analysis")
            return None, None
        
        correlation, p_value = pearsonr(
            clean_data['sentiment'], 
            clean_data['daily_return']
        )
        
        return correlation, p_value
    
    def generate_report(self):
        print("5. Generating correlation report...")
        correlation, p_value = self.calculate_correlation()
        
        print("\n" + "="*60)
        print("CORRELATION ANALYSIS RESULTS")
        print("="*60)
        print(f"Pearson Correlation Coefficient: {correlation:.4f}")
        print(f"P-value: {p_value:.4f}")
        
        if correlation is not None:
            if abs(correlation) < 0.1:
                strength = "very weak"
            elif abs(correlation) < 0.3:
                strength = "weak"
            elif abs(correlation) < 0.5:
                strength = "moderate"
            else:
                strength = "strong"
            
            direction = "positive" if correlation > 0 else "negative"
            significance = "statistically significant" if p_value < 0.05 else "not statistically significant"
            
            print(f"\nInterpretation: {strength} {direction} correlation")
            print(f"This result is {significance} (p < 0.05)")
        
        return correlation, p_value

def main():
    try:
        news_df = pd.read_csv('data/sample_news.csv')
        stock_df = pd.read_csv('data/sample_stocks.csv')
        
        print(f"Loaded news data: {news_df.shape}")
        print(f"Loaded stock data: {stock_df.shape}")
        
        analyzer = NewsStockCorrelation(news_df, stock_df)
        correlation, p_value = analyzer.generate_report()
        
        print("\n" + "="*60)
        print("TASK 3 COMPLETED SUCCESSFULLY!")
        print("="*60)
        
    except FileNotFoundError:
        print("Sample data files not found.")
        print("Please ensure data/sample_news.csv and data/sample_stocks.csv exist")
    except Exception as e:
        print(f"Error during analysis: {e}")

if __name__ == "__main__":
    main()
