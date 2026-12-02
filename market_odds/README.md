# Market odds for elections and governments

Question: when a shock hits (a government falls, a scandal, a bailout, a bad macro number), how do prediction markets on elections and governments react?

Nothing here is wired into the matrix or the dashboards. This folder only collects and lines up the data.

## What is here

| File | What it is |
|---|---|
| `data/processed/markets_all.csv` | 4,039 markets with prices (2,963 Polymarket, 1,076 Kalshi): title, countries named, first and last price date, volume |
| `data/processed/odds_daily.csv` | 263,218 daily prices (the probability of "Yes", 0 to 1). Kalshi: closing mid of bid and ask, else the last trade |
| `data/processed/events.csv` | The project's 70 shock dates in one file (government falls, scandals, bailouts). Add rows here |
| `data/processed/event_windows.csv` | Event x market pairs with a price in the 7 days before and the 7 days after |
| `data/processed/coverage.csv` | How many events fall in the years the markets cover |
| `data/processed/big_move_days.csv`, `big_moves.csv` | Days when markets jumped 15+ points, by country: candidate shocks to label from the news |
| `data/processed/polymarket_*.csv`, `kalshi_*.csv` | The downloads before they were merged (Polymarket catalog of 1,929 events, 20,259 markets) |
| `data/raw/` | Raw API responses (`polymarket/events.jsonl`, `kalshi/markets.jsonl`, `kalshi/series.csv`). **Not in git** (93 MB); the fetch scripts recreate it |

## How the data was fetched

Both exchanges publish market data through public APIs that need no key. Scripts in `src/`, run in this order from the repo:

```bash
.venv/bin/python market_odds/src/fetch_polymarket_catalog.py
.venv/bin/python market_odds/src/fetch_polymarket_prices.py
.venv/bin/python market_odds/src/fetch_kalshi.py
.venv/bin/python market_odds/src/build_odds_tables.py
.venv/bin/python market_odds/src/find_big_moves.py
```

Downloaded 30 November 2026. Polymarket: markets that name one of the 28 countries (EU-27 and the UK) and look electoral, with at least $1,000 traded. Kalshi: series in the Elections, Politics and World categories whose title names one of those countries.

## What the data covers

- **Years:** the first price is January 2023. Almost everything is 2024 to 2026. Kalshi's European markets start in 2024 and mostly 2025.
- **Countries:** the UK, France, Spain, Sweden, Germany, Romania, Portugal and the Netherlands have hundreds of markets each. Austria, Belgium, Luxembourg, Malta and Ireland have fewer than 25, all since 2026.
- **Match to the project's shocks:** only **1 of the 70** shock dates has market prices on both sides of it: the French no-confidence vote on Barnier (4 December 2024). Before it, "Barnier out as prime minister in 2024" traded at 0.745 on 3 December and at 0.960 on 5 December. Of the 70 events, only 8 fall after the first price. No bailouts fall in the covered period, and the other seven recent events had no market with prices in the 7 days either side.
- **Big moves:** 2,432 moves of 15+ points on 1,016 country-days. Many are election nights or result days (Sweden September 2026, Netherlands October 2025), not reactions to economic shocks.

## Limits

- Prices are daily. Intraday data for a given event can be fetched from Polymarket's price-history endpoint at finer resolution.
- The country of a market is read from its title, so a few are missing or wrong (15 of 4,039 have no country). Polymarket pairs can cover several countries.
- A price is not a clean probability: thin markets are noisy and one trader can move them. Volume is in the `volume` column.
- Kalshi prices where the bid or ask is missing fall back to the last trade, so some days are stale.
- Event-day windows use the last price before and first price after the date. They do not separate the event from other news that day.

## What you would have to download yourself

I could not get these. None is needed for what is here.
- **Older election odds (before 2023).** Betfair Exchange historical data covers European elections back into the 2000s. It needs a Betfair account and its data portal (data.betfair.com). I have not checked what the free tier includes.
- **Macro-release surprises.** To test reactions to unemployment, inflation or other releases, I need the release dates and the consensus forecast for each, so a surprise can be computed. The repo has neither, and consensus data is usually paywalled.
- **Intrade or other archived datasets** for 2004 to 2012, if you want earlier history. I do not know of a stable public copy.
