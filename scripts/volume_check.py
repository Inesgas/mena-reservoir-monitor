"""Stored volume from area and level together, and what it says about the water bill.

Where an altimeter has followed a reservoir since 2002 (Jason series: Mosul, Tharthar, Lake Nasser),
area is fitted as a smooth function of level (a quadratic, after dropping months more than three
robust deviations from the fit), and volume change is its integral over level. The result barely
changes with a straight-line fit. For Iraq, the Mosul and Tharthar volumes are compared with the
country's GRACE storage (companion study, data/country_storage_anomaly.csv) over 2002-2024 and over
the drought that followed the 2019 floods.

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
w = j.loc["2019-01":"2023-12"]
res_loss = (w.Mosul + w.Tharthar).max() - (w.Mosul + w.Tharthar).min()
for label, val in [("Mosul + Tharthar volume lost, 2019 peak to 2023 low (km³)", res_loss),
                   ("of which Tharthar (km³)", w.Tharthar.max() - w.Tharthar.min()),
                   ("of which Mosul (km³)", w.Mosul.max() - w.Mosul.min()),
                   ("GRACE storage lost in Iraq over the same years (km³)", w.grace.max() - w.grace.min()),
                   ("Reservoir loss as a share of the GRACE loss", res_loss / (w.grace.max() - w.grace.min()))]:
    rows.append({"check": label, "value": round(float(val), 2)})
for n, r2 in fits.items():
    rows.append({"check": f"{n}: share of area variance explained by level (R²)", "value": round(r2, 3)})
pd.DataFrame(rows).to_csv(TAB / "volume_check.csv", index=False)
print(pd.DataFrame(rows).to_string(index=False))
