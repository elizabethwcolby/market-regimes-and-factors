"""Download monthly Fama-French factors plus momentum."""
from pathlib import Path

from pandas_datareader import data as web

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
START = "2013-08-01"  # first month of our fund returns


def load_factors(start=START):
    """Monthly factor returns as decimals (0.02 means 2%)."""
    five = web.DataReader("F-F_Research_Data_5_Factors_2x3", "famafrench", start=start)[0]
    momentum = web.DataReader("F-F_Momentum_Factor", "famafrench", start=start)[0]
    momentum.columns = ["MOM"]
    factors = five.join(momentum, how="inner")
    factors = factors / 100
    factors.index = factors.index.to_timestamp("M").normalize()
    factors.index.name = "Date"
    return factors


if __name__ == "__main__":
    RAW.mkdir(parents=True, exist_ok=True)
    factors = load_factors()
    factors.to_csv(RAW / "factors.csv")
    print(factors.shape)
    print(factors.head(3).round(4))
    print("Average per year:")
    print((factors.mean() * 12).round(3))
