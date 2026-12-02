"""Download Kalshi election and government markets for the project's countries, with daily price history.

Kalshi's public market-data API needs no key. Steps:
  1. list every series; keep those in the Elections, Politics and World categories whose title names a project country (or a European institution)
  2. list each series' markets, live and historical (markets settled before the exchange's historical cutoff sit under /historical)
  3. pull daily candlesticks for each market

Writes:
  data/raw/kalshi/series.csv         the matching series
  data/raw/kalshi/markets.jsonl      raw markets
  data/processed/kalshi_markets.csv  one row per market
  data/processed/kalshi_daily.csv    one row per market and day: bid, ask and mid (closing), volume, open interest

Run from market_odds/: ../.venv/bin/python src/fetch_kalshi.py
"""
import json
import re
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data/raw/kalshi", ROOT / "data/processed"
BASE = "https://api.elections.kalshi.com/trade-api/v2"
PLACES = ("Austria|Austrian|Belgium|Belgian|Bulgaria|Croatia|Cyprus|Czech|Denmark|Danish|Estonia|Finland|Finnish|France|French|Germany|German|Bundestag|"
          "Greece|Greek|Hungary|Hungarian|Ireland|Irish|Italy|Italian|Latvia|Lithuania|Luxembourg|Malta|Netherlands|Dutch|Poland|Polish|Sejm|Portugal|"
          "Portuguese|Romania|Slovakia|Slovenia|Spain|Spanish|Sweden|Swedish|Riksdag|UK |U\\.K\\.|United Kingdom|British|Britain|Scottish|Scotland|Welsh|Wales|"
          "European|Europe|Brexit|Bavaria|Saxony|Brandenburg|Berlin|Hesse|Thuringia|Mecklenburg|Rhineland|Baden|Catalan|Catalonia|Andalusia|Navarre|Basque")
CATEGORIES = {"Elections", "Politics", "World"}
HEADERS = {"User-Agent": "research-script"}


def get(url, tries=3):
    for i in range(tries):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=60))
        except Exception as e:
            if i == tries - 1:
                print("failed:", url, str(e)[:80])
                return None
            time.sleep(2 * (i + 1))


def markets_of(series, path):
    out, cursor = [], ""
    while True:
        r = get(f"{BASE}{path}?series_ticker={series}&limit=1000" + (f"&cursor={cursor}" if cursor else ""))
        if not r:
            break
        out += r.get("markets", [])
        cursor = r.get("cursor") or ""
        if not cursor:
            break
    return out


def ts(s):
    return int(datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp())


def candles(series, m, historical):
    start = ts(m["open_time"]) - 86400
    end = min(ts(m["close_time"]) + 86400, int(time.time())) if m.get("close_time") else int(time.time())
    path = f"/historical/markets/{m['ticker']}/candlesticks" if historical else f"/series/{series}/markets/{m['ticker']}/candlesticks"
    r = get(f"{BASE}{path}?start_ts={start}&end_ts={end}&period_interval=1440")
    return (r or {}).get("candlesticks", [])


def dollars(d, k):
    v = (d or {}).get(k)
    return float(v) if v not in (None, "") else None


def main():
    RAW.mkdir(parents=True, exist_ok=True); PROC.mkdir(parents=True, exist_ok=True)
    series = get(f"{BASE}/series?limit=1000")["series"]
    keep = [s for s in series if s.get("category") in CATEGORIES and re.search(PLACES, s.get("title") or "")]
    pd.DataFrame([{"ticker": s["ticker"], "title": s["title"], "category": s["category"], "frequency": s.get("frequency")} for s in keep]).to_csv(RAW / "series.csv", index=False)
    print(len(series), "series;", len(keep), "match the project's countries", flush=True)
    markets, daily = [], []
    for i, s in enumerate(keep, start=1):
        for historical, path in ((False, "/markets"), (True, "/historical/markets")):
            for m in markets_of(s["ticker"], path):
                if not m.get("open_time"):
                    continue
                markets.append({**m, "_series": s["ticker"], "_series_title": s["title"], "_historical": historical})
                for c in candles(s["ticker"], m, historical):
                    bid, ask = dollars(c.get("yes_bid"), "close_dollars"), dollars(c.get("yes_ask"), "close_dollars")
                    daily.append({"ticker": m["ticker"], "date": datetime.fromtimestamp(c["end_period_ts"], timezone.utc).strftime("%Y-%m-%d"), "bid": bid, "ask": ask,
                                  "mid": None if bid is None or ask is None else round((bid + ask) / 2, 4), "last": dollars(c.get("price"), "close_dollars"),
                                  "volume": c.get("volume_fp"), "open_interest": c.get("open_interest_fp")})
                time.sleep(0.05)
        if i % 10 == 0:
            print(f"{i}/{len(keep)} series, {len(markets)} markets, {len(daily)} daily rows", flush=True)
    with open(RAW / "markets.jsonl", "w", encoding="utf8") as f:
        for m in markets:
            f.write(json.dumps(m) + "\n")
    cols = ["ticker", "event_ticker", "_series", "_series_title", "title", "yes_sub_title", "status", "result", "open_time", "close_time", "volume_fp", "open_interest_fp", "_historical"]
    pd.DataFrame(markets).reindex(columns=cols).to_csv(PROC / "kalshi_markets.csv", index=False)
    pd.DataFrame(daily).to_csv(PROC / "kalshi_daily.csv", index=False)
    print(len(markets), "markets;", len(daily), "daily rows")


if __name__ == "__main__":
    main()
