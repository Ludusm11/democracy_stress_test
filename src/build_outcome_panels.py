"""Outcome panels for the "what moves democracy" matrix: data/processed/outcomes_long.csv and outcomes_meta.csv.

Four families, all EU-27 (France kept in the files; it is left out of every estimate and used only for baselines):

 eb        Eurobarometer, country x wave (data/processed/eb_panel.csv): trust in government, parliament, parties; satisfaction with democracy (% of respondents)
 ess       European Social Survey, country x round, weighted (pspwght) means of respondents (data/processed/ess_respondents_slim.csv): trust in politicians, parliament,
           parties, the legal system and the European Parliament (0-10); satisfaction with democracy, government and the economy (0-10); interest in politics,
           voted at the last election, close to a party, extreme left-right placement (% of respondents); spread of left-right placement (SD)
 vdem      V-Dem v16, country x year: indices x 100 (liberal and electoral democracy, clean elections, freedom of expression, judicial and legislative constraints on
           the executive, civil society participation, rule of law, physical violence, political corruption, polarization of society)
 election  change between consecutive parliamentary elections (2001 on) in: radical, far-right, far-left and populist vote (PopuList x ParlGov), incumbent parties' vote
           (ParlGov cabinets), turnout (non-compulsory voting, PPEG) and the effective number of parties (PPEG)

Columns of outcomes_long.csv: family, outcome, iso3, time_key (the fixed-effect group: wave, round, year or period), year, value.
Run: PYTHONPATH=src .venv/bin/python src/build_outcome_panels.py
"""
from pathlib import Path
from zipfile import ZipFile
import numpy as np, pandas as pd
from eurostat_util import ISO, EU27
import build_s1_dataset as b1

ROOT = Path(__file__).resolve().parents[1]; RAW, PROC = ROOT / "data/raw", ROOT / "data/processed"
long, meta = [], []


def add(family, outcome, label, unit, good_if_up, source, df):
    """df: iso3, time_key, year, value."""
    d = df.dropna(subset=["value"]).assign(family=family, outcome=outcome)
    d = d[d.iso3.isin(EU27)]
    long.append(d[["family", "outcome", "iso3", "time_key", "year", "value"]])
    meta.append({"family": family, "outcome": outcome, "label": label, "unit": unit, "good_if_up": good_if_up, "source": source, "n": len(d), "countries": d.iso3.nunique()})


# ---- Eurobarometer ----------------------------------------------------------------------------------------------------------------------
eb = pd.read_csv(PROC / "eb_panel.csv", parse_dates=["fieldwork_median"])
eb["iso3"] = eb.country.map(ISO); eb = eb.dropna(subset=["iso3"]); eb["year"] = eb.fieldwork_median.dt.year; eb["time_key"] = "eb" + eb.eb.astype(str)
for col, o, lab in [("trust_gov_pct", "eb_trust_government", "Trust in national government"), ("trust_parl_pct", "eb_trust_parliament", "Trust in national parliament"),
                    ("trust_parties_pct", "eb_trust_parties", "Trust in political parties"), ("swd_pct", "eb_satisfied_democracy", "Satisfied with democracy")]:
    add("eb", o, lab, "% of respondents", True, "Eurobarometer 2001-2026 (GESIS)", eb.assign(value=eb[col])[["iso3", "time_key", "year", "value"]])

# ---- ESS --------------------------------------------------------------------------------------------------------------------------------
e = pd.read_csv(PROC / "ess_respondents_slim.csv", usecols=["essround", "iso3", "pspwght", "lrscale", "polintr", "stfdem", "stfeco", "stfgov", "trstep", "trstlgl", "trstplt", "trstprl", "trstprt", "voted", "clsprty", "interview_date"])
e["date"] = pd.to_datetime(e.interview_date.where(e.interview_date.str[:4].astype(int, errors="ignore") < "2026"), errors="coerce")
e["interested"] = (e.polintr <= 2).astype(float).where(e.polintr.notna()); e["close_party"] = (e.clsprty == 1).astype(float).where(e.clsprty.notna())
e["extreme"] = ((e.lrscale <= 1) | (e.lrscale >= 9)).astype(float).where(e.lrscale.notna())
rows = []
for (r, iso), g in e.groupby(["essround", "iso3"]):
    yr = int(g.date.dropna().dt.year.median()) if g.date.notna().any() else np.nan
    row = {"essround": r, "iso3": iso, "year": yr}
    for c in ["trstplt", "trstprl", "trstprt", "trstlgl", "trstep", "stfdem", "stfgov", "stfeco"]:
        m = g[c].notna(); row[c] = np.average(g.loc[m, c], weights=g.loc[m, "pspwght"]) if m.sum() >= 300 else np.nan
    for c in ["interested", "voted", "close_party", "extreme"]:
        m = g[c].notna(); row[c] = 100 * np.average(g.loc[m, c], weights=g.loc[m, "pspwght"]) if m.sum() >= 300 else np.nan
    m = g.lrscale.notna(); mu = np.average(g.loc[m, "lrscale"], weights=g.loc[m, "pspwght"]) if m.sum() >= 300 else np.nan
    row["lr_sd"] = np.sqrt(np.average((g.loc[m, "lrscale"] - mu) ** 2, weights=g.loc[m, "pspwght"])) if m.sum() >= 300 else np.nan
    rows.append(row)
es = pd.DataFrame(rows); es["time_key"] = "ess" + es.essround.astype(str)
ESS_ITEMS = [("trstplt", "ess_trust_politicians", "Trust in politicians (0-10)", "points 0-10", True), ("trstprl", "ess_trust_parliament", "Trust in parliament (0-10)", "points 0-10", True),
             ("trstprt", "ess_trust_parties", "Trust in political parties (0-10)", "points 0-10", True), ("trstlgl", "ess_trust_legal", "Trust in the legal system (0-10)", "points 0-10", True),
             ("trstep", "ess_trust_ep", "Trust in the European Parliament (0-10)", "points 0-10", True), ("stfdem", "ess_satisfied_democracy", "Satisfaction with democracy (0-10)", "points 0-10", True),
             ("stfgov", "ess_satisfied_government", "Satisfaction with the government (0-10)", "points 0-10", True), ("stfeco", "ess_satisfied_economy", "Satisfaction with the economy (0-10)", "points 0-10", True),
             ("interested", "ess_political_interest", "Interested in politics", "% of respondents", True), ("voted", "ess_voted", "Voted in the last national election", "% of eligible", True),
             ("close_party", "ess_close_to_party", "Feels close to a party", "% of respondents", True), ("extreme", "ess_extreme_placement", "Places themselves at the left or right extreme", "% of respondents", False),
             ("lr_sd", "ess_lr_spread", "Spread of left-right placement (SD)", "points 0-10", False)]
for c, o, lab, unit, good in ESS_ITEMS:
    add("ess", o, lab, unit, good, "European Social Survey rounds 1-11", es.assign(value=es[c])[["iso3", "time_key", "year", "value"]])

# ---- V-Dem ------------------------------------------------------------------------------------------------------------------------------
VD = [("v2x_libdem", "vdem_liberal_democracy", "Liberal democracy index", True), ("v2x_polyarchy", "vdem_electoral_democracy", "Electoral democracy index", True),
      ("v2xel_frefair", "vdem_clean_elections", "Clean elections index", True), ("v2x_freexp_altinf", "vdem_free_expression", "Freedom of expression and alternative sources", True),
      ("v2x_jucon", "vdem_judicial_constraints", "Judicial constraints on the executive", True), ("v2xlg_legcon", "vdem_legislative_constraints", "Legislative constraints on the executive", True),
      ("v2x_cspart", "vdem_civil_society", "Civil society participation", True), ("v2x_rule", "vdem_rule_of_law", "Rule of law index", True),
      ("v2x_clphy", "vdem_physical_integrity", "Freedom from political violence", True), ("v2x_corr", "vdem_corruption", "Political corruption index", False),
      ("v2cacamps", "vdem_polarization", "Polarization of society (0-4)", False)]
v = pd.read_csv(ZipFile(RAW / "V-Dem-CY-FullOthers-v16_csv.zip").open("V-Dem-CY-Full+Others-v16.csv"), usecols=["country_text_id", "year"] + [c for c, *_ in VD], low_memory=False)
v = v[v.country_text_id.isin(EU27) & (v.year >= 2000)].rename(columns={"country_text_id": "iso3"}); v["time_key"] = "y" + v.year.astype(str)
for c, o, lab, good in VD:
    scale = 1 if c == "v2cacamps" else 100
    add("vdem", o, lab, "points 0-100" if scale == 100 else "points 0-4", good, "V-Dem v16 (expert-coded, country-year)", v.assign(value=v[c] * scale)[["iso3", "time_key", "year", "value"]])

# ---- elections: changes between consecutive elections -------------------------------------------------------------------------------------
rp = pd.read_csv(PROC / "radical_vote_panel.csv", parse_dates=["election_date"])
et = b1.election_table().rename(columns={"iso3c": "iso3", "edate": "election_date"})
rp = rp.merge(et[["iso3", "election_date", "turnout_pct", "effective_parties", "compulsory_voting"]], on=["iso3", "election_date"], how="left")
for i in rp.index[rp.effective_parties.isna()]:
    near = et[(et.iso3 == rp.at[i, "iso3"]) & ((et.election_date - rp.at[i, "election_date"]).abs() <= pd.Timedelta(days=5))]
    if len(near):
        rp.loc[i, ["turnout_pct", "effective_parties", "compulsory_voting"]] = near.iloc[0][["turnout_pct", "effective_parties", "compulsory_voting"]].to_numpy()
# incumbent parties' vote
cab = pd.read_csv(RAW / "parlgov_2024/view_cabinet.tab", sep="\t", quotechar='"'); cab = cab[cab.country_name_short.isin(EU27)]
cab["start_date"] = pd.to_datetime(cab.start_date)
el = pd.read_csv(RAW / "parlgov_2024/view_election.tab", sep="\t", quotechar='"'); el = el[(el.election_type == "parliament") & el.country_name_short.isin(EU27)]
el["election_date"] = pd.to_datetime(el.election_date)
share = el.set_index(["country_name_short", "election_date", "party_id"]).vote_share
inc = {}
for iso, g in rp.groupby("iso3"):
    g = g.sort_values("election_date").reset_index(drop=True)
    for i in range(1, len(g)):
        a, b = g.election_date[i - 1], g.election_date[i]
        c = cab[(cab.country_name_short == iso) & (cab.start_date < b) & (cab.caretaker == 0)]
        if c.empty:
            continue
        c = c[c.start_date == c.start_date.max()]; S = c[c.cabinet_party == 1].party_id.unique()
        try:
            va = sum(share.get((iso, a, p), 0.0) for p in S); vb = sum(share.get((iso, b, p), 0.0) for p in S)
            appears = all(((iso, b, p) in share.index) or share.get((iso, a, p), 0.0) < 2 for p in S)     # drop pairs where a sizeable incumbent party vanishes (merger/rename)
        except Exception:
            continue
        inc[(iso, b)] = (vb - va) if appears else np.nan
pairs = []
for iso, g in rp.groupby("iso3"):
    g = g.sort_values("election_date").reset_index(drop=True)
    for i in range(1, len(g)):
        a, b = g.election_date[i - 1], g.election_date[i]
        if a < pd.Timestamp("2001-01-01"):
            continue
        comp = bool(g.compulsory_voting[i] or g.compulsory_voting[i - 1]) if pd.notna(g.compulsory_voting[i]) and pd.notna(g.compulsory_voting[i - 1]) else False
        pairs.append({"iso3": iso, "prev_year": a.year, "year": b.year, "years_between": (b - a).days / 365.25,
                      "d_radical": g.radical_pct[i] - g.radical_pct[i - 1], "d_farright": g.farright_pct[i] - g.farright_pct[i - 1], "d_farleft": g.farleft_pct[i] - g.farleft_pct[i - 1],
                      "d_populist": g.populist_pct[i] - g.populist_pct[i - 1], "d_incumbent": inc.get((iso, b), np.nan),
                      "d_enp": g.effective_parties[i] - g.effective_parties[i - 1], "d_turnout": np.nan if comp else g.turnout_pct[i] - g.turnout_pct[i - 1]})
P = pd.DataFrame(pairs); P["time_key"] = pd.cut(P.year, [2000, 2007, 2011, 2015, 2020, 2100], labels=["2001-07", "2008-11", "2012-15", "2016-20", "2021+"]).astype(str)
P.round(3).to_csv(PROC / "election_pairs.csv", index=False)
ELE = [("d_radical", "el_radical_vote", "Radical vote (far right + far left)", "points of vote", False), ("d_farright", "el_far_right_vote", "Far-right vote", "points of vote", False),
       ("d_farleft", "el_far_left_vote", "Far-left vote", "points of vote", False), ("d_populist", "el_populist_vote", "Populist vote", "points of vote", False),
       ("d_incumbent", "el_incumbent_vote", "Vote of the parties in government", "points of vote", True), ("d_turnout", "el_turnout", "Turnout", "points", True),
       ("d_enp", "el_party_fragmentation", "Effective number of parties", "parties", False)]
for c, o, lab, unit, good in ELE:
    add("election", o, lab + ", change at the next election", unit, good, "ParlGov, PopuList 4.0, PPEG; change between consecutive elections", P.assign(value=P[c])[["iso3", "time_key", "year", "value"]])

L = pd.concat(long); M = pd.DataFrame(meta)
L.round(4).to_csv(PROC / "outcomes_long.csv", index=False); M.to_csv(PROC / "outcomes_meta.csv", index=False)
print(M.to_string()); print(len(L), "rows")
