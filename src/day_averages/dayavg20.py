import numpy as np
def calc20DayAvg(df):
    df = df.sort_values(["Ticker", "Date"]).copy()

    df["SMA_20"] = (
        df.groupby("Ticker")["Close"]
        .rolling(window=20, min_periods=20)
        .mean()
        .reset_index(level=0, drop=True)
    )

    print(df[["Ticker", "Close", "SMA_20"]].groupby("Ticker").head(40))
    return df