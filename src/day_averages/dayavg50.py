import numpy as np
def calc50DayAvg(df):
    df = df.sort_values(["Ticker", "Date"]).copy()

    df["SMA_50"] = (
        df.groupby("Ticker")["Close"]
        .rolling(window=50, min_periods=50)
        .mean()
        .reset_index(level=0, drop=True)
    )

    print(df[["Ticker", "Close", "SMA_50"]].groupby("Ticker").head(55))
    return df