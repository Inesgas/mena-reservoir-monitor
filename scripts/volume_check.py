"""Stored volume from area and level together, and what it says about the water bill.

Where an altimeter has followed a reservoir since 2002 (Jason series: Mosul, Tharthar, Lake Nasser),
area is fitted as a smooth function of level (a quadratic, after dropping months more than three
robust deviations from the fit), and volume change is its integral over level. The result barely
changes with a straight-line fit. For Iraq, the Mosul and Tharthar volumes are compared with the
country's GRACE storage (companion study, data/country_storage_anomaly.csv) over 2002-2024 and, on
twelve-month means, over the decline from the 2019-20 floods to 2023-24.

Outputs: outputs/tables/volume_series.csv, outputs/tables/volume_check.csv
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TAB = ROOT / "outputs" / "tables"
lv = pd.read_csv(ROOT / "data" / "altimetry_levels.csv", parse_dates=["date"])
S = pd.read_csv(TAB / "area_series.csv", parse_dates=["date"])
G = pd.read_csv(ROOT / "data" / "country_storage_anomaly.csv", parse_dates=["month"])


def volume(name, deg=2):
    h = lv[(lv.name == name) & (lv.mission == "Jason (10-day)")].set_index("date").level_m
    a = S[S.name == name].set_index("date").area_km2
    j = pd.concat([h, a], axis=1, keys=["h", "A"]).dropna()
    c = np.polyfit(j.h, j.A, deg)
    res = j.A - np.polyval(c, j.h)
    ok = res.abs() < 3 * 1.4826 * res.abs().median()
    c = np.polyfit(j.h[ok], j.A[ok], deg)
    r2 = 1 - ((j.A[ok] - np.polyval(c, j.h[ok])) ** 2).sum() / ((j.A[ok] - j.A[ok].mean()) ** 2).sum()
    v = pd.Series(np.polyval(np.polyint(c), h) / 1000, index=h.index)   # km² x m -> km³
    return (v - v.mean()).rename(name), float(r2)


series, fits = [], {}
for n in ("Mosul", "Tharthar", "Lake Nasser"):
    v, r2 = volume(n); fits[n] = r2
    series.append(v)
V = pd.concat(series, axis=1)
V.round(2).rename_axis("date").to_csv(TAB / "volume_series.csv")

rows = []
iq = V[["Mosul", "Tharthar"]].interpolate(limit=3).dropna()
g = G[G.country == "Iraq"].set_index("month").km3.rename("grace")
j = pd.concat([iq, g], axis=1).dropna().loc["2002":"2024"]
y = j.groupby(j.index.year).mean()
rows.append({"check": "Iraq, annual means 2002-2024: correlation of Mosul + Tharthar volume with GRACE storage",
             "value": round((y.Mosul + y.Tharthar).corr(y.grace), 2)})
# The GRACE country series keeps its seasonal cycle, so losses are measured on twelve-month running
# means of both records, from the high after the 2019-20 floods to the low of 2023-24.
idx = pd.date_range("2002-04-01", "2024-12-01", freq="MS")
r12 = (iq.Mosul + iq.Tharthar).reindex(idx).interpolate(limit=3).rolling(12, min_periods=10).mean()
g12 = g.reindex(idx).interpolate(limit=3).rolling(12, min_periods=10).mean()
rw, gw = r12.loc["2020-01":"2024-06"], g12.loc["2020-01":"2024-06"]
res_loss, grace_loss = rw.max() - rw.min(), gw.max() - gw.min()
# uncertainty of the reservoir loss: the area-level fit refitted on months drawn with replacement,
# and a straight-line fit in place of the quadratic
rng = np.random.default_rng(1); draws = []
for _ in range(500):
    vv = []
    for n in ("Mosul", "Tharthar"):
        h = lv[(lv.name == n) & (lv.mission == "Jason (10-day)")].set_index("date").level_m
        a = S[S.name == n].set_index("date").area_km2
        j2 = pd.concat([h, a], axis=1, keys=["h", "A"]).dropna()
        j2 = j2.iloc[rng.integers(0, len(j2), len(j2))]
        c = np.polyfit(j2.h, j2.A, 2)
        vv.append(pd.Series(np.polyval(np.polyint(c), h) / 1000, index=h.index))
    tot = pd.concat(vv, axis=1).interpolate(limit=3).dropna().sum(axis=1)
    t12 = tot.reindex(idx).interpolate(limit=3).rolling(12, min_periods=10).mean().loc["2020-01":"2024-06"]
    draws.append(t12.max() - t12.min())
lin = pd.concat([volume(n, 1)[0] for n in ("Mosul", "Tharthar")], axis=1).interpolate(limit=3).dropna().sum(axis=1)
l12 = lin.reindex(idx).interpolate(limit=3).rolling(12, min_periods=10).mean().loc["2020-01":"2024-06"]
lo, hi = np.percentile(draws, [5, 95])
for label, val in [("Mosul + Tharthar volume lost, 2020 high to 2023-24 low, 12-month means (km³)", res_loss),
                   ("  90% range from refitting the area-level relation, low (km³)", lo),
                   ("  90% range, high (km³)", hi),
                   ("  with a straight-line area-level fit (km³)", l12.max() - l12.min()),
                   ("Iraq GRACE storage lost over the same years, 12-month means (km³)", grace_loss),
                   ("Reservoir loss as a share of the GRACE loss", res_loss / grace_loss)]:
    rows.append({"check": label, "value": round(float(val), 2)})
for n, r2 in fits.items():
    rows.append({"check": f"{n}: share of area variance explained by level (R²)", "value": round(r2, 3)})
pd.DataFrame(rows).to_csv(TAB / "volume_check.csv", index=False)
print(pd.DataFrame(rows).to_string(index=False))
