"""One monthly area series per reservoir, gap-corrected, and the first results.

Gap correction (after Zhao and Gao, 2018). In a month where part of the reservoir was not seen
(cloud, Landsat 7 stripe gaps, no scene), the pixels seen as water tell how far the water reached
that month in terms of the long-term water occurrence: the shoreline sits at a low percentile of the
occurrence of the water pixels. Unseen pixels whose occurrence is at or above that level are counted
as water. Pixels never or rarely water (occurrence under 5%) are never filled.

The percentile is chosen on the 2017-2021 overlap, where the same months were observed by Landsat
(JRC) and Sentinel-2: for partly seen Landsat months, the corrected area is compared with the
Sentinel-2 area of a well-observed month. The Landsat and Sentinel-2 records are then joined by a
straight line fitted per reservoir over months both observed well, so that 2022 onward continues
the 2002-2021 record without a jump.

Outputs: outputs/tables/area_series.csv, area_summary.csv, source_agreement.csv,
gap_correction_check.csv
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gap_correction import corrected_area  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TAB = ROOT / "outputs" / "tables"
TAB.mkdir(parents=True, exist_ok=True)
WELL_SEEN = 0.9      # a month counts as fully observed above this share
MIN_SEEN = 0.5       # below this, too little is seen for the correction to be trusted
PERCENTILES = [5, 10, 20, 30]

a = pd.read_csv(ROOT / "data" / "areas_monthly.csv", parse_dates=["date"])
res = pd.read_csv(ROOT / "data" / "reservoirs.csv").set_index("name")


for p in PERCENTILES:
    a[f"filled_{p}"] = [corrected_area(r.water_km2, r.hist_water, r.hist_unseen, p) for r in a.itertuples()]

# --- choose the percentile on the 2017-2021 overlap --------------------------------------------
both = a[a.source == "JRC"].merge(a[a.source == "Sentinel-2"], on=["name", "date"], suffixes=("_j", "_s"))
fit_rows = both[(both.seen_share_j >= WELL_SEEN) & (both.seen_share_s >= WELL_SEEN)]
lines = {}
for name, g in fit_rows.groupby("name"):
    if len(g) >= 12:
        lines[name] = np.polyfit(g.water_km2_s, g.water_km2_j, 1)
test = both[(both.seen_share_s >= 0.95) & both.seen_share_j.between(MIN_SEEN, WELL_SEEN, inclusive="left")
            & both.name.isin(lines)].copy()
test["ref"] = [np.polyval(lines[n], s) for n, s in zip(test.name, test.water_km2_s)]
check = []
for label, col in [("uncorrected", "water_km2_j")] + [(f"corrected, {p}th percentile", f"filled_{p}_j") for p in PERCENTILES]:
    err = (test[col] - test.ref) / test.ref
    check.append({"method": label, "months": len(test), "median_error_pct": round(100 * err.median(), 1),
                  "median_abs_error_pct": round(100 * err.abs().median(), 1),
                  "share_within_10pct": round((err.abs() <= 0.10).mean(), 3)})
check = pd.DataFrame(check)
best = min(PERCENTILES, key=lambda p: check.set_index("method").loc[f"corrected, {p}th percentile", "median_abs_error_pct"])
check["chosen"] = check.method == f"corrected, {best}th percentile"
check.to_csv(TAB / "gap_correction_check.csv", index=False)
a["area"] = a[f"filled_{best}"]
a = a[a.seen_share >= MIN_SEEN]

# --- join the two records ---------------------------------------------------------------------
series, agree = [], []
for name, g in a.groupby("name"):
    j = g[g.source == "JRC"].set_index("date").area
    s = g[g.source == "Sentinel-2"].set_index("date").area
    pair = pd.concat([j, s], axis=1, keys=["jrc", "s2"]).dropna()
    if len(pair) >= 12:
        b, c = np.polyfit(pair.s2, pair.jrc, 1)
        r = float(np.corrcoef(pair.s2, pair.jrc)[0, 1])
        mape = float(((b * pair.s2 + c - pair.jrc).abs() / pair.jrc).median())
    else:
        b, c, r, mape = 1.0, 0.0, np.nan, np.nan
    agree.append({"name": name, "months_both": len(pair), "correlation": round(r, 3), "slope": round(b, 3),
                  "offset_km2": round(c, 2), "median_abs_difference_pct": round(100 * mape, 1)})
    s_adj = (b * s + c).where(lambda x: x.index > pd.Timestamp("2021-12-01")).dropna()
    full = pd.concat([j, s_adj]).sort_index()
    series.append(pd.DataFrame({"name": name, "country": res.country[name], "date": full.index, "area_km2": full.values,
                                "source": np.where(full.index <= pd.Timestamp("2021-12-01"), "Landsat (JRC)", "Sentinel-2")}))
S = pd.concat(series, ignore_index=True)
S["month"] = S.date.dt.month
clim = S[S.date.dt.year.between(2002, 2021)].groupby(["name", "month"]).area_km2.mean()
S["anomaly_share"] = S.area_km2 / pd.MultiIndex.from_arrays([S.name, S.month]).map(clim).to_numpy() - 1
S.drop(columns="month").round(3).to_csv(TAB / "area_series.csv", index=False)
pd.DataFrame(agree).to_csv(TAB / "source_agreement.csv", index=False)

rows = []
for name, g in S.groupby("name", sort=False):
    g = g.set_index("date").sort_index()
    base = g.loc[:"2021"].area_km2
    yr = g.area_km2.groupby(g.index.year).mean()
    yr = yr[g.area_km2.groupby(g.index.year).size() >= 6]
    last12 = g[g.index > g.index.max() - pd.DateOffset(months=12)]
    rows.append({"name": name, "country": g.country.iloc[0], "mean_2002_2021_km2": round(base.mean(), 1),
                 "max_km2": round(g.area_km2.max(), 1), "min_km2": round(g.area_km2.min(), 1),
                 "min_month": g.area_km2.idxmin().strftime("%Y-%m"), "lowest_year": int(yr.idxmin()),
                 "last_12_months_km2": round(last12.area_km2.mean(), 1),
                 "last_12_vs_mean": round(last12.area_km2.mean() / base.mean() - 1, 3),
                 "latest_month": g.index.max().strftime("%Y-%m"), "latest_km2": round(g.area_km2.iloc[-1], 1),
                 "latest_anomaly": round(g.anomaly_share.iloc[-1], 3), "months_kept": len(g)})
pd.DataFrame(rows).to_csv(TAB / "area_summary.csv", index=False)
print(check.to_string(index=False)); print(pd.DataFrame(agree).to_string(index=False))
print(pd.DataFrame(rows).to_string(index=False))
