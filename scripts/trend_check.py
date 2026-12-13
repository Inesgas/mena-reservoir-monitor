"""Is any reservoir shrinking over the long run, beyond its wet and dry years?

For each reservoir, the yearly mean anomaly (area against the normal for each month, averaged over
years with at least six months observed) is tested for a monotonic trend over the complete years of
the record, 2002 (or the first full operating year) to 2025. The slope is the Theil-Sen estimate with
its 90% confidence range, in percentage points of the normal area per decade, and the test is
Kendall's tau. Wet and dry years come in runs, which makes a plain test too confident, so the p-value
is also given after the Yue and Wang (2004) correction: the effective number of years is reduced by
the lag-1 autocorrelation of the detrended series. Twenty-odd years of a record driven by multi-year droughts is short: a trend here
says how the period went, not where the reservoir is heading.

Output: outputs/tables/trend_check.csv
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
S = pd.read_csv(ROOT / "outputs" / "tables" / "area_series.csv", parse_dates=["date"])
S = S[S.date.dt.year <= 2025]
rows = []
for name, g in S.groupby("name", sort=False):
    y = g.groupby(g.date.dt.year).anomaly_share.agg(["mean", "size"])
    y = y[y["size"] >= 6]["mean"] * 100
    slope, _, lo, hi = stats.theilslopes(y.values, y.index.values, alpha=0.90)
    tau, p = stats.kendalltau(y.index.values, y.values)
    resid = y.values - (slope * y.index.values + np.median(y.values - slope * y.index.values))
    r1 = float(pd.Series(resid).autocorr(1)) if len(y) > 3 else 0.0
    n = len(y); n_eff = n * (1 - r1) / (1 + r1) if r1 > 0 else n
    z = stats.norm.isf(p / 2) * np.sqrt(n_eff / n)
    p_adj = 2 * stats.norm.sf(abs(z))
    rows.append({"name": name, "country": g.country.iloc[0], "first_year": int(y.index.min()), "years": len(y),
                 "slope_pct_per_decade": round(10 * slope, 1), "slope_90pct_low": round(10 * lo, 1),
                 "slope_90pct_high": round(10 * hi, 1), "kendall_tau": round(tau, 2), "p_value": round(p, 3),
                 "lag1_autocorrelation": round(r1, 2), "p_value_corrected": round(p_adj, 3)})
out = pd.DataFrame(rows).sort_values("slope_pct_per_decade")
out.to_csv(ROOT / "outputs" / "tables" / "trend_check.csv", index=False)
print(out.to_string(index=False))
