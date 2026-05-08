import pandas as pd
import requests
import yfinance as yf


def _clean_price_data(df: pd.DataFrame, ticker: str) -> pd.DataFrame:
    df = df.copy()

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    if "Date" not in df.columns and "date" not in df.columns:
        df = df.reset_index()

    df.columns = [str(col).strip().lower().replace(" ", "_") for col in df.columns]
    if "datetime" in df.columns and "date" not in df.columns:
        df = df.rename(columns={"datetime": "date"})

    required_columns = ["date", "open", "high", "low", "close"]
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns for {ticker}: {missing_columns}")

    output_columns = [col for col in ["date", "open", "high", "low", "close", "volume"] if col in df.columns]
    df = df[output_columns].dropna(subset=["date", "close"]).copy()
    df["date"] = pd.to_datetime(df["date"]).dt.date
    df = df.sort_values("date").reset_index(drop=True)

    if df.empty:
        raise ValueError(f"No valid price data found for ticker: {ticker}")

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
            "date": pd.to_datetime(timestamps, unit="s"),
            "open": quote.get("open"),
            "high": quote.get("high"),
            "low": quote.get("low"),
            "close": adjclose or quote.get("close"),
            "volume": quote.get("volume"),
        }
    )
    return _clean_price_data(df, ticker)


def load_price_data(ticker: str, period: str = "1y") -> pd.DataFrame:
    """
    Load historical stock price data with yfinance.
    """
    ticker = ticker.strip().upper() if ticker else ""
    if not ticker:
        raise ValueError("Ticker cannot be empty.")

    try:
        raw_data = yf.Ticker(ticker).history(period=period, auto_adjust=True)
        return _clean_price_data(raw_data, ticker)
    except Exception:
        pass

    return _load_from_yahoo_chart(ticker, period)
