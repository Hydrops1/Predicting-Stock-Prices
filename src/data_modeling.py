import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from NATR.calculate_NATR_and_ER import calcNATRandER
from day_averages.dayavg50 import calc50DayAvg
from day_averages.dayavg20 import calc20DayAvg
from day_averages.dayavg5 import calc5DayAvg
from logs_and_RSI.logs_and_RSI import logRet, RSI
from data_smoothing.merge_duplicates import mergeDuplicates
from data_smoothing.change_years_into_one import convert_into_one_file

# You should use combined.csv file, for now it is
# in order to faster read the file
convert_into_one_file()

targetTreshold = 3
df = pd.read_csv("../data/raw/year-by-year-data/combined_raw.csv")

df = mergeDuplicates(df)

df = df.sort_values(["Ticker", "Date"]).copy()
df["Stock_Change"] = df["Close"] - df["Open"]
df["Stock_Change_Pct"] = (df["Stock_Change"] / df["Open"]) * 100
next_day_change = df.groupby("Ticker")["Stock_Change_Pct"].shift(-1)
conditions = [
    next_day_change < (-1*targetTreshold),
    next_day_change.between((-1*targetTreshold), 0, inclusive="left"),
    next_day_change.between(0, targetTreshold, inclusive="left"),
    next_day_change >= targetTreshold
]
choices = [0, 1, 2, 3]
df["Target"] = np.select(
    conditions,
    choices,
    default=-1
).astype("int8")
df.loc[next_day_change.isna(), "Target"] = -1

df = calc50DayAvg(df)
df = calc20DayAvg(df)
df = calc5DayAvg(df)

df = logRet(df)
# Adding RSI
df['RSI'] = df.groupby('Brand_Name')['Close'].transform(RSI)

df = calcNATRandER(df)

df.to_csv("../data/processed/combined.csv", index=False)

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

### Bridge to production

