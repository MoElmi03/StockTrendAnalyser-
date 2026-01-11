import streamlit as st
import plotly.graph_objects as go
from datetime import date
import sys
import os

# Ensure the app can find the 'src' folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.datafetch import fetch_stock_data
from src.analysis import add_technical_indicators
from src.predictions import predict_next_day_price

st.set_page_config(page_title="NVDA Stock Analyzer", layout="wide")
st.title("📈 NVDA Stock Market Trend Analyzer")

# Sidebar for inputs
with st.sidebar:
    st.header("Search Parameters")
    ticker = st.text_input("Stock Symbol", "NVDA")
    start_dt = st.date_input("Start Date", date(2023, 1, 1))
    end_dt = st.date_input("End Date", date(2026, 1, 7))
    submit = st.button("Fetch & Analyze")

if submit:
    with st.spinner("Processing market data..."):
        # 1. Fetch
        data = fetch_stock_data(ticker=ticker, start=str(start_dt), end=str(end_dt))
        
        if data.empty:
            st.error("No data found. Please check the ticker or dates.")
        else:
            # 2. Analyze
            data = add_technical_indicators(data)
            
            # 3. Predict
            pred = predict_next_day_price(data)
            current_price = data['Close'].iloc[-1]

            # --- Visualizations ---
            col1, col2 = st.columns([3, 1])
            
            with col1:
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=data.index, y=data['Close'], name='Close', line=dict(color='#00d1ff')))
                fig.add_trace(go.Scatter(x=data.index, y=data['SMA_20'], name='SMA 20', line=dict(color='orange', dash='dash')))
                fig.add_trace(go.Scatter(x=data.index, y=data['EMA_20'], name='EMA 20', line=dict(color='#00ff88', dash='dot')))
                
                fig.update_layout(
                    title=f"{ticker} Price & Trends",
                    template="plotly_dark",
                    xaxis_title="Date",
                    yaxis_title="Price (USD)",
                    hovermode="x unified"
                )
                st.plotly_chart(fig, use_container_width=True)

            with col2:
                st.metric("Current Price", f"${current_price:.2f}")
                st.metric("Predicted (Next Day)", f"${pred:.2f}", f"{pred - current_price:.2f}")
                st.write("---")
                st.write("**Recent Volatility**")
                st.line_chart(data['Volatility'].tail(20))

            # --- Data Table ---
            with st.expander("View Raw Data Records"):
                st.dataframe(data.tail(50), use_container_width=True)