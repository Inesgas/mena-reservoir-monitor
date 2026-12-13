"""Plain-language status of every reservoir, in English and Arabic, rewritten with each update.

Each reservoir is placed in one of five classes by where its latest month falls among the same
calendar month in 2002-2021 (a percentile, as streamflow and drought monitors do): under the 10th
percentile well below normal, 10th-30th below, 30th-70th near, 70th-90th above, over the 90th well
above. A class thus means the same rarity for a reservoir that swings widely and for one held
steady. Output: STATUS.md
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


def ordinal(x):
    x = int(round(x))
    return f"{x}{'th' if 10 <= x % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(x % 10, 'th')}"


def klass(pct):
    return 0 if pct < 10 else 1 if pct < 30 else 2 if pct <= 70 else 3 if pct <= 90 else 4


latest = S.date.max()
rows = []
for n in order:
    g = S[S.name == n].set_index("date").sort_index()
    last = g.iloc[-1]
    ref = g[(g.index.year <= 2021) & (g.index.month == g.index[-1].month)].area_km2
    pct = 100 * ((ref < last.area_km2).sum() + 0.5 * (ref == last.area_km2).sum()) / max(len(ref), 1)
    same = g[g.index.month == g.index[-1].month].area_km2.iloc[:-1]
    rec = "lowest" if last.area_km2 < same.min() else "highest" if last.area_km2 > same.max() else ""
    rows.append({"name": n, "country": summ.country[n], "date": g.index[-1], "km2": last.area_km2, "pct": pct,
                 "rec": rec, "anom": last.anomaly_share, "year": summ.last_12_vs_mean[n],
                 "k": 2 if abs(last.anomaly_share) * 100 <= max(noise.get(n, 5.0), 3.0) else klass(pct)})
R = pd.DataFrame(rows).sort_values(["k", "pct", "anom"])
pct = lambda x: "0%" if round(100 * x) == 0 else f"{100 * x:+.0f}%"
en_month, ar_month = f"{latest:%B %Y}", f"{AR_MONTH[latest.month - 1]} {latest.year}"

lines = [f"# Reservoir status, {en_month}", "",
         "Water-surface area of the region's major reservoirs in the latest month, against the 2002–2021 "
         "average for the same month of the year, from Landsat and Sentinel-2. Renewed every month; the latest "
         "month is provisional until the next one is in. Area is not volume: in steep-sided reservoirs a small "
         "change in area can mean a large change in stored water.", "",
         "| Status | Reservoir | Country | Area (km²) | Against normal for the month | Rank among the same month, 2002–2021 | Last 12 months against average |",
         "|---|---|---|---|---|---|---|"]
for r in R.itertuples():
    en, _ = CLASSES[r.k]
    stale = "" if r.date == latest else f" (latest: {r.date:%b %Y})"
    note = {"lowest": " (lowest for the month since 2002)", "highest": " (highest for the month since 2002)"}.get(r.rec, "")
    lines.append(f"| {en} | {r.name}{stale} | {r.country} | {r.km2:,.0f}{note} | {pct(r.anom)} | {ordinal(r.pct)} percentile | {pct(r.year)} |")
lines += ["", "Classes compare the latest month with the same calendar month in 2002–2021: well below normal "
          "means lower than in nine years out of ten, below normal lower than in seven out of ten, and the same "
          "upwards; near normal covers the middle 40%. A change smaller than the reservoir's measurement noise "
          "(at least 3%) is always near normal.", "",
          "Full record, methods and checks: [README](README.md). Tables: "
          "[area_series.csv](outputs/tables/area_series.csv), [area_summary.csv](outputs/tables/area_summary.csv).",
          "", "---", "", '<div dir="rtl" lang="ar">', "", f"## حالة السدود والخزانات، {ar_month}", "",
          "مساحة سطح الماء في أكبر خزانات المنطقة خلال آخر شهر، مقارنةً بمتوسط الفترة 2002–2021 للشهر نفسه من السنة، "
          "استنادًا إلى صور لاندسات وسنتينل-2. تُحدَّث كل شهر، وتبقى أرقام آخر شهر أولية حتى صدور الشهر التالي. "
          "المساحة ليست الحجم: ففي الخزانات ذات الضفاف الشديدة الانحدار قد يعني تغيّر صغير في المساحة تغيّرًا كبيرًا في كمية المياه المخزنة.", "",
          "| الحالة | الخزان | البلد | المساحة (كم²) | مقارنةً بالمعتاد لهذا الشهر | الترتيب بين الشهر نفسه، 2002–2021 | آخر 12 شهرًا مقارنةً بالمتوسط |",
          "|---|---|---|---|---|---|---|"]
for r in R.itertuples():
    _, ar = CLASSES[r.k]
    note = {"lowest": " (الأدنى لهذا الشهر منذ 2002)", "highest": " (الأعلى لهذا الشهر منذ 2002)"}.get(r.rec, "")
    lines.append(f"| {ar} | {AR_NAME.get(r.name, r.name)} | {AR_COUNTRY.get(r.country, r.country)} | "
                 f"{r.km2:,.0f}{note} | {pct(r.anom)} | المئين {r.pct:.0f} | {pct(r.year)} |")
lines += ["", "تقارن الفئات آخر شهر بالشهر نفسه من السنوات 2002–2021: أدنى بكثير من المعتاد يعني أقل مما كان عليه في تسع سنوات من كل عشر، وأدنى من المعتاد أقل مما كان عليه في سبع سنوات من كل عشر، وكذلك في الاتجاه الأعلى؛ أما القريب من المعتاد فيشمل الـ40% الوسطى. والتغيّر الأصغر من هامش القياس الخاص بالخزان (3% على الأقل) يُعدّ دائمًا قريبًا من المعتاد.",
          "", "</div>", "", "© 2026 Dr. Ines Gasmi · CC BY 4.0", ""]
(ROOT / "STATUS.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines[:22]))
