"""Put the Polymarket and Kalshi downloads into one market table and one daily price table, and line them up with the project's shock dates.

Reads data/processed/{polymarket_selected_markets,polymarket_daily,kalshi_markets,kalshi_daily}.csv and the project's event files:
  data/reference/s1_verified_events.csv   government falls (verified_event_date)
  data/reference/s3_events.csv            scandals (decisive_date)
  data/reference/s2_bailout_programmes_ec_imf.csv  bailout approvals (approved)

Writes:
  data/processed/markets_all.csv      source, market id, title, countries named, first/last price date, number of days, volume
  data/processed/odds_daily.csv       source, market id, date, price (Kalshi: closing mid of bid and ask, else the last trade)
  data/processed/events.csv           the shock events in one file (add your own rows here: iso3, date, type, label)
  data/processed/event_windows.csv    each event x market in the same country that has a price in the 7 days before and the 7 days after the event
  data/processed/coverage.csv         how many events fall in the years the markets cover

Run from the repo: .venv/bin/python market_odds/src/build_odds_tables.py
"""
import re
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data/processed"
REF = ROOT.parent / "data/reference"
WINDOW = 7
COUNTRY = {
    "AUT": "Austria|Austrian", "BEL": "Belgium|Belgian", "BGR": "Bulgaria", "HRV": "Croatia", "CYP": "Cyprus", "CZE": "Czech", "DNK": "Denmark|Danish",
    "EST": "Estonia", "FIN": "Finland|Finnish", "FRA": "France|French", "DEU": "Germany|German|Bundestag|Berlin|Saxony|Mecklenburg|Brandenburg|Bavaria|Hesse|Thuringia",
    "GRC": "Greece|Greek", "HUN": "Hungary|Hungarian", "IRL": "Ireland|Irish", "ITA": "Italy|Italian", "LVA": "Latvia", "LTU": "Lithuania", "LUX": "Luxembourg",
    "MLT": "Malta", "NLD": "Netherlands|Dutch", "POL": "Poland|Polish|Sejm", "PRT": "Portugal|Portuguese", "ROU": "Romania", "SVK": "Slovakia", "SVN": "Slovenia",
    "ESP": "Spain|Spanish|Catalonia|Catalan|Andalusia|Navarre|Basque", "SWE": "Sweden|Swedish|Riksdag",
    "GBR": r"\bUK\b|United Kingdom|British|Britain|Scotland|Scottish|Wales|Welsh|Starmer|Reform UK",
}


def countries(text):
    return ",".join(iso for iso, pat in COUNTRY.items() if re.search(pat, text or "")) or ""


def markets_and_prices():
    pm = pd.read_csv(PROC / "polymarket_selected_markets.csv", dtype={"market_id": str})
    pd_ = pd.read_csv(PROC / "polymarket_daily.csv", dtype={"market_id": str}).assign(source="polymarket")
    pm_t = pd.DataFrame({"source": "polymarket", "market_id": pm.market_id, "title": pm.event_title + " | " + pm.question, "volume": pm.volume,
                         "countries": [countries(t) or c for t, c in zip(pm.event_title + " " + pm.question, pm.country_in_text.fillna(""))]})
    km = pd.read_csv(PROC / "kalshi_markets.csv")
    kd = pd.read_csv(PROC / "kalshi_daily.csv")
    kd["price"] = kd.mid.fillna(kd["last"])
    kd = kd.dropna(subset=["price"]).rename(columns={"ticker": "market_id"}).assign(source="kalshi", market_id=lambda d: d.market_id.astype(str))
    km_t = pd.DataFrame({"source": "kalshi", "market_id": km.ticker, "title": km._series_title + " | " + km.title.fillna("") + " " + km.yes_sub_title.fillna(""), "volume": km.volume_fp,
                         "countries": [countries(t) for t in km._series_title + " " + km.title.fillna("")]})
    prices = pd.concat([pd_[["source", "market_id", "date", "price"]], kd[["source", "market_id", "date", "price"]]], ignore_index=True)
    prices["date"] = pd.to_datetime(prices.date)
    span = prices.groupby(["source", "market_id"]).date.agg(first_date="min", last_date="max", days="size").reset_index()
    markets = pd.concat([pm_t, km_t], ignore_index=True).merge(span, on=["source", "market_id"], how="inner")
    return markets, prices


def events():
    s1 = pd.read_csv(REF / "s1_verified_events.csv")
    s3 = pd.read_csv(REF / "s3_events.csv")
    s2 = pd.read_csv(REF / "s2_bailout_programmes_ec_imf.csv")
    geo = {"EL": "GRC", "IE": "IRL", "PT": "PRT", "ES": "ESP", "CY": "CYP", "RO": "ROU", "LV": "LVA", "HU": "HUN"}
    rows = [{"iso3": r.iso3c, "date": r.verified_event_date, "type": "government fall: " + r.event_type, "label": r.episode_id, "file": "s1_verified_events"} for r in s1.itertuples()]
    rows += [{"iso3": r.iso3, "date": r.decisive_date, "type": "scandal", "label": r.event_id, "file": "s3_events"} for r in s3.itertuples()]
    rows += [{"iso3": geo.get(r.geo, r.geo), "date": r.approved, "type": "bailout approved", "label": f"{r.country} {r.programme}", "file": "s2_bailout_programmes"} for r in s2.itertuples()]
    e = pd.DataFrame(rows)
    e["date"] = pd.to_datetime(e.date, errors="coerce")
    return e.dropna(subset=["date"]).sort_values("date").reset_index(drop=True)


def windows(ev, markets, prices):
    px = {k: g.set_index("date").price.sort_index() for k, g in prices.groupby(["source", "market_id"])}
    rows = []
    for e in ev.itertuples():
        for m in markets[markets.countries.str.contains(e.iso3, na=False)].itertuples():
            s = px[(m.source, m.market_id)]
            before = s[(s.index >= e.date - pd.Timedelta(days=WINDOW)) & (s.index < e.date)]
            after = s[(s.index > e.date) & (s.index <= e.date + pd.Timedelta(days=WINDOW))]
            if before.empty or after.empty:
                continue
            rows.append({"event": e.label, "iso3": e.iso3, "event_date": e.date.date(), "event_type": e.type, "source": m.source, "market_id": m.market_id, "title": m.title,
                         "price_before": before.iloc[-1], "date_before": before.index[-1].date(), "price_after": after.iloc[0], "date_after": after.index[0].date(),
                         "change": round(after.iloc[0] - before.iloc[-1], 4), "volume": m.volume})
    return pd.DataFrame(rows)


def main():
    markets, prices = markets_and_prices()
    ev = events()
    markets.to_csv(PROC / "markets_all.csv", index=False)
    prices.to_csv(PROC / "odds_daily.csv", index=False)
    ev.to_csv(PROC / "events.csv", index=False)
    w = windows(ev, markets, prices)
    w.to_csv(PROC / "event_windows.csv", index=False)
    start = prices.groupby("source").date.min()
    cover = ev.assign(after_market_start=ev.date >= start.min()).groupby("file").agg(events=("date", "size"), since_markets_began=("after_market_start", "sum"))
    cover["with_a_market_price_around_it"] = w.groupby("event").size().reindex(ev.label).groupby(ev.file.values).apply(lambda s: s.notna().sum())
    cover.to_csv(PROC / "coverage.csv")
    print(f"{len(markets)} markets ({markets.source.value_counts().to_dict()}), {len(prices)} daily prices, first price {prices.date.min().date()}")
    print(cover.to_string())
    print(f"{w.event.nunique()} events have at least one market with prices on both sides; {len(w)} event-market pairs")


if __name__ == "__main__":
    main()
