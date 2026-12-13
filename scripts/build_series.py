"""One monthly area series per reservoir, and the first results.

A month is kept when at least 90% of the outline was observed. The Landsat record (JRC, to 2021)
and the Sentinel-2 record (from 2017) are joined by fitting, for each reservoir, a straight line
between them over the months both observed (2017-2021); the Sentinel-2 areas are mapped onto the
Landsat scale with it, so that 2022 onward continues the 2002-2021 record without a jump.

Outputs: outputs/tables/area_series.csv, outputs/tables/area_summary.csv,
outputs/tables/source_agreement.csv
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
(ROOT / "outputs" / "tables").mkdir(parents=True, exist_ok=True)
MIN_SEEN = 0.9

a = pd.read_csv(ROOT / "data" / "areas_monthly.csv", parse_dates=["date"])
a = a[a.seen_share >= MIN_SEEN]
res = pd.read_csv(ROOT / "data" / "reservoirs.csv").set_index("name")
series, agree = [], []
for name, g in a.groupby("name"):
    j = g[g.source == "JRC"].set_index("date").water_km2
    s = g[g.source == "Sentinel-2"].set_index("date").water_km2
    both = pd.concat([j, s], axis=1, keys=["jrc", "s2"]).dropna()
    if len(both) >= 12:
        b, c = np.polyfit(both.s2, both.jrc, 1)
        r = float(np.corrcoef(both.s2, both.jrc)[0, 1])
    else:
        b, c, r = 1.0, 0.0, np.nan
    agree.append({"name": name, "months_both": len(both), "correlation": round(r, 3), "slope": round(b, 3), "offset_km2": round(c, 2)})
    s_adj = (b * s + c).where(lambda x: x.index > pd.Timestamp("2021-12-01"))
    full = pd.concat([j, s_adj.dropna()]).sort_index()
    series.append(pd.DataFrame({"name": name, "country": res.country[name], "date": full.index, "area_km2": full.values,
                                "source": np.where(full.index <= pd.Timestamp("2021-12-01"), "Landsat (JRC)", "Sentinel-2")}))
S = pd.concat(series, ignore_index=True)
S["month"] = S.date.dt.month
clim = S[S.date.dt.year.between(2002, 2021)].groupby(["name", "month"]).area_km2.mean()
S["anomaly_share"] = S.area_km2 / pd.MultiIndex.from_arrays([S.name, S.month]).map(clim).to_numpy() - 1
S.round(3).to_csv(ROOT / "outputs" / "tables" / "area_series.csv", index=False)
pd.DataFrame(agree).to_csv(ROOT / "outputs" / "tables" / "source_agreement.csv", index=False)

rows = []
for name, g in S.groupby("name"):
    g = g.set_index("date").sort_index()
    yr = g.area_km2.groupby(g.index.year).mean()
    last12 = g[g.index > g.index.max() - pd.DateOffset(months=12)]
    rows.append({"name": name, "country": g.country.iloc[0], "mean_2002_2021_km2": round(g.loc[:"2021"].area_km2.mean(), 1),
                 "max_km2": round(g.area_km2.max(), 1), "min_km2": round(g.area_km2.min(), 1),
                 "lowest_year": int(yr.idxmin()), "last_12_months_km2": round(last12.area_km2.mean(), 1),
                 "last_12_vs_mean": round(last12.area_km2.mean() / g.loc[:"2021"].area_km2.mean() - 1, 3),
                 "latest_month": g.index.max().strftime("%Y-%m"), "months_kept": len(g)})
pd.DataFrame(rows).to_csv(ROOT / "outputs" / "tables" / "area_summary.csv", index=False)
print(pd.DataFrame(agree).to_string(index=False)); print(pd.DataFrame(rows).to_string(index=False))
