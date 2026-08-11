import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import yfinance as yf

st.set_page_config(page_title="Gold Price Analysis", layout="wide")

st.title("Gold Price Trend & Volatility Analysis")
st.caption("Historical & trend analysis of Gold Prices (XAU/USD)")

@st.cache_data
def load_gold_data():
    # Fetching historical Gold Price data via Yahoo Finance
    gold = yf.Ticker("GC=F")
    df = gold.history(period="10y")
    df.reset_index(inplace=True)
    return df

df = load_gold_data()

# Data Summary
st.subheader("Data Overview")
st.dataframe(df[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']].tail(10))

# Visualizations
st.subheader("Gold Price Trend (Close Price)")
fig, ax = plt.subplots(figsize=(10, 4))
sns.lineplot(data=df, x='Date', y='Close', ax=ax, color='gold')
plt.title("Gold Closing Price Over Time")
plt.xlabel("Year")
plt.ylabel("Price (USD)")
st.pyplot(fig)
