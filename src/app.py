import streamlit as st
import pandas as pd

st.title("📈 Stock Market Dashboard")

# Load parquet files
close_df = pd.read_parquet("data/agg_avg_close.parquet")
vol_df = pd.read_parquet("data/agg_avg_volume.parquet")
ret_df = pd.read_parquet("data/agg_daily_return.parquet")

# Sidebar filters
tickers = close_df["ticker"].dropna().unique()
selected = st.sidebar.selectbox("Select Ticker", tickers)

start = st.sidebar.date_input("Start Date")
end = st.sidebar.date_input("End Date")

# Filter logic for close price chart
filtered_close = close_df[
    (close_df["ticker"] == selected) &
    (close_df["trade_date"] >= str(start)) &
    (close_df["trade_date"] <= str(end))
]

# Filter logic for daily returns
filtered_return = ret_df[
    (ret_df["ticker"] == selected) &
    (ret_df["trade_date"] >= str(start)) &
    (ret_df["trade_date"] <= str(end))
]

# Charts
st.subheader("Daily Average Close Price")
st.line_chart(filtered_close, x="trade_date", y="close_price")

st.subheader("Daily Returns")
st.line_chart(filtered_return, x="trade_date", y="daily_return")

st.subheader("Average Volume by Sector")
st.bar_chart(vol_df, x="sector", y="volume")
