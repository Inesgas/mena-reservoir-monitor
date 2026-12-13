"""Monthly water levels from satellite radar altimetry (NASA/USDA G-REALM), for the independent check
of the area record. Each product's along-track heights (metres, relative to the product's own
reference level; default values dropped) are averaged by calendar month from 2002.
Output: data/altimetry_levels.csv
"""
from pathlib import Path
from urllib.request import urlopen

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://earth.gsfc.nasa.gov/gwm/timeseries/"
PRODUCTS = {  # file: reservoir
    "lake000331.10d.2.txt": "Lake Nasser", "lake001534.10d.2.txt": "Mosul", "lake000269.10d.2.txt": "Tharthar",
    "lake101577.10d.2.txt": "Karkheh", "lake000527.27a.2.txt": "Lake Assad (Tabqa)", "lake001456.27a.2.txt": "Merowe",
    "lake001457.27b.2.txt": "Haditha (Qadisiyah)", "lake001579.27b.2.txt": "Darbandikhan",
    "lake006168.27b.2.txt": "Beni Haroun", "lake101534.27b.2.txt": "Mosul", "lake101922.27b.2.txt": "Dez",
    "lake000526.35d.2.txt": "Dukan", "lake001577.35d.2.txt": "Karkheh", "lake001922.35d.2.txt": "Dez"}
MISSION = {"10d": "Jason (10-day)", "27a": "Sentinel-3A", "27b": "Sentinel-3B", "35d": "Envisat"}

rows = []
for f, name in PRODUCTS.items():
    text = urlopen(BASE + f, timeout=60).read().decode("latin-1")
    acc = {}
    for line in text.splitlines():
        p = line.split()
        if len(p) < 7 or not (p[2].isdigit() and len(p[2]) == 8):
            continue
        h = float(p[5])
        if abs(h) >= 900 or int(p[2][:4]) < 2002:
            continue
        acc.setdefault(p[2][:6], []).append(h)
    for ym, v in acc.items():
        rows.append({"name": name, "grealm_id": str(int(f[4:10])), "mission": MISSION[f.split(".")[1]],
                     "date": f"{ym[:4]}-{ym[4:]}-01", "level_m": round(sum(v) / len(v), 2)})
pd.DataFrame(rows).sort_values(["name", "mission", "date"]).to_csv(ROOT / "data" / "altimetry_levels.csv", index=False)
print(f"{len(rows)} monthly levels")
