"""Find the days when election and government markets moved sharply, as candidate shocks to explain.

The project's own shock lists (government falls, scandals, bailouts) barely overlap the years these markets cover, so this works the other way round:
start from the odds, find the country-days where several markets jumped together, and label them afterwards from the news.

A move is a change of at least MOVE (in probability points, 0.15 = 15 points) between two consecutive daily prices, in a market with at least MIN_DAYS of prices and
MIN_VOLUME traded. Moves on a market's last day are dropped (resolution, not news). Writes data/processed/big_moves.csv (every move) and
data/processed/big_move_days.csv (one row per country and day, ranked by how many markets moved and how much was traded).

Run from the repo: .venv/bin/python market_odds/src/find_big_moves.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data/processed"
MOVE, MIN_DAYS, MIN_VOLUME = 0.15, 10, 5000


def main():
    markets = pd.read_csv(PROC / "markets_all.csv", dtype={"market_id": str}, parse_dates=["first_date", "last_date"])
    prices = pd.read_csv(PROC / "odds_daily.csv", dtype={"market_id": str}, parse_dates=["date"]).sort_values(["source", "market_id", "date"])
    prices["prev_price"] = prices.groupby(["source", "market_id"]).price.shift()
    prices["prev_date"] = prices.groupby(["source", "market_id"]).date.shift()
    prices["gap_days"] = (prices.date - prices.prev_date).dt.days
    prices["change"] = prices.price - prices.prev_price
    m = prices[(prices.change.abs() >= MOVE) & (prices.gap_days <= 3)].merge(markets, on=["source", "market_id"])
    m = m[(m.days >= MIN_DAYS) & (pd.to_numeric(m.volume, errors="coerce") >= MIN_VOLUME) & (m.date < m.last_date)]
    m = m.assign(country=m.countries.fillna("").str.split(",")).explode("country")
    m = m[m.country.notna() & (m.country != "")]
    cols = ["country", "date", "source", "market_id", "title", "prev_price", "price", "change", "volume"]
    m[cols].sort_values(["country", "date"]).round(4).to_csv(PROC / "big_moves.csv", index=False)
    day = m.groupby(["country", "date"]).agg(markets_moved=("market_id", "nunique"), mean_abs_move=("change", lambda s: s.abs().mean()),
                                              volume=("volume", lambda s: pd.to_numeric(s, errors="coerce").sum()),
                                              example=("title", lambda s: s.iloc[0][:110])).reset_index()
    day = day.sort_values(["markets_moved", "volume"], ascending=False)
    day.round(3).to_csv(PROC / "big_move_days.csv", index=False)
    print(len(m), "moves on", len(day), "country-days; days with 3+ markets moving:", (day.markets_moved >= 3).sum())
    print(day.head(25).to_string(index=False))


if __name__ == "__main__":
    main()
