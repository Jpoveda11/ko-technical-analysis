import yfinance as yf
import pandas as pd

TICKER = 'KO'
START = '2000-01-01'
END = '2026-08-24'

data = yf.download(TICKER, start=START, end=END, auto_adjust=False)
print(f"Rows: {len(data)}")
print(f"Range: {data.index.min().date()} to {data.index.max().date()}")
print(f"Columns: {list(data.columns)}")
print()
print("First 5 rows:")
print(data.head())
print()
print("Last 5 rows:")
print(data.tail())
print()
print("Missing values per column:")
print(data.isna().sum())

data.to_csv("ko_raw.csv")
print("\nSaved to ko_raw.csv")

if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)
    