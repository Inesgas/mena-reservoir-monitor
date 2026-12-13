# Reservoirs of the Middle East and North Africa from space

### The water-surface area of fifteen major reservoirs, month by month from 2002, renewed every month

In September 2024, Al Massira, Morocco's second-largest reservoir, covered 5.6 km². Ten years earlier
it had covered 119 km². For two decades it had held the drinking water of Casablanca and the
irrigation water of the Doukkala plain; by the end of the 2018–2024 drought, all but 5% of its
surface had gone. Then, in the winter of 2025–26, the rains came back. By November 2026 Al Massira
was back to its 2002–2021 average, and Al Wahda, the country's largest reservoir, had reached its
largest extent since 2002.

Iraq tells the same story a year later. Its five main reservoirs (Mosul, Tharthar, Haditha, Dukan
and Darbandikhan) together covered 1,780 km² in November 2023, two-thirds of their 2002–2021
average. In December 2025 the Mosul reservoir covered 87 km², a third of its average and the lowest
in 24 years. Eleven months later the five covered 2,792 km², 6% more than average.

These are the swings that matter most for water security in the region, and they are rarely
published as they happen. National agencies measure their reservoirs, but few release the records,
and almost none across borders. This study builds the record from satellites alone, the same way
for every reservoir: Landsat from 2002, Sentinel-2 from 2017, one record joined across the two, with
gaps from clouds and sensor faults filled by a tested correction. It is renewed every month.

![Water-surface area of fifteen reservoirs, 2002 to November 2026](outputs/figures/reservoir_areas.png)

## What the record shows

* **Morocco's drought emptied its reservoirs, and one wet winter refilled most of them.** Al Massira
  fell from 119 km² (2010–2015 average) to 5.6 km² in September 2024 and Bin El Ouidane to 7.4 km² in
  August 2024, both the lowest in the record. Over the winter of 2025–26 Bin El Ouidane went from
  18 to 36 km², its largest extent since 2002, and Al Wahda from 91 to 118 km², above anything since
  2002. Al Wahda's rise matches reports that the reservoir was close to full by June 2026
  ([Morocco World News, 2026](https://www.moroccoworldnews.com/2026/06/312863/moroccos-largest-dam-nears-full-capacity/)).
* **Iraq went through its lowest reservoir levels in two and a half decades in 2023–2025.** Mosul,
  Dukan and Tharthar had their lowest years in 2025, Haditha in 2023, when it averaged 39% of its
  normal extent. The recovery in 2026 was just as broad: Dukan stood at 126% of its average over the
  year and Darbandikhan at 156%. Haditha, Mosul and Tharthar refilled more slowly and, over the
  twelve months to November 2026, were still 36%, 11% and 9% below average.
* **Tunisia's Sidi Salem has not recovered.** It was below its 2002–2021 average in ten of the
  eleven years since 2016, and between 2022 and 2025 it held at about 61% to 63% of its average.
  In November 2026 it was still 26% below average for the time of year.
* **Lake Assad, Syria's largest reservoir, had its lowest year in 2025** at 86% of its average.
  Its steep banks mean that a small change in area stands for a large change in volume.
* **The Nile reservoirs are full.** Lake Nasser has been above its 2002–2021 average every year
  since 2019 and stood 22% above it over the past twelve months. Sudan's Merowe follows the same
  sharp cycle each year: drawn down before the flood, then refilled within weeks.

![Where each reservoir stands now](outputs/figures/reservoirs_now.png)

## Reservoirs and the water bill

The companion study, [Hidden drought and the water bill of the Middle East and North
Africa](https://github.com/Inesgas/mena-drought-risk-mapping), measures from GRACE and GRACE-FO how
much water each country's soils, aquifers and reservoirs lose in drought. GRACE sees all stored
water at once and cannot tell reservoirs from groundwater. The reservoir record can test it from
the outside: if both are right, the reservoirs should fall and rise with total storage.

They do. Reservoir area anomalies, summed over a country's reservoirs, follow its GRACE storage
anomalies (2002–2024):

| Country | Reservoirs | Years | Annual r | Annual r, trend removed | Monthly r |
|---|---|---|---|---|---|
| Morocco | 3 | 15 | 0.96 | 0.88 | 0.90 |
| Iraq | 5 | 11 | 0.94 | 0.94 | 0.64 |
| Egypt | 1 | 23 | 0.02 | 0.89 | 0.02 |
| Algeria | 1 | 12 | 0.76 | 0.64 | 0.47 |
| Tunisia | 1 | 18 | 0.75 | 0.63 | 0.72 |
| Iran | 2 | 21 | 0.16 | 0.68 | 0.11 |
| Syria | 1 | 22 | 0.65 | 0.32 | 0.44 |
| Sudan | 1 | 16 | 0.59 | 0.18 | 0.24 |

In Morocco and Iraq the reservoirs and total storage move almost as one. Egypt is the instructive
case: the long decline of its groundwater hides the link, and once that trend is removed, Lake
Nasser explains the year-to-year swings of the country's storage (r = 0.89). Iran shows the same
pattern more weakly. In Syria and Sudan a single reservoir on a river fed from upstream countries
says little about national storage.

## How the record is built

**Outlines.** Each reservoir is outlined once from the JRC Global Surface Water occurrence map
(Pekel et al., 2016): the connected water body, at the reservoir's location, of all pixels that were
water in at least 5% of observations since 1984, widened by 500 m so that high stands are not cut off.
Where a reservoir is joined to its river, the outline includes the river reach inside the search
area; this adds a near-constant area and does not change the anomalies.

**Two satellite records.** From 2002 to 2021, water area comes from the JRC Monthly Water History,
built from every Landsat scene (30 m). From 2017, it comes from Sentinel-2 surface reflectance
(Drusch et al., 2012), with cloud, shadow and snow removed using the scene classification (Main-Knorn
et al., 2017), and water taken where the modified normalised difference water index (Xu, 2006) is
above zero in the month's median.

**Filling the gaps.** Landsat 7 has had stripes of missing data since 2003, and clouds hide parts of
many scenes. Leaving out every month that is not fully seen would throw away most of the record
before 2013; counting only what is seen would underestimate the area. Following the idea of Zhao and
Gao (2018), the water that is seen shows how far the water reached that month on the long-term
occurrence map. Unseen pixels at or above that occurrence are counted as water, and pixels that are
rarely water are never filled. The correction was tested on the 34 months of 2017–2021 in which
Landsat saw only part of a reservoir while Sentinel-2 saw all of it:

| | Median error | Median absolute error | Within 10% |
|---|---|---|---|
| Seen area only | −17.5% | 17.5% | 24% |
| Corrected (shoreline at the 5th percentile) | −4.2% | 6.9% | 62% |
| Corrected (10th percentile) | −6.2% | 8.0% | 56% |
| Corrected (20th percentile) | −8.1% | 9.7% | 53% |

The 5th percentile was chosen on these same months, so its error is slightly flattered, but every
choice cuts the error by at least two-fifths. Months in which less than half of the reservoir was
seen are left out.

**One record from two satellites.** Over the months both observed well, Landsat and Sentinel-2 differ
by a median of 0.4% (Tharthar) to 6.6% (Haditha). The Sentinel-2 areas are put on the Landsat scale
with one factor per reservoir, the median ratio of the two (1.00 to 1.11), so that the record runs
on from 2022 without a jump. A ratio keeps the size of the month-to-month changes, which a fitted
line would shrink.

**Removing misclassified months.** A month is removed when, after the reservoir's own seasonal cycle
is taken out, it lies far below or above both of its neighbours: more than 15% of the reservoir's
typical area beyond the two months before and the two after. Large reservoirs do not lose that much
water and regain it within weeks, and such months are scenes spoilt by haze, shadow or glint. This
removes 114 months, 2.7% of the record, most of them at Darbandikhan, Dez and Haditha, where cloud,
mountain shadow and shallow margins make scenes harder to read, and at Al Massira when it was
nearly empty. Merowe is left unfiltered, as its fast summer changes are real.
Merowe enters the record from 2009, once it was filled, and Beni Haroun from 2012.

## How far the results can be trusted

* **Area is not volume.** The record measures surface area. Where banks are steep, as at Lake Assad,
  Dez and Karkheh, a large loss of volume barely changes the area; where they are shallow, as at
  Haditha and Al Massira, the area changes sharply. Comparisons between reservoirs are best made in
  anomalies, not in km².
* **The latest month is provisional.** It cannot yet be checked against the month after it, and
  Sentinel-2 scenes can arrive late. Each update takes the two latest months again.
* **Cloud and terrain.** The mountain reservoirs of Iraq and Iran are seen less often in winter, and
  their records are noisier.
* **Fifteen reservoirs are not every reservoir.** They are the largest stores in eight countries; Saudi
  Arabia, Jordan, Lebanon, Libya and the Gulf states rely on groundwater, desalination or many smaller
  dams.

## Data

* `data/reservoirs.csv`: the fifteen reservoirs, their reference points and the first year used.
* `data/areas_monthly.csv`: water area, share seen and occurrence histograms per reservoir, source
  and month.
* `outputs/tables/area_series.csv`: the joined, corrected monthly record with anomalies.
* `outputs/tables/area_summary.csv`: averages, lowest months and years, the last twelve months.
* `outputs/tables/gap_correction_check.csv`, `source_agreement.csv`, `spikes_removed.csv`: the checks
  above.
* `outputs/tables/storage_check.csv`: the comparison with GRACE storage.

## References

Drusch, M., Del Bello, U., Carlier, S., et al. (2012). Sentinel-2: ESA's optical high-resolution
mission for GMES operational services. *Remote Sensing of Environment*, 120, 25–36.

Main-Knorn, M., Pflug, B., Louis, J., Debaecker, V., Müller-Wilm, U., & Gascon, F. (2017). Sen2Cor for
Sentinel-2. *Proceedings of SPIE*, 10427, 1042704.

Pekel, J.-F., Cottam, A., Gorelick, N., & Belward, A. S. (2016). High-resolution mapping of global
surface water and its long-term changes. *Nature*, 540, 418–422.

Watkins, M. M., Wiese, D. N., Yuan, D.-N., Boening, C., & Landerer, F. W. (2015). Improved methods for
observing Earth's time variable mass distribution with GRACE using spherical cap mascons. *Journal
of Geophysical Research: Solid Earth*, 120, 2648–2671.

Xu, H. (2006). Modification of normalised difference water index (NDWI) to enhance open water
features in remotely sensed imagery. *International Journal of Remote Sensing*, 27, 3025–3033.

Zhao, G., & Gao, H. (2018). Automatic correction of contaminated images for assessment of reservoir
surface area dynamics. *Geophysical Research Letters*, 45, 6092–6099.

## Related work

* [Hidden drought and the water bill of the Middle East and North Africa](https://github.com/Inesgas/mena-drought-risk-mapping)
* [Drought early warning for the Middle East and North Africa](https://github.com/Inesgas/mena-drought-early-warning),
  with its [live outlook](https://inesgas.github.io/mena-drought-early-warning/)

## Citation and reuse

This work, including its methods, results, figures and text, was designed and carried out by
Dr. Ines Gasmi. Reuse is welcome with credit; presenting it, or substantial parts of it, without
attribution is not permitted under the licences below.

Gasmi, I. (2026). *Reservoirs of the Middle East and North Africa from space: monthly water-surface
area, 2002 to the present*. GitHub repository, https://github.com/Inesgas/mena-reservoir-monitor

The text, figures and derived results are licensed under
[Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) (see
[LICENSE-CONTENT.md](LICENSE-CONTENT.md)); the code is under the [MIT licence](LICENSE). Both
require the copyright notice to be kept. Citation metadata is in [CITATION.cff](CITATION.cff).

Dr. Ines Gasmi · [ines-gasmi.netlify.app](https://ines-gasmi.netlify.app)
