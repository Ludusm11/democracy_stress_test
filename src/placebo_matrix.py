"""Placebo check for the matrix (src/build_matrix.py): give every country another country's input history, re-run all cells, count how many look clear.
A valid test should flag about none. Run: .venv/bin/python src/placebo_matrix.py"""
import sys; sys.path.insert(0,"src")
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
import build_matrix as bm
PROC=bm.PROC
inp=pd.read_csv(PROC/"country_year_inputs.csv"); L=pd.read_csv(PROC/"outcomes_long.csv"); M=pd.read_csv(PROC/"outcomes_meta.csv")
pairs=pd.read_csv(PROC/"election_pairs.csv")[["iso3","year","prev_year","years_between"]].drop_duplicates(["iso3","year"])
def build(seed):
    rng=np.random.default_rng(seed); isos=sorted(inp.iso3.unique()); perm=dict(zip(isos,rng.permutation(isos)))   # each country gets another country's input history
    ip=inp.copy(); ip["iso3"]=ip.iso3.map(perm); ix=ip.set_index(["iso3","year"]); Lx=L[L.iso3!="FRA"]; tasks=[]
    for o,fam in M[["outcome","family"]].itertuples(index=False):
        d0=Lx[Lx.outcome==o].copy()
        if fam=="election": d0=d0.merge(pairs,on=["iso3","year"],how="left")
        for x in bm.INPUTS:
            d=d0.copy(); cb=ix["unemp" if x!="unemp" else "gdp_growth"]
            if fam=="election":
                mi=lambda col: pd.MultiIndex.from_arrays([d.iso3,d[col]])
                d["x"]=ix[x].reindex(mi("year")).to_numpy()-ix[x].reindex(mi("prev_year")).to_numpy(); d["x_lead"]=np.nan; d["ctrl"]=cb.reindex(mi("year")).to_numpy()-cb.reindex(mi("prev_year")).to_numpy()
            else:
                d["x"]=ix[x].reindex(pd.MultiIndex.from_arrays([d.iso3,d.year])).to_numpy(); d["x_lead"]=ix[x].reindex(pd.MultiIndex.from_arrays([d.iso3,d.year+1])).to_numpy(); d["ctrl"]=cb.reindex(pd.MultiIndex.from_arrays([d.iso3,d.year])).to_numpy(); d["years_between"]=np.nan
            tasks.append((o,fam,x,d[["iso3","time_key","year","value","x","x_lead","ctrl","years_between"]].dropna(subset=["value","x"])))
    return tasks
if __name__=="__main__":
    res=[]
    with ProcessPoolExecutor() as ex:
        for seed in range(3):
            rows=[r for r in ex.map(bm.one_cell,build(seed),chunksize=8) if r]; R=pd.DataFrame(rows); R["q"]=bm.bh(R.p.to_numpy())
            res.append((seed,len(R),(R.p<0.10).mean(),(R.q<=0.10).sum()))
    for r in res: print(f"permutation {r[0]}: {r[1]} cells, share with p<0.10 = {r[2]:.3f} (expect ~0.10), cells with q<=0.10 = {r[3]} (expect ~0)")
