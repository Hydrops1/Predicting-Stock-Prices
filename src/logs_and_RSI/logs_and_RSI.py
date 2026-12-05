import numpy as np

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


def logRet(df):
    # Sorting data
    df=df.sort_values(['Brand_Name','Date']).reset_index(drop=True) 
    # Adding logarithmic returns for 1,5,20 and 50 days
    for days in [1, 5, 20, 50]:
        prev_close = df.groupby('Brand_Name')['Close'].shift(days)
        df[f'LogRet{days}'] = np.log(df['Close'] / prev_close)
    return df

