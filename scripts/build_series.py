"""One monthly area series per reservoir, gap-corrected, and the first results.

Gap correction (after Zhao and Gao, 2018). In a month where part of the reservoir was not seen
(cloud, Landsat 7 stripe gaps, no scene), the pixels seen as water tell how far the water reached
that month in terms of the long-term water occurrence: the shoreline sits at a low percentile of the
occurrence of the water pixels. Unseen pixels whose occurrence is at or above that level are counted
as water. Pixels never or rarely water (occurrence under 5%) are never filled.

The percentile is chosen on the 2017-2021 overlap, where the same months were observed by Landsat
(JRC) and Sentinel-2: for partly seen Landsat months, the corrected area is compared with the
Sentinel-2 area of a well-observed month. Its out-of-sample error is measured by choosing the
percentile without the reservoir being tested, one reservoir at a time. The Landsat and Sentinel-2 records are then joined by a
single scale factor per reservoir, the median ratio of the two over months both observed well, so
that 2022 onward continues the 2002-2021 record without a jump. A ratio keeps the size of the
month-to-month changes; a fitted line would shrink them wherever the two records agree less closely.
A month is removed as a spike when, after the reservoir's usual seasonal cycle is taken out, it lies
more than 15% of the reservoir's typical area below both, or above both, of its neighbours (the
medians of the two months before and the two after). A large reservoir does not lose that much
water and regain it within weeks beyond its normal seasonal swing; such months are misclassified
scenes (haze, shadow, glint). At Merowe, drawn down each summer and refilled by the Nile flood
within weeks, fast changes are real, so only months under half or over twice both neighbours are
removed there. The latest month cannot be tested
this way and is provisional. Merowe (filled 2008-09) and Beni Haroun (filled 2003-2011) are kept from their first full year.

Outputs: outputs/tables/area_series.csv, area_summary.csv, source_agreement.csv,
gap_correction_check.csv, spikes_removed.csv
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
PERCENTILES = [2, 5, 10, 20]

a = pd.read_csv(ROOT / "data" / "areas_monthly.csv", parse_dates=["date"])
res = pd.read_csv(ROOT / "data" / "reservoirs.csv").set_index("name")


for p in PERCENTILES:
    a[f"filled_{p}"] = [corrected_area(r.water_km2, r.hist_water, r.hist_unseen, p) for r in a.itertuples()]

# --- choose the percentile on the 2017-2021 overlap --------------------------------------------
# Reference: Sentinel-2 area of a month it saw almost entirely, on the Landsat scale (median ratio
# over months both saw well, as used to join the records). Test: Landsat months seen only in part.
both = a[a.source == "JRC"].merge(a[a.source == "Sentinel-2"], on=["name", "date"], suffixes=("_j", "_s"))
fit_rows = both[(both.seen_share_j >= WELL_SEEN) & (both.seen_share_s >= WELL_SEEN)]
ratio = {n: float((g.water_km2_j / g.water_km2_s).median()) for n, g in fit_rows.groupby("name") if len(g) >= 12}
test = both[(both.seen_share_s >= 0.95) & both.seen_share_j.between(MIN_SEEN, WELL_SEEN, inclusive="left")
            & both.name.isin(ratio)].copy()
test["ref"] = [ratio[n] * s for n, s in zip(test.name, test.water_km2_s)]
err = {"uncorrected": (test.water_km2_j - test.ref) / test.ref}
for p in PERCENTILES:
    err[p] = (test[f"filled_{p}_j"] - test.ref) / test.ref
# out of sample: for each reservoir, the percentile is chosen on the other reservoirs only
loro = []
for name in test.name.unique():
    rest = test.name != name
    pick = min(PERCENTILES, key=lambda p: err[p][rest].abs().median())
    loro.append(err[pick][~rest])
err["chosen without the reservoir tested"] = pd.concat(loro)
check = pd.DataFrame([{"method": k if isinstance(k, str) else f"corrected, percentile {k}", "months": len(e),
                       "reservoirs": test.name.nunique(), "median_error_pct": round(100 * e.median(), 1),
                       "median_abs_error_pct": round(100 * e.abs().median(), 1),
                       "share_within_10pct": round((e.abs() <= 0.10).mean(), 3)} for k, e in err.items()])
best = min(PERCENTILES, key=lambda p: err[p].abs().median())
check["used"] = check.method == f"corrected, percentile {best}"
check.to_csv(TAB / "gap_correction_check.csv", index=False)
a["area"] = a[f"filled_{best}"]
a = a[a.seen_share >= MIN_SEEN]

def despike(x, limit=0.15, on=True):
    """Drop isolated months far outside both neighbours, measured on departures from the
    reservoir's own seasonal cycle; returns the kept series and the dropped dates."""
    x = x.sort_index()
    if not on:   # reservoirs with fast real swings: only gross failures (under half, or over twice,
        v = x.to_numpy(); bad = []   # both neighbours) are removed
        for i in range(2, len(v) - 1):
            before, after = np.median(v[i - 2:i]), np.median(v[i + 1:i + 3])
            if v[i] < 0.5 * min(before, after) or v[i] > 2 * max(before, after):
                bad.append(x.index[i])
        return x.drop(bad), bad
    clim = x.groupby(x.index.month).median()
    a = (x - clim.reindex(x.index.month).to_numpy()).to_numpy()
    tol = limit * x.median(); bad = []
    for i in range(2, len(a) - 1):
        before, after = np.median(a[i - 2:i]), np.median(a[i + 1:i + 3])
        if a[i] < min(before, after) - tol or a[i] > max(before, after) + tol:
            bad.append(x.index[i])
    return x.drop(bad), bad


# --- join the two records ---------------------------------------------------------------------
series, agree, spikes = [], [], []
for name, g in a.groupby("name"):
    on = res.spike_filter[name] == "yes"
    j, bj = despike(g[g.source == "JRC"].set_index("date").area, on=on)
    s, bs = despike(g[g.source == "Sentinel-2"].set_index("date").area, on=on)
    spikes += [{"name": name, "source": "JRC", "date": d.strftime("%Y-%m")} for d in bj]
    spikes += [{"name": name, "source": "Sentinel-2", "date": d.strftime("%Y-%m")} for d in bs]
    pair = pd.concat([j, s], axis=1, keys=["jrc", "s2"], sort=True).dropna()
    if len(pair) >= 12:
        k = float((pair.jrc / pair.s2).median())
        r = float(np.corrcoef(pair.s2, pair.jrc)[0, 1])
        diff = float(((k * pair.s2 - pair.jrc).abs() / pair.jrc).median())
    else:
        k, r, diff = 1.0, np.nan, np.nan
    agree.append({"name": name, "months_both": len(pair), "correlation": round(r, 3), "scale_factor": round(k, 3),
                  "median_abs_difference_pct": round(100 * diff, 1)})
    s_adj = (k * s).where(lambda x: x.index > pd.Timestamp("2021-12-01")).dropna()
    full = pd.concat([j, s_adj]).sort_index()
    full = full[full.index.year >= res.operating_from[name]]
    series.append(pd.DataFrame({"name": name, "country": res.country[name], "date": full.index, "area_km2": full.values,
                                "source": np.where(full.index <= pd.Timestamp("2021-12-01"), "Landsat (JRC)", "Sentinel-2")}))
S = pd.concat(series, ignore_index=True)
S["month"] = S.date.dt.month
def monthly_normals(g):
    """Normal area for each calendar month, 2002-2021, from an additive year + month fit.

    Cloudy winter months are missing more often in the early years than summer months. A plain
    average by calendar month would then set winter normals mostly from recent years and summer
    normals from all years. Fitting a level for every year and a seasonal offset for every month
    together, and taking the normal as the average year's level plus the month's offset, removes
    that imbalance."""
    b = g[g.date.dt.year.between(2002, 2021)]
    yr, mo, x = b.date.dt.year.to_numpy(), b.month.to_numpy(), b.area_km2.to_numpy()
    ye = pd.Series(x).groupby(yr).mean(); me = pd.Series(0.0, index=range(1, 13))
    for _ in range(100):
        me = pd.Series(x - ye.reindex(yr).to_numpy()).groupby(mo).mean().reindex(range(1, 13)).fillna(0.0)
        ye = pd.Series(x - me.reindex(mo).to_numpy()).groupby(yr).mean()
    return ye.mean() + me


norms = {n: monthly_normals(g) for n, g in S.groupby("name")}
S["normal_km2"] = [norms[n][m] for n, m in zip(S.name, S.month)]
S["anomaly_share"] = S.area_km2 / S.normal_km2 - 1
S.drop(columns="month").round({"area_km2": 2, "normal_km2": 2, "anomaly_share": 3}).to_csv(TAB / "area_series.csv", index=False)
pd.DataFrame(agree).to_csv(TAB / "source_agreement.csv", index=False)
pd.DataFrame(spikes, columns=["name", "source", "date"]).to_csv(TAB / "spikes_removed.csv", index=False)

rows = []
for name, g in S.groupby("name", sort=False):
    g = g.set_index("date").sort_index()
    base = g.loc[:"2021"].area_km2
    yr = g.area_km2.groupby(g.index.year).mean()
    yr = yr[g.area_km2.groupby(g.index.year).size() >= 6]
    last12 = g[g.index > g.index.max() - pd.DateOffset(months=12)]
    rows.append({"name": name, "country": g.country.iloc[0], "baseline_from": int(g.index.year.min()), "mean_2002_2021_km2": round(base.mean(), 1),
                 "max_km2": round(g.area_km2.max(), 1), "min_km2": round(g.area_km2.min(), 1),
                 "min_month": g.area_km2.idxmin().strftime("%Y-%m"), "lowest_year": int(yr.idxmin()),
                 "last_12_months_km2": round(last12.area_km2.mean(), 1),
                 "last_12_vs_mean": round(last12.area_km2.mean() / base.mean() - 1, 3),
                 "latest_month": g.index.max().strftime("%Y-%m"), "latest_km2": round(g.area_km2.iloc[-1], 1),
                 "latest_anomaly": round(g.anomaly_share.iloc[-1], 3), "months_kept": len(g)})
pd.DataFrame(rows).to_csv(TAB / "area_summary.csv", index=False)
print(check.to_string(index=False)); print(pd.DataFrame(agree).to_string(index=False))
print(pd.DataFrame(rows).to_string(index=False))
