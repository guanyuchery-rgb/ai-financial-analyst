import matplotlib.pyplot as plt
import pandas as pd


def plot_price_with_moving_averages(df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df["date"], df["close"], label="Close Price")

    if "ma_5" in df.columns:
        ax.plot(df["date"], df["ma_5"], label="MA5", alpha=0.8)
    if "ma_20" in df.columns:
        ax.plot(df["date"], df["ma_20"], label="MA20")
    if "ma_60" in df.columns:
        ax.plot(df["date"], df["ma_60"], label="MA60")

    ax.set_title("Price Trend with Moving Averages")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()
    fig.tight_layout()
    return fig


def plot_cumulative_return(df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df["date"], df["cumulative_return"], label="Cumulative Return")
    ax.set_title("Cumulative Return")
    ax.set_xlabel("Date")
    ax.set_ylabel("Return")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()
    fig.tight_layout()
    return fig


def plot_drawdown(df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.fill_between(df["date"], df["drawdown"], 0, alpha=0.3, label="Drawdown")
    ax.plot(df["date"], df["drawdown"], linewidth=1)
    ax.set_title("Drawdown")
    ax.set_xlabel("Date")
    ax.set_ylabel("Drawdown")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()
    fig.tight_layout()
    return fig
