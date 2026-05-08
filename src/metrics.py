import numpy as np
import pandas as pd


def add_return_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    if "close" not in df.columns:
        raise ValueError("DataFrame must contain a 'close' column.")

    df["daily_return"] = df["close"].pct_change()
    df["cum_return"] = (1 + df["daily_return"]).cumprod() - 1
    df["ma_5"] = df["close"].rolling(window=5).mean()
    df["ma_20"] = df["close"].rolling(window=20).mean()
    df["ma_60"] = df["close"].rolling(window=60).mean()
    return df


def calculate_summary_metrics(df: pd.DataFrame) -> dict:
    df = add_return_features(df)
    daily_return = df["daily_return"].dropna()

    total_return = df["cum_return"].iloc[-1]
    annual_volatility = daily_return.std() * np.sqrt(252)
    running_max = df["close"].cummax()
    drawdown = df["close"] / running_max - 1
    max_drawdown = drawdown.min()
    latest_close = df["close"].iloc[-1]

    return {
        "latest_close": round(float(latest_close), 4),
        "total_return": round(float(total_return), 4),
        "annual_volatility": round(float(annual_volatility), 4),
        "max_drawdown": round(float(max_drawdown), 4),
    }
