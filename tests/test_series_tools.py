import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from series_tools import despike, monthly_normals  # noqa: E402


def seasonal(years=(2002, 2021), level=100.0, swing=10.0):
    idx = pd.date_range(f"{years[0]}-01-01", f"{years[1]}-12-01", freq="MS")
    return pd.Series(level + swing * np.sin(2 * np.pi * (idx.month - 1) / 12), index=idx)


def test_isolated_drop_is_removed_and_seasonal_cycle_kept():
    x = seasonal()
    x.iloc[100] *= 0.5
    kept, dropped = despike(x)
    assert dropped == [x.index[100]]
    assert len(kept) == len(x) - 1


def test_lasting_fall_is_not_a_spike():
    x = seasonal()
    x.iloc[100:] -= 40
    _, dropped = despike(x)
    assert dropped == []


def test_normals_unbiased_when_early_winters_are_missing():
    # a reservoir falling steadily by 2 km² a year, with no winter months before 2012
    x = seasonal() + (2021 - seasonal().index.year) * 2.0
    x = x[~((x.index.year < 2012) & x.index.month.isin([12, 1, 2]))]
    g = pd.DataFrame({"date": x.index, "area_km2": x.values, "month": x.index.month})
    n = monthly_normals(g)
    truth = seasonal().groupby(seasonal().index.month).mean() + np.mean((2021 - np.arange(2002, 2022)) * 2.0)
    assert np.allclose(n.values, truth.values, atol=0.2)
    plain = g.groupby("month").area_km2.mean()
    assert abs(plain[1] - truth[1]) > 5   # a plain average would set January from recent, lower years
