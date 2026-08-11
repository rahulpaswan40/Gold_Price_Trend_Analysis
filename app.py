import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Gold Price Analysis", layout="wide")

st.title("Gold Price Trend & Volatility Analysis")
st.caption("Interactive analysis of historical gold prices, moving averages, and return distributions.")

st.sidebar.header("Dataset Input")
uploaded_file = st.sidebar.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    
    # Dataset Summary
    st.subheader("Data Overview")
    st.dataframe(df.head())
    
    # Trend Plot
    st.subheader("Price Movement & Trends")
    fig, ax = plt.subplots(figsize=(10, 4))
    sns.lineplot(data=df, ax=ax)
    st.pyplot(fig)
else:
    st.info("Please upload a CSV dataset from the sidebar to visualize trends.")
