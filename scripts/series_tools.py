"""Series tools for the reservoir record: spike screening and balanced monthly normals."""
import numpy as np
import pandas as pd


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
