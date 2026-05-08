import pandas as pd
import requests
import yfinance as yf


_PERIOD_DAYS = {
    "3mo": 92,
    "6mo": 183,
    "1y": 365,
    "2y": 730,
    "5y": 1826,
}


def _normalize_columns(df: pd.DataFrame, ticker: str) -> pd.DataFrame:
    df = df.copy()

    if isinstance(df.columns, pd.MultiIndex):
        if ticker.upper() in [str(value).upper() for value in df.columns.get_level_values(-1)]:
            df.columns = df.columns.get_level_values(0)
        else:
            df.columns = ["_".join(str(part) for part in col if part) for col in df.columns]

    df = df.reset_index()
    df.columns = [str(col).strip().lower().replace(" ", "_") for col in df.columns]
    return df


def _load_from_yahoo_chart(ticker: str, period: str) -> pd.DataFrame:
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
    params = {
        "range": period,
        "interval": "1d",
        "includeAdjustedClose": "true",
    }
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, params=params, headers=headers, timeout=20)
    response.raise_for_status()

    payload = response.json()
    result = payload.get("chart", {}).get("result") or []
    if not result:
        raise ValueError(f"No fallback data found for ticker: {ticker}")

    price_result = result[0]
    timestamps = price_result.get("timestamp") or []
    quote = (price_result.get("indicators", {}).get("quote") or [{}])[0]
    adjclose = (price_result.get("indicators", {}).get("adjclose") or [{}])[0].get("adjclose")

    df = pd.DataFrame(
        {
            "date": pd.to_datetime(timestamps, unit="s").date,
            "open": quote.get("open"),
            "high": quote.get("high"),
            "low": quote.get("low"),
            "close": adjclose or quote.get("close"),
            "volume": quote.get("volume"),
        }
    )
    df = df.dropna(subset=["date", "close"]).reset_index(drop=True)
    if df.empty:
        raise ValueError(f"No fallback data found for ticker: {ticker}")

    return df


def load_price_data(ticker: str, period: str = "1y") -> pd.DataFrame:
    """
    Load historical stock price data from Yahoo Finance.
    """
    ticker = ticker.strip().upper() if ticker else ""
    if not ticker:
        raise ValueError("Ticker cannot be empty.")

    try:
        df = _load_from_yahoo_chart(ticker, period)
    except Exception:
        df = pd.DataFrame()

    if df.empty:
        try:
            df = yf.download(ticker, period=period, auto_adjust=True, progress=False)
        except Exception:
            df = pd.DataFrame()

    if df.empty:
        raise ValueError(f"No data found for ticker: {ticker}")

    df = _normalize_columns(df, ticker)
    required_columns = {"date", "close"}
    missing_columns = required_columns - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns from price data: {sorted(missing_columns)}")

    return df
