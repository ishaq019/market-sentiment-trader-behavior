# src/validate_data_access.py
from pathlib import Path
import pandas as pd


RAW = Path("Data/raw")  # NOTE: matches your folder name (capital D)
FG_PATH = RAW / "fear_greed_index.csv"
TRADES_PATH = RAW / "historical_data.csv"


def parse_epoch_best_effort(series: pd.Series) -> pd.Series:
    """
    Parse epoch timestamps robustly.
    Tries milliseconds first, then seconds. Picks the parse that yields 'reasonable' years.
    """
    s = pd.to_numeric(series, errors="coerce")

    dt_ms = pd.to_datetime(s, errors="coerce", unit="ms", utc=True)
    dt_s = pd.to_datetime(s, errors="coerce", unit="s", utc=True)

    def is_reasonable(dt: pd.Series) -> bool:
        if dt.notna().sum() == 0:
            return False
        y_min = dt.min().year
        y_max = dt.max().year
        # Safe default for crypto exchange data
        return (2016 <= y_min <= 2035) and (2016 <= y_max <= 2035)

    # Prefer ms if both look reasonable
    if is_reasonable(dt_ms):
        return dt_ms
    return dt_s


def main():
    # Existence checks
    if not FG_PATH.exists():
        raise FileNotFoundError(f"Missing: {FG_PATH.resolve()}")
    if not TRADES_PATH.exists():
        raise FileNotFoundError(f"Missing: {TRADES_PATH.resolve()}")

    # Load
    fg = pd.read_csv(FG_PATH)
    trades = pd.read_csv(TRADES_PATH)

    print("\n=== Fear/Greed CSV ===")
    print("shape:", fg.shape)
    print("cols:", list(fg.columns))
    print(fg.head(3).to_string(index=False))

    print("\n=== Trades CSV ===")
    print("shape:", trades.shape)
    print("cols:", list(trades.columns))
    print(trades.head(3).to_string(index=False))

    # Timestamp parsing
    if "Timestamp" in trades.columns:
        dt = parse_epoch_best_effort(trades["Timestamp"])
        print("\nParsed 'Timestamp' range (UTC):", dt.min(), "to", dt.max())
        print("Parsed 'Timestamp' non-null percent:", round(dt.notna().mean() * 100, 2))
    else:
        print("\nWARNING: 'Timestamp' column not found in trades CSV.")

    if "Timestamp IST" in trades.columns:
        # Try parsing common formats. Your sample looks like "02-12-2024 22:50"
        # We'll parse day-first to match that pattern (DD-MM-YYYY).
        dt_ist = pd.to_datetime(trades["Timestamp IST"], errors="coerce", dayfirst=True)
        print("\nParsed 'Timestamp IST' range (naive):", dt_ist.min(), "to", dt_ist.max())
        print("Parsed 'Timestamp IST' non-null percent:", round(dt_ist.notna().mean() * 100, 2))
    else:
        print("\nNOTE: 'Timestamp IST' column not found in trades CSV.")


if __name__ == "__main__":
    main()
