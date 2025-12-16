import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt

st.set_page_config(page_title="Nifty 50 Stock Dashboard", layout="wide")

st.title("📊 Nifty 50 Stock Performance Dashboard")

DATA_DIR = "data/csv_by_symbol"

@st.cache_data
def load_data():
    data = {}
    for file in os.listdir(DATA_DIR):
        if file.endswith(".csv"):
            symbol = file.replace(".csv", "")
            df = pd.read_csv(os.path.join(DATA_DIR, file))
            data[symbol] = df
    return data

data = load_data()

# ---- MARKET OVERVIEW ----
st.header("📈 Market Overview")

summary = []
for symbol, df in data.items():
    first_price = df["Close"].iloc[0]
    last_price = df["Close"].iloc[-1]
    yearly_return = (last_price - first_price) / first_price
    summary.append([symbol, yearly_return])

summary_df = pd.DataFrame(summary, columns=["Stock", "Yearly Return"])
summary_df = summary_df.sort_values("Yearly Return", ascending=False)

col1, col2 = st.columns(2)

with col1:
    st.subheader("🟢 Top Gainers")
    st.dataframe(summary_df.head(5))

with col2:
    st.subheader("🔴 Top Losers")
    st.dataframe(summary_df.tail(5))

# ---- VOLATILITY ----
st.header("⚠️ Volatility Analysis")

volatility = []
for symbol, df in data.items():
    df["daily_return"] = df["Close"].pct_change()
    volatility.append([symbol, df["daily_return"].std()])

vol_df = pd.DataFrame(volatility, columns=["Stock", "Volatility"])

fig, ax = plt.subplots()
ax.bar(vol_df["Stock"], vol_df["Volatility"])
ax.set_ylabel("Volatility (Std Dev)")
ax.set_title("Stock Volatility")

st.pyplot(fig)

# ---- CUMULATIVE RETURN ----
st.header("📊 Cumulative Return")

fig2, ax2 = plt.subplots()

for symbol, df in data.items():
    df["daily_return"] = df["Close"].pct_change()
    df["cumulative_return"] = (1 + df["daily_return"]).cumprod()
    ax2.plot(df["Date"], df["cumulative_return"], label=symbol)

ax2.legend()
ax2.set_title("Cumulative Return Over Time")
ax2.set_ylabel("Growth")

st.pyplot(fig2)
st.sidebar.header("🔍 Filters")
selected_stock = st.sidebar.selectbox(
    "Select Stock",
    options=list(data.keys())
)

df_selected = data[selected_stock]
st.subheader(f"📌 Key Metrics – {selected_stock}")

first_price = df_selected["Close"].iloc[0]
last_price = df_selected["Close"].iloc[-1]
yearly_return = (last_price - first_price) / first_price

col1, col2, col3 = st.columns(3)

col1.metric("Start Price", f"{first_price:.2f}")
col2.metric("End Price", f"{last_price:.2f}")
col3.metric("Yearly Return", f"{yearly_return*100:.2f}%")
st.subheader("📉 Stock Price Trend")

fig3, ax3 = plt.subplots()
ax3.plot(df_selected["Date"], df_selected["Close"])
ax3.set_title(f"{selected_stock} Closing Price")
ax3.set_xlabel("Date")
ax3.set_ylabel("Price")

st.pyplot(fig3)
