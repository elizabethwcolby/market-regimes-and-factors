"""Download fund prices and convert them to monthly returns."""
from pathlib import Path

import yfinance as yf

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

FUNDS = [
    "FCNTX", "AGTHX", "DODGX", "VWNDX", "VWELX", "PRWCX",  # active
    "SPY", "IWM", "IWD", "IWF", "MTUM", "QUAL",            # passive
]
START = "2013-07-01"  # QUAL launched in July 2013


def load_prices(tickers, start=START):
    """Daily prices, adjusted for dividends and splits."""
    data = yf.download(tickers, start=start, auto_adjust=True, threads=False)
    prices = data["Close"][tickers]
    missing = prices.columns[prices.isna().all()].tolist()
    if missing:
        raise ValueError(f"No prices downloaded for {missing}. Try again.")
    return prices


def monthly_returns(prices):
    """Turn daily prices into monthly returns (0.02 means 2%)."""
    month_end = prices.resample("ME").last()
    returns = month_end.pct_change()
    return returns.dropna()


if __name__ == "__main__":
    RAW.mkdir(parents=True, exist_ok=True)
    returns = monthly_returns(load_prices(FUNDS))
    returns.to_csv(RAW / "fund_returns.csv")
    print(returns.shape)
    print(returns.head(3).round(4))
