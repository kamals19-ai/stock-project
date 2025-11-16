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

min_date = close_df["trade_date"].min()
max_date = close_df["trade_date"].max()

start = st.sidebar.date_input("Start Date", value=min_date)
end   = st.sidebar.date_input("End Date", value=max_date)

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
if not filtered_close.empty:
    st.line_chart(filtered_close, x="trade_date", y="close_price")
else:
    st.write("No data available for this date range.")

st.subheader("Daily Returns")
if not filtered_return.empty:
    st.line_chart(filtered_return, x="trade_date", y="daily_return")
else:
    st.write("No returns data available.")

st.subheader("Average Volume by Sector")
if not vol_df.empty:
    st.bar_chart(vol_df, x="sector", y="volume")
else:
    st.write("No sector data available.")
