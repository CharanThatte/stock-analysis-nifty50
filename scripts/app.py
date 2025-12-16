import streamlit as st
import pandas as pd

st.set_page_config(page_title="NIFTY 50 Stock Dashboard", layout="wide")

st.title("📈 NIFTY 50 Stock Analysis Dashboard")

gainers = pd.read_csv("data/analysis_outputs/top_10_gainers.csv")
losers = pd.read_csv("data/analysis_outputs/top_10_losers.csv")
volatile = pd.read_csv("data/analysis_outputs/top_10_volatile_stocks.csv")

st.subheader("Top 10 Gainers")
st.dataframe(gainers)

st.subheader("Top 10 Losers")
st.dataframe(losers)

st.subheader("Top 10 Volatile Stocks")
st.dataframe(volatile)
st.bar_chart(gainers.set_index("Symbol")["Yearly_Return"])
st.bar_chart(losers.set_index("Symbol")["Yearly_Return"])
