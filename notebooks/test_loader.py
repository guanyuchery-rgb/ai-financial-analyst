from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import load_price_data
from src.metrics import add_return_features, calculate_summary_metrics


df = load_price_data("AAPL", "6mo")
df = add_return_features(df)

print(df.head())
print(df.tail())
print(df[["date", "close", "daily_return", "ma_20"]].tail())
print(calculate_summary_metrics(df))
