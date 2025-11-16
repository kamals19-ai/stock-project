import pandas as pd

CLEAN_FILE = "data/cleaned.parquet"

def main():
    df = pd.read_parquet(CLEAN_FILE)

    # 1 — Average close price per day per ticker
    agg1 = df.groupby(["trade_date", "ticker"])["close_price"].mean().reset_index()
    agg1.to_parquet("data/agg_avg_close.parquet", index=False)

    # 2 — Average volume per sector
    agg2 = df.groupby("sector")["volume"].mean().reset_index()
    agg2.to_parquet("data/agg_avg_volume.parquet", index=False)

    # 3 — Daily return per ticker
    df = df.sort_values(["ticker", "trade_date"])
    df["prev_close"] = df.groupby("ticker")["close_price"].shift(1)
    df["daily_return"] = (df["close_price"] - df["prev_close"]) / df["prev_close"]
    agg3 = df.dropna(subset=["daily_return"])
    agg3.to_parquet("data/agg_daily_return.parquet", index=False)

    print("Aggregations saved ✔")

if __name__ == "__main__":
    main()
