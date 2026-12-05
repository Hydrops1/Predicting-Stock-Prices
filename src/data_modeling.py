import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from day_averages.dayavg50 import calc50DayAvg
from day_averages.dayavg20 import calc20DayAvg
from day_averages.dayavg5 import calc5DayAvg
from logs_and_RSI.logs_and_RSI import logRet, RSI

# You should use combined.csv file, for now it is
# in order to faster read the file
df = pd.read_csv("../data/raw/combined_raw.csv")

# data info
# print(df.info())
# stats about the data
# print(df.describe())

# Groups by industry (technology overrepresented)
# plt.figure(figsize=(14, 6))
# sns.countplot(data=df, x="Industry_Tag", hue="target")
# plt.xticks(rotation=45)
# plt.title("Target Distribution by Industry")
# plt.show()
# numeric = df.select_dtypes(include="number")
# correlations = numeric.corr(method="spearman")["target"].sort_values()
# print(correlations)
# plt.show()


### Data cleaning
# print(df.isnull().sum())  # for me it was 0, so i proceed

### Data modeling
# df = df.sort_values(["Ticker", "Date"]).copy()
# df["Stock_Change"] = df["Close"] - df["Open"]
# df["Stock_Change_Pct"] = (df["Stock_Change"] / df["Open"]) * 100
# next_day_change = df.groupby("Ticker")["Stock_Change_Pct"].shift(-1)
# conditions = [
#     next_day_change < -10,
#     next_day_change.between(-10, 0, inclusive="left"),
#     next_day_change.between(0, 10, inclusive="left"),
#     next_day_change >= 10
# ]
# choices = [0, 1, 2, 3]
# df["Target"] = np.select(
#     conditions,
#     choices,
#     default=-1
# ).astype("int8")
# df.loc[next_day_change.isna(), "Target"] = -1

# walking averages
df = calc50DayAvg(df)
df = calc20DayAvg(df)
df = calc5DayAvg(df)

# log ret and rsi
df = logRet(df)
df['RSI'] = df.groupby('Brand_Name')['Close'].transform(RSI)

df.to_csv("../data/processed/combined.csv", index=False)
### Bridge to production
