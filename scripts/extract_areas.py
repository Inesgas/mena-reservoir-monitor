"""Monthly water-surface area of the region's major reservoirs, 2002 to the latest month.

Each reservoir's outline is taken from the JRC Global Surface Water occurrence layer (Pekel et al.,
2016): pixels that were water in at least 5% of observations, vectorised at 90 m, keeping the water
body that contains the reservoir's reference point, then widened by 500 m so that high stands are
not cut off. Inside that outline, water area is counted month by month from two records:

  JRC Monthly Water History (Landsat), 2002-2021: water and no-data pixels at 30 m
  Sentinel-2, 2017 onwards, through Google's Dynamic World land-cover probabilities (Brown et al.,
  2022): water where the month's mean water probability exceeds 0.5, after pixels with a
  Sentinel-2 cloud probability of 40% or more are removed; at 20 m. Dynamic World
  replaced an MNDWI threshold after the benchmark in scripts/method_check.py, in which it followed
  Landsat more closely at 9 of 15 reservoirs, about as closely at 4 and less closely at Merowe
  and Beni Haroun

Each month also records the share of the outline actually observed and, for the gap correction of
Zhao and Gao (2018), two area histograms over the long-term water occurrence (in 5% classes): one for
the pixels seen as water and one for the pixels not seen at all. The correction itself is applied in
scripts/build_series.py. Output: data/areas_monthly.csv
"""
import json
import sys
import time
from pathlib import Path

import ee
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_inputs import connect  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
S2_METHOD = "dynamic_world_water_probability_0.5_cloud_probability_under_40"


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


def fetch(fc, tries=8):
    """Rows of a feature collection, waiting and retrying while Earth Engine is busy."""
    for k in range(tries):
        try:
            rows = []
            for f in fc.getInfo()["features"]:
                pr = f["properties"]
                hw, hu, tot = [], [], 0.0
                for d in pr.get("groups") or []:
                    w, u, t = d["sum"]
                    hw.append([int(d["occ"]), round(w, 4)]); hu.append([int(d["occ"]), round(u, 4)]); tot += t
                water, unseen = sum(v for _, v in hw), sum(v for _, v in hu)
                rows.append({"date": pr["date"], "water_km2": water, "seen_share": 1 - unseen / tot if tot else 0.0,
                             "hist_water": json.dumps(hw), "hist_unseen": json.dumps(hu)})
            return rows
        except ee.EEException as e:
            if k == tries - 1 or not any(w in str(e) for w in ("concurrent", "Too many", "timed out", "429", "503")):
                raise
            time.sleep(30 * (k + 1))


def occurrence_class():
    return ee.Image("JRC/GSW1_4/GlobalSurfaceWater").select("occurrence").unmask(0).divide(5).floor().int().rename("occ")


def month_stats(water, seen, geom, scale, date):
    """One grouped sum per month: water, unseen and total area in each occurrence class."""
    area = ee.Image.pixelArea().divide(1e6)
    img = ee.Image.cat([area.multiply(water), area.multiply(seen.Not()), area, occurrence_class()])
    g = img.reduceRegion(ee.Reducer.sum().repeat(3).group(3, "occ"), geom, scale, maxPixels=1e11, tileScale=4)
    return ee.Feature(None, {"date": date, "groups": g.get("groups")})


def jrc_months(geom, scale, start, end):
    col = ee.ImageCollection("JRC/GSW1_4/MonthlyHistory").filterDate(start, end)
    def one(img):
        w = img.select("water").unmask(0)
        return month_stats(w.eq(2), w.gte(1), geom, scale, img.date().format("YYYY-MM-01"))
    return col.map(one)


def s2_months(geom, scale, start, end):
    dw = ee.ImageCollection("GOOGLE/DYNAMICWORLD/V1").filterBounds(geom).select("water")
    cp = ee.ImageCollection("COPERNICUS/S2_CLOUD_PROBABILITY").filterBounds(geom)
    match = ee.Join.saveFirst("cp")
    same = ee.Filter.equals(leftField="system:index", rightField="system:index")

    def clear(img):   # Dynamic World can call cloud and shadow water: drop pixels likely to be cloud
        prob = ee.Image(img.get("cp")).select("probability")
        return img.updateMask(prob.lt(40))
    months = pd.date_range(start, end, freq="MS")
    feats = []
    for m in months:
        s, e = m.strftime("%Y-%m-%d"), (m + pd.offsets.MonthBegin(1)).strftime("%Y-%m-%d")
        # a month with no scenes becomes a fully masked image, counted as unseen
        scenes = ee.ImageCollection(match.apply(dw.filterDate(s, e), cp.filterDate(s, e), same)).map(clear)
        empty = ee.Image.constant(0).toFloat().rename("water").updateMask(ee.Image(0))
        p = ee.Image(ee.Algorithms.If(scenes.size().gt(0), scenes.mean(), empty))
        water = p.gt(0.5).unmask(0)
        seen = p.mask().unmask(0).gt(0)
        feats.append(month_stats(water, seen, geom, scale, s))
    return ee.FeatureCollection(feats)


def main():
    connect()
    res = pd.read_csv(ROOT / "data" / "reservoirs.csv")
    end = (pd.Timestamp.today().to_period("M") - 1).to_timestamp()
    areas_f, shapes_f = ROOT / "data" / "areas_monthly.csv", ROOT / "data" / "outlines.csv"
    cols = ["name", "source", "date", "water_km2", "seen_share", "hist_water", "hist_unseen"]
    # earlier months are kept; the Landsat record is complete and Sentinel-2 is extended from the
    # last month on file, with the two latest months taken again in case scenes arrived late
    done = pd.read_csv(areas_f, parse_dates=["date"]) if areas_f.exists() else pd.DataFrame(columns=cols)
    if not set(cols) <= set(done.columns):   # a record without the gap histograms is taken again in full
        done = pd.DataFrame(columns=cols)
    method_f = ROOT / "data" / "sentinel2_method.txt"
    if not method_f.exists() or method_f.read_text().strip() != S2_METHOD:   # Sentinel-2 method changed
        done = done[done.source != "Sentinel-2"]
        method_f.write_text(S2_METHOD + "\n")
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
        shapes = shapes[shapes.name != r.name]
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
