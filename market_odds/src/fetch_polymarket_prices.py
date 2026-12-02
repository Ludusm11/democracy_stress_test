"""Daily price history for the Polymarket election and government markets listed by fetch_polymarket_catalog.py.

Keeps events that look electoral and name a project country (sports, COVID, "what will X say" and similar markets are dropped), and markets with at least
MIN_VOLUME dollars traded. For each one it takes the price of the first outcome ("Yes") at daily resolution from Polymarket's public CLOB API.

Writes data/processed/polymarket_daily.csv (market_id, date, price) and data/processed/polymarket_selected_markets.csv.
Run from market_odds/: ../.venv/bin/python src/fetch_polymarket_prices.py
"""
import json
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data/processed"
MIN_VOLUME = 1000
NOISE = r"covid|serie a|premier league|world cup|nba|nfl|ufc|tennis|nobel|oscar|eurovision|bitcoin|temperature|weather|ligue|la liga|bundesliga|champions|formula|f1|grand prix|olympic|ballon|say at|tariff|mention|tweet|post "


def get(url, tries=3):
    for i in range(tries):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-script"}), timeout=40))
        except Exception as e:
            if i == tries - 1:
                print("failed:", url[-60:], str(e)[:60])
                return None
            time.sleep(2 * (i + 1))


def main():
    events = pd.read_csv(PROC / "polymarket_events.csv"); markets = pd.read_csv(PROC / "polymarket_markets.csv")
    keep = events[events.looks_electoral & events.country_in_text.notna() & ~events.title.str.contains(NOISE, case=False, regex=True)]
    sel = markets[markets.event_id.isin(keep.event_id)].copy()
    sel["volume"] = pd.to_numeric(sel.volume, errors="coerce")
    sel = sel[(sel.volume >= MIN_VOLUME) & ~sel.question.str.contains(NOISE, case=False, regex=True, na=False)]
    sel = sel.merge(keep[["event_id", "title", "country_in_text"]].rename(columns={"title": "event_title"}), on="event_id")
    sel.to_csv(PROC / "polymarket_selected_markets.csv", index=False)
    print(len(keep), "events,", len(sel), "markets to fetch", flush=True)
    out, done_file = PROC / "polymarket_daily.csv", PROC / "polymarket_daily_done.txt"   # saved as it goes, so an interrupted run resumes
    done = set(done_file.read_text().split()) if done_file.exists() else set()
    if not out.exists():
        out.write_text("market_id,date,price\n")
    rows = []
    for i, m in enumerate(sel.itertuples(), start=1):
        if str(m.market_id) in done:
            continue
        token = json.loads(m.token_ids)[0]
        r = get(f"https://clob.polymarket.com/prices-history?market={token}&interval=max&fidelity=1440")
        for h in (r or {}).get("history", []):
            rows.append((m.market_id, datetime.fromtimestamp(h["t"], timezone.utc).strftime("%Y-%m-%d"), h["p"]))
        done.add(str(m.market_id))
        if i % 100 == 0 or i == len(sel):
            pd.DataFrame(rows, columns=["market_id", "date", "price"]).to_csv(out, mode="a", header=False, index=False)
            done_file.write_text("\n".join(sorted(done)))
            print(f"{i}/{len(sel)} markets", flush=True); rows = []
        time.sleep(0.1)
    d = pd.read_csv(out).drop_duplicates(["market_id", "date"], keep="last"); d.to_csv(out, index=False)
    print(len(d), "price rows")


if __name__ == "__main__":
    main()
