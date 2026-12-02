"""List every Polymarket event about elections and governments in the project's countries.

Searches Polymarket's public search API (no key needed) for each country with several phrases, keeps the raw events, and writes:
  data/raw/polymarket/events.jsonl       one raw event (with its markets) per line
  data/processed/polymarket_events.csv   one row per event: country, dates, volume, number of markets, whether it looks electoral
  data/processed/polymarket_markets.csv  one row per market: question, token ids, dates, volume, final prices

Run from market_odds/: ../.venv/bin/python src/fetch_polymarket_catalog.py
"""
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data/raw/polymarket", ROOT / "data/processed"
COUNTRIES = {
    "AUT": "Austria", "BEL": "Belgium", "BGR": "Bulgaria", "HRV": "Croatia", "CYP": "Cyprus", "CZE": "Czech", "DNK": "Denmark", "EST": "Estonia",
    "FIN": "Finland", "FRA": "France", "DEU": "Germany", "GRC": "Greece", "HUN": "Hungary", "IRL": "Ireland", "ITA": "Italy", "LVA": "Latvia",
    "LTU": "Lithuania", "LUX": "Luxembourg", "MLT": "Malta", "NLD": "Netherlands", "POL": "Poland", "PRT": "Portugal", "ROU": "Romania",
    "SVK": "Slovakia", "SVN": "Slovenia", "ESP": "Spain", "SWE": "Sweden", "GBR": "UK",
}
PHRASES = ["{c} election", "{c} prime minister", "{c} government", "{c} parliament", "{c} coalition", "{c} president"]
ELECTORAL = re.compile(r"elect|prime minister|chancellor|president|government|coalition|parliament|snap|confidence|referendum|vote|party|minister|cabinet", re.I)
NOT_ELECTORAL = re.compile(r"mayor|world cup|euro 20|eurovision|champions league|bitcoin|\bnba\b|\bnfl\b", re.I)
HEADERS = {"User-Agent": "research-script"}


def get(url, tries=3):
    for i in range(tries):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=40))
        except Exception as e:  # network hiccup or rate limit: wait and retry
            if i == tries - 1:
                print("failed:", url, e)
                return None
            time.sleep(2 * (i + 1))


def search(query, max_pages=4):
    out = []
    for page in range(1, max_pages + 1):
        r = get("https://gamma-api.polymarket.com/public-search?q=" + urllib.parse.quote(query) + f"&limit_per_type=20&page={page}")
        if not r:
            break
        out += r.get("events", [])
        if not r.get("pagination", {}).get("hasMore"):
            break
        time.sleep(0.15)
    return out


def main():
    RAW.mkdir(parents=True, exist_ok=True); PROC.mkdir(parents=True, exist_ok=True)
    events = {}
    for iso, name in COUNTRIES.items():
        for phrase in PHRASES:
            for e in search(phrase.format(c=name)):
                events.setdefault(e["id"], {**e, "_queried_country": iso})
        print(iso, len(events), flush=True)
    with open(RAW / "events.jsonl", "w", encoding="utf8") as f:
        for e in events.values():
            f.write(json.dumps(e) + "\n")

    ev_rows, mk_rows = [], []
    for e in events.values():
        text = " ".join(str(e.get(k) or "") for k in ("title", "slug", "description"))
        hit = [iso for iso, name in COUNTRIES.items() if re.search(r"\bUK\b|United Kingdom|British|Britain" if iso == "GBR" else rf"\b{name}", text, re.I)]
        if "French" in text:
            hit.append("FRA")
        ev_rows.append({"event_id": e["id"], "slug": e.get("slug"), "title": e.get("title"), "start": (e.get("startDate") or "")[:10], "end": (e.get("endDate") or "")[:10],
                        "closed": e.get("closed"), "volume": e.get("volume"), "markets": len(e.get("markets", [])), "queried_country": e["_queried_country"],
                        "country_in_text": ",".join(sorted(set(hit))), "looks_electoral": bool(ELECTORAL.search(text)) and not NOT_ELECTORAL.search(e.get("title") or "")})
        for m in e.get("markets", []):
            mk_rows.append({"event_id": e["id"], "market_id": m.get("id"), "question": m.get("question"), "outcomes": m.get("outcomes"), "token_ids": m.get("clobTokenIds"),
                            "created": (m.get("createdAt") or "")[:10], "end": (m.get("endDate") or "")[:10], "closed_time": m.get("closedTime"), "closed": m.get("closed"),
                            "volume": m.get("volume"), "final_prices": m.get("outcomePrices"), "condition_id": m.get("conditionId")})
    pd.DataFrame(ev_rows).to_csv(PROC / "polymarket_events.csv", index=False)
    pd.DataFrame(mk_rows).to_csv(PROC / "polymarket_markets.csv", index=False)
    print(len(ev_rows), "events,", len(mk_rows), "markets")


if __name__ == "__main__":
    main()
