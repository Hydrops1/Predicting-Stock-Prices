import pandas as pd

def mergeDuplicates(df):
    stocks = []
    for _, stock in df.groupby("Ticker", as_index=False):
        stock = stock.groupby(["Date","Brand_Name","Ticker","Industry_Tag","Country"], as_index=False).mean(numeric_only=True)
        stocks.append(stock)

    df = pd.concat(stocks)

    return df
