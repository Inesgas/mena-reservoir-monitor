"""Do the reservoirs move with total water storage? Reservoir area anomalies against GRACE/GRACE-FO.

Country water-storage anomalies (km³, 2002-2024) come from the companion study (Hidden drought and the
water bill of the Middle East and North Africa, github.com/Inesgas/mena-drought-risk-mapping,
outputs/tables/country_storage_anomaly.csv). Reservoir area anomalies (area minus the reservoir's
2002-2021 average for that calendar month) are summed over a country's reservoirs in the months when
all of them were observed. Correlations are given month by month and for calendar-year means (years
with at least six such months), with and without a linear trend. The 90% confidence range of each annual correlation comes from
resampling the years (2,000 bootstrap draws), which keeps each year's twelve months together.

Output: outputs/tables/storage_check.csv
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
S = pd.read_csv(ROOT / "outputs" / "tables" / "area_series.csv", parse_dates=["date"])
G = pd.read_csv(ROOT / "data" / "country_storage_anomaly.csv", parse_dates=["month"])
S["anom_km2"] = S.area_km2 * S.anomaly_share / (1 + S.anomaly_share)


def boot_ci(a, b, n=2000, seed=1):
    rng = np.random.default_rng(seed); a, b = np.asarray(a), np.asarray(b); rs = []
    for _ in range(n):
        i = rng.integers(0, len(a), len(a))
        if np.std(a[i]) > 0 and np.std(b[i]) > 0:
            rs.append(np.corrcoef(a[i], b[i])[0, 1])
    return np.round(np.percentile(rs, [5, 95]), 2)


def detrend(x):
    t = np.arange(len(x)); return x - np.polyval(np.polyfit(t, x, 1), t)


rows = []
for c, s in S.groupby("country"):
    k = s.name.nunique()
    m = s.groupby("date").agg(res=("anom_km2", "sum"), n=("name", "size"))
    m = m[m.n == k].res
    g = G[G.country == c].set_index("month").km3
    j = pd.concat([m, g], axis=1, keys=["res", "tws"], sort=True).dropna().loc["2002":"2024"]
    if len(j) < 24:
        continue
    yr = j.groupby(j.index.year).agg(["mean", "size"])
    y = pd.DataFrame({"res": yr["res"]["mean"], "tws": yr["tws"]["mean"]})[yr["res"]["size"] >= 6]
    rows.append({"country": c, "reservoirs": k, "months": len(j), "monthly_r": round(j.res.corr(j.tws), 2),
                 "monthly_r_detrended": round(np.corrcoef(detrend(j.res.values), detrend(j.tws.values))[0, 1], 2),
                 "years": len(y), "annual_r": round(y.res.corr(y.tws), 2) if len(y) >= 5 else np.nan,
                 "annual_r_90pct_low": boot_ci(y.res, y.tws)[0] if len(y) >= 5 else np.nan,
                 "annual_r_90pct_high": boot_ci(y.res, y.tws)[1] if len(y) >= 5 else np.nan,
                 "annual_r_detrended": round(np.corrcoef(detrend(y.res.values), detrend(y.tws.values))[0, 1], 2) if len(y) >= 5 else np.nan})
out = pd.DataFrame(rows)
out.to_csv(ROOT / "outputs" / "tables" / "storage_check.csv", index=False)
print(out.to_string(index=False))
