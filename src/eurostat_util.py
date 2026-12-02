"""Small helpers shared by the matrix scripts: decode a Eurostat JSON-stat file, the EU-27 country map."""
import itertools, json
import pandas as pd

ISO = {'AT': 'AUT', 'BE': 'BEL', 'BG': 'BGR', 'CY': 'CYP', 'CZ': 'CZE', 'DE': 'DEU', 'DK': 'DNK', 'EE': 'EST', 'EL': 'GRC', 'GR': 'GRC', 'ES': 'ESP', 'FI': 'FIN', 'FR': 'FRA',
       'HR': 'HRV', 'HU': 'HUN', 'IE': 'IRL', 'IT': 'ITA', 'LT': 'LTU', 'LU': 'LUX', 'LV': 'LVA', 'MT': 'MLT', 'NL': 'NLD', 'PL': 'POL', 'PT': 'PRT', 'RO': 'ROU',
       'SE': 'SWE', 'SI': 'SVN', 'SK': 'SVK'}
EU27 = sorted(set(ISO.values()))


def decode(path):
    d = json.load(open(path)); ids, sizes = d["id"], d["size"]
    cats = [list(d["dimension"][k]["category"]["index"]) for k in ids]
    rows = []
    for pos, combo in enumerate(itertools.product(*[range(s) for s in sizes])):
        v = d["value"].get(str(pos))
        if v is not None:
            rows.append({k: cats[i][combo[i]] for i, k in enumerate(ids)} | {"value": v})
    return pd.DataFrame(rows)
