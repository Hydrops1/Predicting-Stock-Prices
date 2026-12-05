import pandas as pd
from pathlib import Path

raw_folder = Path(r"..\data\raw\year-by-year-data")

processed_folder = Path(r"..\data\processed\year-by-year-data")

file = raw_folder / "combined.csv"

df = pd.read_csv(file)

stocks = []
for _, stock in df.groupby("Ticker", as_index=False):
    stock = stock.groupby(["Date","Brand_Name","Ticker","Industry_Tag","Country"], as_index=False).mean(numeric_only=True)
    stocks.append(stock)

df = pd.concat(stocks)

df.to_csv(processed_folder / file.name, index=False)