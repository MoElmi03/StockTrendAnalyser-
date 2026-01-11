import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def predict_next_day_price(df):
    # Ensure we only use rows with valid Close prices
    df = df.dropna(subset=['Close']).copy()
    
    if len(df) < 5:
        return df['Close'].iloc[-1] if not df.empty else 0.0

    # Use the index as the independent variable (time)
    X = np.arange(len(df)).reshape(-1, 1)
    y = df['Close'].values
    
    model = LinearRegression()
    model.fit(X, y)
    
    # Predict for the next index step
    next_day_index = np.array([[len(df)]])
    predicted = model.predict(next_day_index)[0]
    
    return float(predicted)