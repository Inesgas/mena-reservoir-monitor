"""Figures for the reservoir record: every reservoir month by month, and where each stands now."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from credit import save_figure  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "outputs" / "figures"; FIG.mkdir(parents=True, exist_ok=True)
INK, MUTED, GRID, NEAR = "#1d2b36", "#5f6b73", "#e6e0d5", "#b9b4aa"
LANDSAT, S2, LOW, HIGH = "#2f6f8f", "#c0703a", "#b0413e", "#3f7f5f"
plt.rcParams.update({"font.family": ["Fira Sans", "DejaVu Sans"], "font.size": 9, "axes.edgecolor": "#c9c3b8",
                     "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK})

S = pd.read_csv(ROOT / "outputs" / "tables" / "area_series.csv", parse_dates=["date"])
summ = pd.read_csv(ROOT / "outputs" / "tables" / "area_summary.csv")
order = pd.read_csv(ROOT / "data" / "reservoirs.csv").name.tolist()
order = [n for n in order if n in set(S.name)]

# 1. every reservoir, 2002 to now
n = len(order); cols = 3; rows = -(-n // cols)
fig, axes = plt.subplots(rows, cols, figsize=(11, 2.05 * rows), sharex=True)
for ax, name in zip(axes.flat, order):
    g = S[S.name == name].sort_values("date")
    base = g[g.date.dt.year <= 2021].area_km2.mean()
    ax.axhline(base, color=MUTED, lw=0.7, ls=(0, (3, 2)))
    for src, col in (("Landsat (JRC)", LANDSAT), ("Sentinel-2", S2)):
        h = g[g.source == src]
        ax.plot(h.date, h.area_km2, color=col, lw=0.9)
    country = g.country.iloc[0]
    ax.set_title(f"{name}, {country}", loc="left", fontsize=9.5, fontweight="semibold")
    ax.grid(axis="y", color=GRID, lw=0.6); ax.set_ylim(bottom=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
for ax in list(axes.flat)[n:]:
    ax.set_visible(False)
fig.text(0.01, 0.995, "Water-surface area of the region's major reservoirs, km², monthly, 2002 to "
         f"{S.date.max():%B %Y}", va="top", fontsize=12, fontweight="semibold")
fig.text(0.01, 0.975, "Blue: Landsat (JRC Global Surface Water), 2002-2021. Orange: Sentinel-2, 2022 on, matched to "
         "the Landsat scale. Dashed: 2002-2021 average. Months under half observed are left out.",
         va="top", fontsize=8.5, color=MUTED)
fig.tight_layout(rect=(0, 0, 1, 0.955))
save_figure(fig, FIG / "reservoir_areas.png", dpi=170)
plt.close(fig)

# 2. where each reservoir stands: the last 12 months against the 2002-2021 average. Bars within the
# reservoir's own Landsat-Sentinel-2 difference are grey: too small to tell from measurement noise.
noise = pd.read_csv(ROOT / "outputs" / "tables" / "source_agreement.csv").set_index("name").median_abs_difference_pct
d = summ.set_index("name").loc[order].sort_values("last_12_vs_mean")
fig, ax = plt.subplots(figsize=(7.5, 0.34 * len(d) + 1.5))
v = 100 * d.last_12_vs_mean
band = noise.reindex(d.index).fillna(5).clip(lower=3)
cols = [NEAR if abs(x) <= b else (LOW if x < 0 else HIGH) for x, b in zip(v, band)]
ax.barh([f"{i}, {c}" for i, c in zip(d.index, d.country)], v, color=cols, height=0.62)
for y, x in enumerate(v):
    ax.text(x + (1.5 if x >= 0 else -1.5), y, f"{x:+.0f}%", va="center", ha="left" if x >= 0 else "right", fontsize=8.5)
fig.text(0.01, 0.01, "Grey: within the measurement noise of that reservoir (the median difference between Landsat and Sentinel-2).",
         fontsize=7.5, color=MUTED)
ax.axvline(0, color=INK, lw=0.8); ax.grid(axis="x", color=GRID, lw=0.6)
lo, hi = min(v.min(), 0), max(v.max(), 0)
ax.set_xlim(lo - 14, hi + 14)
ax.set_xlabel("Water-surface area, last 12 months against the 2002-2021 average (%)")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.set_title(f"Reservoirs now: the twelve months to {S.date.max():%B %Y}", loc="left", fontsize=11, fontweight="semibold")
fig.tight_layout(rect=(0, 0.03, 1, 1))
save_figure(fig, FIG / "reservoirs_now.png", dpi=170)
plt.close(fig)
