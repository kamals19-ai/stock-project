import pandas as pd
import numpy as np

RAW_FILE = "data/raw_stock_market.csv"
CLEAN_FILE = "data/cleaned.parquet"

def normalize_column(col):
    return (
        col.strip()
           .lower()
           .replace(" ", "_")
           .replace("-", "_")
    )

def main():
    print("Loading CSV...")
    df = pd.read_csv(RAW_FILE)

    # Normalize column names
    df.columns = [normalize_column(c) for c in df.columns]

    # Standardize missing values
    missing_vals = ["", " ", "na", "NA", "N/A", "null", "-", "NaN"]
    df.replace(missing_vals, np.nan, inplace=True)

    # Trim whitespace for all string columns
    for col in df.select_dtypes(include="object"):
        df[col] = df[col].astype(str).str.strip()

    # Convert trade_date to yyyy-MM-dd
    df["trade_date"] = pd.to_datetime(df["trade_date"], format="%m/%d/%Y", errors="coerce")
    df["trade_date"] = df["trade_date"].dt.strftime("%Y-%m-%d")

    # Convert numeric fields
    df["open_price"] = pd.to_numeric(df["open_price"], errors="coerce")
    df["close_price"] = pd.to_numeric(df["close_price"], errors="coerce")
    df["volume"] = pd.to_numeric(df["volume"], errors="coerce")

    # Drop duplicates
    df.drop_duplicates(inplace=True)

    # Save cleaned parquet
    df.to_parquet(CLEAN_FILE, index=False)
    print("Saved cleaned.parquet ✔")

if __name__ == "__main__":
    main()
