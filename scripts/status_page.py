"""Plain-language status of every reservoir, in English and Arabic, rewritten with each update.

Each reservoir is placed in one of five classes from its latest month against the 2002-2021 average
for that calendar month. Changes smaller than the reservoir's own measurement noise (the median
Landsat-Sentinel-2 difference, at least 3%) count as near normal. Output: STATUS.md
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TAB = ROOT / "outputs" / "tables"
S = pd.read_csv(TAB / "area_series.csv", parse_dates=["date"])
summ = pd.read_csv(TAB / "area_summary.csv").set_index("name")
noise = pd.read_csv(TAB / "source_agreement.csv").set_index("name").median_abs_difference_pct
order = [n for n in pd.read_csv(ROOT / "data" / "reservoirs.csv").name if n in summ.index]

AR_NAME = {"Mosul": "سد الموصل", "Tharthar": "بحيرة الثرثار", "Haditha (Qadisiyah)": "سد حديثة (بحيرة القادسية)",
           "Dukan": "سد دوكان", "Darbandikhan": "سد دربندخان", "Lake Assad (Tabqa)": "بحيرة الأسد (الطبقة)",
           "Lake Nasser": "بحيرة ناصر", "Merowe": "سد مروي", "Al Massira": "سد المسيرة", "Al Wahda": "سد الوحدة",
           "Bin El Ouidane": "سد بين الويدان", "Beni Haroun": "سد بني هارون", "Sidi Salem": "سد سيدي سالم",
           "Karkheh": "سد الكرخة", "Dez": "سد دز"}
AR_COUNTRY = {"Iraq": "العراق", "Syria": "سوريا", "Egypt": "مصر", "Sudan": "السودان", "Morocco": "المغرب",
              "Algeria": "الجزائر", "Tunisia": "تونس", "Iran": "إيران"}
AR_MONTH = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
CLASSES = [("**Well below normal**", "**أدنى بكثير من المعتاد**"), ("Below normal", "أدنى من المعتاد"),
           ("Near normal", "قريب من المعتاد"), ("Above normal", "أعلى من المعتاد"),
           ("**Well above normal**", "**أعلى بكثير من المعتاد**")]


def klass(x, band):
    if x <= -0.25: return 0
    if x < -band: return 1
    if x <= band: return 2
    if x < 0.25: return 3
    return 4


latest = S.date.max()
rows = []
for n in order:
    g = S[S.name == n].set_index("date").sort_index()
    last = g.iloc[-1]; band = max(noise.get(n, 5.0), 3.0) / 100
    rows.append({"name": n, "country": summ.country[n], "date": g.index[-1], "km2": last.area_km2,
                 "anom": last.anomaly_share, "year": summ.last_12_vs_mean[n], "k": klass(last.anomaly_share, band)})
R = pd.DataFrame(rows).sort_values(["k", "anom"])
pct = lambda x: "0%" if round(100 * x) == 0 else f"{100 * x:+.0f}%"
en_month, ar_month = f"{latest:%B %Y}", f"{AR_MONTH[latest.month - 1]} {latest.year}"

lines = [f"# Reservoir status, {en_month}", "",
         "Water-surface area of the region's major reservoirs in the latest month, against the 2002–2021 "
         "average for the same month of the year, from Landsat and Sentinel-2. Renewed every month; the latest "
         "month is provisional until the next one is in. Area is not volume: in steep-sided reservoirs a small "
         "change in area can mean a large change in stored water.", "",
         "| Status | Reservoir | Country | Area (km²) | Against normal for the month | Last 12 months against average |",
         "|---|---|---|---|---|---|"]
for r in R.itertuples():
    en, _ = CLASSES[r.k]
    stale = "" if r.date == latest else f" (latest: {r.date:%b %Y})"
    lines.append(f"| {en} | {r.name}{stale} | {r.country} | {r.km2:,.0f} | {pct(r.anom)} | {pct(r.year)} |")
lines += ["", "Classes: well below or above normal means more than 25% from normal; changes smaller than each "
          "reservoir's measurement noise (3–6%) count as near normal.", "",
          "Full record, methods and checks: [README](README.md). Tables: "
          "[area_series.csv](outputs/tables/area_series.csv), [area_summary.csv](outputs/tables/area_summary.csv).",
          "", "---", "", '<div dir="rtl" lang="ar">', "", f"## حالة السدود والخزانات، {ar_month}", "",
          "مساحة سطح الماء في أكبر خزانات المنطقة خلال آخر شهر، مقارنةً بمتوسط الفترة 2002–2021 للشهر نفسه من السنة، "
          "استنادًا إلى صور لاندسات وسنتينل-2. تُحدَّث كل شهر، وتبقى أرقام آخر شهر أولية حتى صدور الشهر التالي. "
          "المساحة ليست الحجم: ففي الخزانات ذات الضفاف الشديدة الانحدار قد يعني تغيّر صغير في المساحة تغيّرًا كبيرًا في كمية المياه المخزنة.", "",
          "| الحالة | الخزان | البلد | المساحة (كم²) | مقارنةً بالمعتاد لهذا الشهر | آخر 12 شهرًا مقارنةً بالمتوسط |",
          "|---|---|---|---|---|---|"]
for r in R.itertuples():
    _, ar = CLASSES[r.k]
    lines.append(f"| {ar} | {AR_NAME.get(r.name, r.name)} | {AR_COUNTRY.get(r.country, r.country)} | "
                 f"{r.km2:,.0f} | {pct(r.anom)} | {pct(r.year)} |")
lines += ["", "أدنى أو أعلى بكثير من المعتاد: أكثر من 25% عن المعتاد. التغيّرات الأصغر من هامش القياس الخاص بكل خزان (3–6%) تُعدّ قريبة من المعتاد.",
          "", "</div>", "", "© 2026 Dr. Ines Gasmi · CC BY 4.0", ""]
(ROOT / "STATUS.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines[:22]))
