"""Independent check of the area record against satellite water levels (radar altimetry).

Water levels come from NASA/USDA G-REALM (Birkett et al.): Jason-series 10-day products (2002 to
now) for Lake Nasser, Tharthar, Mosul and Karkheh, Envisat 35-day products (2002-2010) and
Sentinel-3A/B 27-day products (2016 or 2018 to now) for others, averaged by month
(data/altimetry_levels.csv). Level and area of a reservoir are tied by its shape, so they should
rise and fall together: the check is the rank correlation (Spearman) of monthly area and level,
by reservoir, altimeter, and source of the area (Landsat to 2021, Sentinel-2 from 2022). For the
Landsat months it is also computed for the seen area alone, before the gap correction.

Output: outputs/tables/altimetry_check.csv
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

lv = pd.read_csv(ROOT / "data" / "altimetry_levels.csv", parse_dates=["date"])
S = pd.read_csv(ROOT / "outputs" / "tables" / "area_series.csv", parse_dates=["date"])
raw = pd.read_csv(ROOT / "data" / "areas_monthly.csv", parse_dates=["date"])
raw = raw[(raw.source == "JRC") & (raw.seen_share >= 0.5)][["name", "date", "water_km2"]]


def spearman(a, b):
    return float(pd.Series(a).rank().corr(pd.Series(b).rank()))


rows = []
for (name, mission), g in lv.groupby(["name", "mission"]):
    j = g.merge(S[S.name == name][["date", "area_km2", "source"]], on="date")
    for src, h in [("all", j)] + list(j.groupby("source")):
        if len(h) < 12:
            continue
        row = {"name": name, "altimeter": mission, "area_source": src, "months": len(h),
               "spearman_r": round(spearman(h.level_m, h.area_km2), 3)}
        if src == "Landsat (JRC)":
            u = g.merge(raw[raw.name == name], on="date")
            u = u[u.date.isin(h.date)]
            row["spearman_r_before_gap_correction"] = round(spearman(u.level_m, u.water_km2), 3)
        rows.append(row)
out = pd.DataFrame(rows)
out.to_csv(ROOT / "outputs" / "tables" / "altimetry_check.csv", index=False)
print(out.to_string(index=False))
