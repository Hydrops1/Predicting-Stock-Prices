import numpy as np
def calc5DayAvg(df):
    df = df.sort_values(["Ticker", "Date"]).copy()

    df["SMA_5"] = (
        df.groupby("Ticker")["Close"]
        .rolling(window=5, min_periods=5)
        .mean()
        .reset_index(level=0, drop=True)
    )

    print(df[["Ticker", "Close", "SMA_5"]].groupby("Ticker").head(10))
    return df