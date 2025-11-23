print("Testing Task 3 setup...")
try:
    import pandas as pd
    import numpy as np
    from textblob import TextBlob
    print("All imports successful!")
    
    # Test basic functionality
    sample_text = "Great company with strong earnings"
    sentiment = TextBlob(sample_text).sentiment.polarity
    print(f"Sample sentiment analysis: {sentiment}")
    
except ImportError as e:
    print(f"Import error: {e}")
