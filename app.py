import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import yfinance as yf

st.set_page_config(page_title="Gold Price Analysis Dashboard", layout="wide")

st.title("Gold Price Trend & Volatility Analysis")
st.caption("Historical price trends, moving averages, return volatility, and feature correlation.")

@st.cache_data
def load_data():
    gold = yf.Ticker("GC=F")
    df = gold.history(period="10y")
    df.reset_index(inplace=True)
    df['Date'] = pd.to_datetime(df['Date']).dt.tz_localize(None)
    
    df['Year'] = df['Date'].dt.year
    df['20_MA'] = df['Close'].rolling(window=20).mean()
    df['50_MA'] = df['Close'].rolling(window=50).mean()
    df['200_MA'] = df['Close'].rolling(window=200).mean()
    df['Daily_Return'] = df['Close'].pct_change() * 100
    df['Rolling_Volatility'] = df['Daily_Return'].rolling(window=20).std()
    return df

try:
    df = load_data()

    # Summary Metrics
    st.subheader("Key Summary Metrics")
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Latest Close", f"${df['Close'].iloc[-1]:.2f}")
    k2.metric("10Y High", f"${df['High'].max():.2f}")
    k3.metric("10Y Low", f"${df['Low'].min():.2f}")
    k4.metric("Average Price", f"${df['Close'].mean():.2f}")
    k5.metric("Total Records", f"{len(df):,}")

    st.divider()

    # Preview & Describe
    st.subheader("Data Preview & Summary Statistics")
    c1, c2 = st.columns(2)
    with c1:
        st.write("*Dataset Preview*")
        st.dataframe(pd.concat([df.head(3), df.tail(3)]))
    with c2:
        st.write("*Statistical Summary*")
        st.dataframe(df[['Open', 'High', 'Low', 'Close', 'Volume', 'Daily_Return']].describe().T)

    st.divider()

    # Trends & Moving Averages
    st.subheader("Price Movements & Moving Averages")
    fig1, ax1 = plt.subplots(figsize=(12, 4))
    ax1.plot(df['Date'], df['Close'], label='Close Price', color='gold', alpha=0.9, linewidth=1.5)
    ax1.plot(df['Date'], df['20_MA'], label='20-Day MA', color='green', linestyle='--', alpha=0.7)
    ax1.plot(df['Date'], df['50_MA'], label='50-Day MA', color='blue', linestyle='--', alpha=0.7)
    ax1.plot(df['Date'], df['200_MA'], label='200-Day MA', color='red', linestyle='--', alpha=0.7)
    ax1.set_ylabel("Price (USD)")
    ax1.legend()
    st.pyplot(fig1)

    st.divider()

    # Volatility
    st.subheader("Returns & Volatility Analysis")
    col_v1, col_v2 = st.columns(2)
    with col_v1:
        st.write("*Daily Return Distribution (%)*")
        fig2, ax2 = plt.subplots(figsize=(6, 3.5))
        sns.histplot(df['Daily_Return'].dropna(), kde=True, ax=ax2, color="teal", bins=40)
        ax2.set_xlabel("Daily Return (%)")
        st.pyplot(fig2)
    with col_v2:
        st.write("*20-Day Rolling Volatility*")
        fig3, ax3 = plt.subplots(figsize=(6, 3.5))
        ax3.plot(df['Date'], df['Rolling_Volatility'], color="crimson", alpha=0.8)
        ax3.set_ylabel("Standard Deviation")
        st.pyplot(fig3)

    st.divider()

    # Boxplot & Heatmap
    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("Annual Price Distributions")
        fig4, ax4 = plt.subplots(figsize=(6, 4))
        sns.boxplot(data=df, x='Year', y='Close', ax=ax4, palette='Blues')
        plt.xticks(rotation=45)
        st.pyplot(fig4)
    with col_b:
        st.subheader("Feature Correlation Matrix")
        fig5, ax5 = plt.subplots(figsize=(6, 4))
        corr = df[['Open', 'High', 'Low', 'Close', 'Volume', 'Daily_Return']].corr()
        sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", ax=ax5)
        st.pyplot(fig5)

except Exception as e:
    st.error(f"Error loading dashboard data: {e}")
