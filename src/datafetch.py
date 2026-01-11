import yfinance as yf
import pandas as pd
import os

def fetch_stock_data(ticker="NVDA", start="2023-01-01", end=None, save_path="data/sampledata.csv"):
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    
    if end is None:
        end = pd.Timestamp.today().strftime("%Y-%m-%d")
    
    # Download data
    data = yf.download(ticker, start=start, end=end, interval="1d")
    
    # CRITICAL FIX: Flatten MultiIndex columns (e.g., ('Close', 'NVDA') -> 'Close')
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)
    
    data.index = pd.to_datetime(data.index)
    
    if not data.empty:
        data.to_csv(save_path)
        
    return data