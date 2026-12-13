"""Benchmark of water-detection methods against the Landsat record, 2017-2021.

For every reservoir and month from April 2017 to December 2021, water area inside the same outline
is measured four ways:

  Sentinel-2 MNDWI   median MNDWI of cloud-free pixels above zero (the method in use)
  Dynamic World      Google's deep-learning land-cover product on Sentinel-2 (Brown et al., 2022),
                     water where the month's mean water probability exceeds 0.5
  Sentinel-1 radar   C-band VV backscatter, month's median, water below -16 dB; radar sees through
                     cloud, so every month is observed
  Sentinel-1 + MNDWI the optical area where Sentinel-2 saw at least 90% of the outline, radar otherwise

Each is compared with the JRC Landsat area in months Landsat saw at least 90% of the outline.
Output: outputs/tables/method_check.csv (per reservoir and method) and method_check_months.csv
"""
import sys
import time
from pathlib import Path

import ee
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_inputs import connect  # noqa: E402
from extract_areas import outline  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def sums(water, seen, geom, scale):
    area = ee.Image.pixelArea().divide(1e6)
    img = ee.Image.cat([area.multiply(water.unmask(0)), area.multiply(seen.unmask(0)), area])
    return img.reduceRegion(ee.Reducer.sum().repeat(3), geom, scale, maxPixels=1e11, tileScale=4).get("sum")


def month_feature(geom, scale, m):
    s, e = m.strftime("%Y-%m-%d"), (m + pd.offsets.MonthBegin(1)).strftime("%Y-%m-%d")
    empty = ee.Image.constant(0).toFloat().updateMask(ee.Image(0))
    s2 = ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED").filterBounds(geom).filterDate(s, e)
    def clean(img):
        ok = img.select("SCL").remap([2, 4, 5, 6, 7], [1, 1, 1, 1, 1], 0)
        return img.normalizedDifference(["B3", "B11"]).updateMask(ok)
    mndwi = ee.Image(ee.Algorithms.If(s2.size().gt(0), s2.map(clean).median(), empty))
    dw = ee.ImageCollection("GOOGLE/DYNAMICWORLD/V1").filterBounds(geom).filterDate(s, e).select("water")
    dwp = ee.Image(ee.Algorithms.If(dw.size().gt(0), dw.mean(), empty))
    s1 = (ee.ImageCollection("COPERNICUS/S1_GRD").filterBounds(geom).filterDate(s, e)
          .filter(ee.Filter.eq("instrumentMode", "IW")).filter(ee.Filter.listContains("transmitterReceiverPolarisation", "VV"))
          .select("VV"))
    vv = ee.Image(ee.Algorithms.If(s1.size().gt(0), s1.median().focalMedian(30, "circle", "meters"), empty))
    return ee.Feature(None, {
        "date": s,
        "mndwi": sums(mndwi.gt(0), mndwi.mask().gt(0), geom, scale),
        "dynamic_world": sums(dwp.gt(0.5), dwp.mask().gt(0), geom, scale),
        "radar": sums(vv.lt(-16), vv.mask().gt(0), geom, scale)})


def main():
    connect()
    res = pd.read_csv(ROOT / "data" / "reservoirs.csv")
    months = pd.date_range("2017-04-01", "2021-12-01", freq="MS")
    rows = []
    for r in res.itertuples():
        geom = outline(r); scale = 60 if r.half_width_deg > 1 else 20
        for chunk in np.array_split(months, 10):
            fc = ee.FeatureCollection([month_feature(geom, scale, m) for m in chunk])
            for k in range(8):
                try:
                    feats = fc.getInfo()["features"]; break
                except ee.EEException as e:
                    if k == 7 or not any(w in str(e) for w in ("concurrent", "Too many", "429", "503", "timed out")):
                        raise
                    time.sleep(30 * (k + 1))
            for f in feats:
                p = f["properties"]
                for meth in ("mndwi", "dynamic_world", "radar"):
                    w, seen, tot = p[meth]
                    rows.append({"name": r.name, "date": p["date"], "method": meth, "water_km2": w,
                                 "seen_share": seen / tot if tot else 0.0})
        print(r.name, flush=True)
        pd.DataFrame(rows).to_csv(ROOT / "outputs" / "tables" / "method_check_months.csv", index=False)

    m = pd.DataFrame(rows); m["date"] = pd.to_datetime(m.date)
    a = pd.read_csv(ROOT / "data" / "areas_monthly.csv", parse_dates=["date"])
    j = a[(a.source == "JRC") & (a.seen_share >= 0.9)][["name", "date", "water_km2"]].rename(columns={"water_km2": "landsat"})
    w = m.pivot_table(index=["name", "date"], columns="method", values=["water_km2", "seen_share"])
    w.columns = [f"{v}_{k}" for k, v in w.columns]; w = w.reset_index()
    ok = lambda meth: w[f"{meth}_seen_share"] >= 0.9
    w["combined_water_km2"] = np.where(ok("mndwi"), w.mndwi_water_km2, w.radar_water_km2)
    w["combined_seen_share"] = np.where(ok("mndwi"), w.mndwi_seen_share, w.radar_seen_share)
    w = w.merge(j, on=["name", "date"])
    out = []
    for meth in ("mndwi", "dynamic_world", "radar", "combined"):
        for name, g in w.groupby("name"):
            usable = g[g[f"{meth}_seen_share"] >= 0.9]
            if len(usable) < 12:
                continue
            k = float((usable.landsat / usable[f"{meth}_water_km2"]).median())
            d = (k * usable[f"{meth}_water_km2"] - usable.landsat) / usable.landsat
            an = lambda s: s - s.groupby(usable.date.dt.month).transform("mean")
            out.append({"method": meth, "name": name, "months_usable": len(usable),
                        "share_of_months_usable": round(len(usable) / len(g), 3),
                        "median_abs_difference_pct": round(100 * d.abs().median(), 1),
                        "anomaly_r": round(float(np.corrcoef(an(usable[f"{meth}_water_km2"]), an(usable.landsat))[0, 1]), 3)})
    out = pd.DataFrame(out)
    out.to_csv(ROOT / "outputs" / "tables" / "method_check.csv", index=False)
    print(out.groupby("method")[["share_of_months_usable", "median_abs_difference_pct", "anomaly_r"]].median())


if __name__ == "__main__":
    main()
