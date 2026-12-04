import pandas as pd
import numpy as np
from pathlib import Path

# Merging data from all years into combined.csv

folder = Path(r"../data/raw/year-by-year-data")
files = list(folder.glob("*.csv"))
df = pd.concat([pd.read_csv(file) for file in files], ignore_index=True)
df.to_csv(folder / "combined.csv", index=False)

#print("Current directory:", Path.cwd())
#print("Folder exists:", folder.exists())
#print("Files:", files)

# Reading data
df=pd.read_csv('../data/raw/year-by-year-data/combined.csv')

# Calculates RSI from last 14 days
def RSI(series):
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.ewm(alpha=1 / 14, min_periods=14, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / 14, min_periods=14, adjust=False).mean()
    rs = np.where(avg_loss == 0, np.inf, avg_gain / avg_loss)
    rsi = 100 - (100 / (1 + rs))
    return rsi

# Sorting data
df=df.sort_values(['Brand_Name','Date']).reset_index(drop=True)

# Adding logarithmic returns for 1,5,20 and 50 days
for days in [1, 5, 20, 50]:
    prev_close = df.groupby('Brand_Name')['Close'].shift(days)
    df[f'Log return from {days} days'] = np.log(df['Close'] / prev_close)

# Adding RSI
df['RSI'] = df.groupby('Brand_Name')['Close'].transform(RSI)

# Loading updated data into log_RSI.csv file
df.to_csv("../data/processed/log_RSI.csv", index=False)
