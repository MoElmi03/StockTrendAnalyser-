import pandas as pd

def add_technical_indicators(df, sma_window=20):
    df = df.copy()
    
    # Calculate Indicators
    if len(df) >= sma_window:
        df['SMA_20'] = df['Close'].rolling(window=sma_window).mean()
        df['EMA_20'] = df['Close'].ewm(span=sma_window, adjust=False).mean()
    else:
        df['SMA_20'] = df['Close']
        df['EMA_20'] = df['Close']
    
    # Calculate Returns and Volatility
    df['Daily_Return'] = df['Close'].pct_change()
    df['Volatility'] = df['Daily_Return'].rolling(window=sma_window).std()
    
    return df