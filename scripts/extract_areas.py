"""Monthly water-surface area of the region's major reservoirs, 2002 to the latest month.

Each reservoir's outline is taken from the JRC Global Surface Water occurrence layer (Pekel et al.,
2016): pixels that were water in at least 5% of observations, vectorised at 90 m, keeping the water
body that contains the reservoir's reference point, then widened by 500 m so that high stands are
not cut off. Inside that outline, water area is counted month by month from two records:

  JRC Monthly Water History (Landsat), 2002-2021: water and no-data pixels at 30 m
  Sentinel-2 surface reflectance, 2017 onwards: cloud, shadow and snow masked with the scene
  classification; water where MNDWI (green vs. SWIR-1) is above zero; at 20 m

Each month also records the share of the outline actually observed, so that partly cloudy or partly
missing months can be screened later (scripts/build_series.py). Output: data/areas_monthly.csv
"""
import sys
import time
from pathlib import Path

import ee
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_inputs import connect  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def outline(r):
    pt = ee.Geometry.Point([r.lon, r.lat])
    box = ee.Geometry.Rectangle([r.lon - r.half_width_deg, r.lat - r.half_width_deg,
                                 r.lon + r.half_width_deg, r.lat + r.half_width_deg])
    occ = ee.Image("JRC/GSW1_4/GlobalSurfaceWater").select("occurrence")
    vec = occ.gte(5).selfMask().reduceToVectors(geometry=box, scale=90, geometryType="polygon",
                                                 eightConnected=True, maxPixels=1e10, bestEffort=True)
    body = vec.filterBounds(pt.buffer(3000)).union(100).geometry()
    # computed once and held as a fixed polygon, so the monthly sums do not rebuild it
    return ee.Geometry(body.buffer(500, 100).simplify(30).getInfo())


def fetch(fc, tries=6):
    """Rows of a feature collection, waiting and retrying while Earth Engine is busy."""
    for k in range(tries):
        try:
            return [f["properties"] for f in fc.getInfo()["features"]]
        except ee.EEException as e:
            if k == tries - 1 or not any(w in str(e) for w in ("concurrent", "Too many", "timed out", "429", "503")):
                raise
            time.sleep(20 * (k + 1))


def jrc_months(geom, scale, start, end):
    col = ee.ImageCollection("JRC/GSW1_4/MonthlyHistory").filterDate(start, end)
    def one(img):
        w = img.select("water")
        a = ee.Image.cat([w.eq(2).rename("water"), w.gte(1).rename("seen"), ee.Image(1).rename("all")]).multiply(ee.Image.pixelArea())
        s = a.reduceRegion(ee.Reducer.sum(), geom, scale, maxPixels=1e11, tileScale=4)
        return ee.Feature(None, {"date": img.date().format("YYYY-MM-01"), "water_km2": ee.Number(s.get("water")).divide(1e6),
                                 "seen_share": ee.Number(s.get("seen")).divide(s.get("all"))})
    return col.map(one)


def s2_months(geom, scale, start, end):
    s2 = ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED").filterBounds(geom)
    def clean(img):
        scl = img.select("SCL")
        # keep vegetation, bare soil, water, unclassified and dark areas; drop no-data, saturated,
        # cloud shadow, cloud, cirrus and snow
        ok = scl.remap([2, 4, 5, 6, 7], [1, 1, 1, 1, 1], 0)
        return img.normalizedDifference(["B3", "B11"]).rename("mndwi").updateMask(ok)
    months = pd.date_range(start, end, freq="MS")
    feats = []
    for m in months:
        s, e = m.strftime("%Y-%m-%d"), (m + pd.offsets.MonthBegin(1)).strftime("%Y-%m-%d")
        # a month with no scenes becomes a fully masked image, counted as unseen
        scenes = s2.filterDate(s, e)
        empty = ee.Image.constant(0).toFloat().rename("mndwi").updateMask(ee.Image(0))
        med = ee.Image(ee.Algorithms.If(scenes.size().gt(0), scenes.map(clean).median(), empty))
        water = med.gt(0)
        a = ee.Image.cat([water.rename("water"), water.mask().rename("seen"), ee.Image(1).rename("all")]).unmask(0).multiply(ee.Image.pixelArea())
        st = a.reduceRegion(ee.Reducer.sum(), geom, scale, maxPixels=1e11, tileScale=4)
        feats.append(ee.Feature(None, {"date": s, "water_km2": ee.Number(st.get("water")).divide(1e6),
                                       "seen_share": ee.Number(st.get("seen")).divide(st.get("all"))}))
    return ee.FeatureCollection(feats)


def main():
    connect()
    res = pd.read_csv(ROOT / "data" / "reservoirs.csv")
    end = (pd.Timestamp.today().to_period("M") - 1).to_timestamp()
    areas_f, shapes_f = ROOT / "data" / "areas_monthly.csv", ROOT / "data" / "outlines.csv"
    cols = ["name", "source", "date", "water_km2", "seen_share"]
    # earlier months are kept; the Landsat record is complete and Sentinel-2 is extended from the
    # last month on file, with the two latest months taken again in case scenes arrived late
    done = pd.read_csv(areas_f, parse_dates=["date"]) if areas_f.exists() else pd.DataFrame(columns=cols)
    shapes = pd.read_csv(shapes_f) if shapes_f.exists() else pd.DataFrame(columns=["name", "outline_km2"])
    for r in res.itertuples():
        mine = done[done.name == r.name]
        jrc_done = (mine.source == "JRC").sum() >= 200
        s2_last = mine[mine.source == "Sentinel-2"].date.max()
        s2_from = pd.Timestamp("2017-04-01") if pd.isna(s2_last) else s2_last - pd.DateOffset(months=1)
        if jrc_done and s2_from > end:
            continue
        geom = outline(r)
        big = r.half_width_deg > 1
        if r.name not in set(shapes.name):
            shapes.loc[len(shapes)] = [r.name, round(geom.area(100).divide(1e6).getInfo(), 1)]
        new = []
        # one year per request keeps the number of parallel sums within Earth Engine's limit
        if not jrc_done:
            for y in range(2002, 2022):
                rows = fetch(jrc_months(geom, 60 if big else 30, f"{y}-01-01", f"{y + 1}-01-01"))
                new.append(pd.DataFrame(rows).assign(name=r.name, source="JRC"))
        for y in range(s2_from.year, end.year + 1):
            a, b = max(pd.Timestamp(f"{y}-01-01"), s2_from), min(pd.Timestamp(f"{y}-12-01"), end)
            if a > b:
                continue
            rows = fetch(s2_months(geom, 60 if big else 20, a, b))
            new.append(pd.DataFrame(rows).assign(name=r.name, source="Sentinel-2"))
        add = pd.concat(new, ignore_index=True)
        add["date"] = pd.to_datetime(add.date)
        done = pd.concat([done, add[cols]], ignore_index=True).drop_duplicates(["name", "source", "date"], keep="last")
        done.sort_values(["name", "source", "date"]).round(3).to_csv(areas_f, index=False, date_format="%Y-%m-%d")
        shapes.to_csv(shapes_f, index=False)
        print(r.name, f"{len(add)} months", flush=True)


if __name__ == "__main__":
    main()
