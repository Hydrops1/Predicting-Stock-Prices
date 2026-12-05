import pandas as pd
import numpy as np
from pathlib import Path


folder = Path(r"..\data\processed\year-by-year-data")

file = folder / "combined.csv"

df = pd.read_csv(file)

df = df.sort_values(["Ticker", "Date"])

prev_close = df.groupby("Ticker")["Close"].shift(1)


df["TR"] = pd.concat([
    df["High"] - df["Low"],
    (df["High"] - prev_close).abs(),
    (df["Low"] - prev_close).abs()
], axis=1).max(axis=1)


df["ATR"] = (
    df.groupby("Ticker")["TR"]
        .transform(lambda x: x.rolling(14, min_periods=1).mean())
)

df["Normalised_ATR"] = df["ATR"] / df["Close"] * 100

df.drop(columns=["TR", "ATR"]).to_csv(
    folder / file.name, index=False
)


