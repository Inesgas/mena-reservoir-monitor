"""Gap correction for partly observed reservoir months (after Zhao and Gao, 2018).

The pixels seen as water show how far the water reached in terms of the long-term water occurrence:
the shoreline lies at a low percentile of the occurrence of the water pixels. Unseen pixels at or
above that occurrence are counted as water; pixels under 5% occurrence are never filled.
Histograms are lists of [occurrence class, km²], classes 0-20 in steps of 5%.
"""
import json

import numpy as np


def _dense(h):
    out = np.zeros(21)
    for o, v in (json.loads(h) if isinstance(h, str) else h):
        out[int(o)] += v
    return out


def shoreline_class(hist_water, pct):
    w = _dense(hist_water)[1:]
    if w.sum() <= 0:
        return None
    return 1 + int(np.searchsorted(np.cumsum(w) / w.sum(), pct / 100))


def corrected_area(water_km2, hist_water, hist_unseen, pct):
    thr = shoreline_class(hist_water, pct)
    if thr is None:
        return water_km2
    return water_km2 + _dense(hist_unseen)[thr:].sum()
