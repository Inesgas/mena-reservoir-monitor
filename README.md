# Reservoirs of the Middle East and North Africa from space

### The water-surface area of fifteen major reservoirs, month by month from 2002, renewed every month

**This month, in plain language (English and Arabic):** [STATUS.md](STATUS.md)

In September 2024, Al Massira, Morocco's second-largest reservoir, covered 5.6 km². Ten years earlier
it had covered 120 km². For four decades it had supplied drinking water to Casablanca, and more
recently Marrakech, and irrigation water to the Doukkala plain. By 2021 irrigation from it had been
stopped to save the water for the cities, and by the end of the 2018–2024 drought all but 5% of its
surface had gone. Then, in the winter of 2025–26, the rains came back. By November 2026 Al Massira
was back to its 2002–2021 average, and Al Wahda, the country's largest reservoir, had reached its
largest extent since 2002.

Iraq tells a similar story. Its five main reservoirs (Mosul, Tharthar, Haditha, Dukan
and Darbandikhan) together covered 1,782 km² in November 2023, two-thirds of their 2002–2021
average. In December 2025 the Mosul reservoir covered 87 km², a third of its average and the lowest
in 24 years. Eleven months later the five covered 2,796 km², 6% more than average.

These are the swings that matter most for water security in the region, and they are rarely
published as they happen. National agencies measure their reservoirs, but few release the records,
and almost none across borders. This study builds the record from satellites alone, the same way
for every reservoir: Landsat from 2002, Sentinel-2 from 2017, one record joined across the two, with
gaps from clouds and sensor faults filled by a tested correction. It is renewed every month.

![Water-surface area of fifteen reservoirs, 2002 to November 2026](outputs/figures/reservoir_areas.png)

## What the record shows

* **Morocco's drought emptied its reservoirs, and one wet winter refilled most of them.** Al Massira
  fell from 120 km² (2010–2015 average) to 5.6 km² in September 2024 and Bin El Ouidane to 7.4 km² in
  August 2024, both the lowest in the record. Over the winter of 2025–26 Bin El Ouidane went from
  18 to 36 km², its largest extent since 2002, and Al Wahda from 91 to 119 km², above anything since
  2002. Al Wahda's rise matches reports that the reservoir was close to full by June 2026
  ([Morocco World News, 2026](https://www.moroccoworldnews.com/2026/06/312863/moroccos-largest-dam-nears-full-capacity/)).
* **Iraq went through its lowest reservoir levels in two and a half decades in 2023–2025.** Mosul,
  Dukan and Tharthar had their lowest years in 2025, Haditha in 2023, when it averaged 39% of its
  normal extent. The recovery in 2026 was just as broad: Dukan stood at 126% of its average over the
  year and Darbandikhan at 155%. Haditha, Mosul and Tharthar refilled more slowly and, over the
  twelve months to November 2026, were still 36%, 12% and 9% below average.
* **Tunisia's Sidi Salem has not recovered.** It was below its 2002–2021 average in ten of the
  eleven years since 2016, and between 2022 and 2025 it held at about 60% to 63% of its average.
  In November 2026 it was still 28% below average for the time of year.
* **Lake Assad, Syria's largest reservoir, had its lowest year in 2025** at 86% of its average.
  Its steep banks mean that a small change in area stands for a large change in volume.
* **The Nile reservoirs are full.** Lake Nasser has been above its 2002–2021 average every year
  since 2019 and stood 22% above it over the past twelve months. Sudan's Merowe follows the same
  sharp cycle each year: drawn down before the flood, then refilled within weeks.

![Where each reservoir stands now](outputs/figures/reservoirs_now.png)

## Reservoirs and the water bill

The companion study, [Hidden drought and the water bill of the Middle East and North
Africa](https://github.com/Inesgas/mena-drought-risk-mapping), measures from GRACE and GRACE-FO how
much water each country's soils, aquifers and reservoirs lose in drought. GRACE weighs all stored
water at once. The reservoirs are part of what it weighs, so the two records are not independent;
but if both are right, the reservoirs should fall and rise with total storage, and where they move
together the reservoirs carry much of the swing that GRACE sees.

Reservoir area anomalies, summed over a country's reservoirs, against its GRACE storage anomalies
(2002–2024):

| Country | Reservoirs | Years | Annual r | Annual r, trend removed | Monthly r |
|---|---|---|---|---|---|
| Morocco | 3 | 15 | 0.96 | 0.88 | 0.90 |
| Iraq | 5 | 12 | 0.94 | 0.94 | 0.64 |
| Egypt | 1 | 23 | 0.04 | 0.88 | 0.04 |
| Algeria | 1 | 12 | 0.77 | 0.64 | 0.49 |
| Tunisia | 1 | 18 | 0.76 | 0.63 | 0.72 |
| Iran | 2 | 22 | 0.14 | 0.68 | 0.12 |
| Syria | 1 | 22 | 0.65 | 0.31 | 0.45 |
| Sudan | 1 | 16 | 0.58 | 0.19 | 0.24 |

In Morocco and Iraq the reservoirs and total storage move almost as one: the storage that the
water bill counts in those countries rises and falls largely with their reservoirs. Egypt is the
instructive case. The long decline of its groundwater hides the link, and once that trend is
removed, Lake Nasser follows the year-to-year swings of the country's storage (r = 0.88). Iran
shows the same pattern more weakly. In Syria and Sudan a single reservoir on a river fed from
upstream says little about national storage. The comparison stops in 2024, where the storage table
of the companion study ends.

## How this relates to existing records

Reservoir area from satellites is an established field. The Global Reservoir Surface Area Dataset
(Zhao and Gao, 2018) gives monthly area for more than 7,000 reservoirs from 1984 to 2020, from the
same Landsat water maps and with the gap correction used here; storage has been derived from it with
reservoir bathymetry (Li et al., 2023). Global Water Watch (Donchyts et al., 2022) publishes area and
storage for tens of thousands of reservoirs worldwide, and NASA's VIIRS reservoir product (VJ128C3)
gives monthly area, elevation and storage for 164 large reservoirs. Where volume is needed, those
products are the better source.

This record does something narrower. It follows the reservoirs that matter most for drought in the
Middle East and North Africa, one method for all of them, and keeps them current to last month, so
that it covers the 2022–2025 crisis and the 2026 recovery that the long research archives end
before. It joins Sentinel-2 to Landsat with a gap correction whose out-of-sample error is stated, sets
each reservoir against GRACE water storage, and reads alongside the drought outlook and the water
bill of the two companion studies.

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
rarely water are never filled. The correction was tested on the 34 months of 2017–2021, at 13
reservoirs, in which Landsat saw only part of a reservoir while Sentinel-2 saw all of it:

| | Median error | Median absolute error | Within 10% |
|---|---|---|---|
| Seen area only | −16.2% | 16.2% | 32% |
| Corrected, shoreline at the 2nd percentile (used) | −0.6% | 4.9% | 62% |
| Corrected, 5th percentile | −2.8% | 6.9% | 62% |
| Corrected, 10th percentile | −4.5% | 7.5% | 62% |
| Corrected, 20th percentile | −6.6% | 9.2% | 53% |

Chosen one reservoir at a time on the other twelve only, the correction keeps the same error
(4.9%, bias −0.6%), so the choice is not tuned to the test. Months in which less than half of the
reservoir was seen are left out. Even so, the record is thinner before 2013: roughly half of all
months survive in 2002–2012, against four in five afterwards.

**One record from two satellites.** Over the months both observed well, Landsat and Sentinel-2 differ
by a median of 0.5% (Tharthar) to 6.5% (Haditha). The Sentinel-2 areas are put on the Landsat scale
with one factor per reservoir, the median ratio of the two (1.00 to 1.11), so that the record runs
on from 2022 without a jump. A ratio keeps the size of the month-to-month changes, which a fitted
line would shrink.

**Removing misclassified months.** A month is removed when, after the reservoir's own seasonal cycle
is taken out, it lies far below or above both of its neighbours: more than 15% of the reservoir's
typical area beyond the two months before and the two after. Large reservoirs do not lose that much
water and regain it within weeks, and such months are scenes spoilt by haze, shadow or glint. This
removes 108 months, about 3% of the record, most of them at Darbandikhan, Dez and Haditha, where
cloud, mountain shadow and shallow margins make scenes harder to read, and at Al Massira and Bin El
Ouidane when they were nearly empty. Merowe is left unfiltered, as its fast summer changes are real.
Merowe enters the record from 2009, once it was filled, and Beni Haroun from 2012.

## How far the results can be trusted

* **Area is not volume.** The record measures surface area. Where banks are steep, as at Lake Assad,
  Dez and Karkheh, a large loss of volume barely changes the area; where they are shallow, as at
  Haditha and Al Massira, the area changes sharply. Comparisons between reservoirs are best made in
  anomalies, not in km².
* **The latest month is provisional.** It cannot yet be checked against the month after it, and
  Sentinel-2 scenes can arrive late. Each update takes the two latest months again.
* **Small changes are within the noise.** After 2021 the record rests on Sentinel-2 put on the
  Landsat scale; the two differ by 0.5% to 6.5% depending on the reservoir. A change smaller than
  that is reported as near normal and drawn in grey.
* **Some outlines include river reaches.** At Lake Assad, Merowe and Mosul the outline takes in the
  river where it joins the reservoir. This adds a near-constant area, so percentage changes there
  are somewhat smaller than the reservoir's own.
* **Cloud and terrain.** The mountain reservoirs of Iraq and Iran are seen less often in winter, and
  their records are noisier. Lake Assad's sharp drop in October 2026 rests on one month and will be
  confirmed or removed once December is in.
* **No gauge data.** The record uses no national measurements. Where reports exist, they agree: Al
  Massira was reported at about 2% of capacity at its low and about 42% after the recovery
  ([Le360](https://en.le360.ma/economy/moroccos-second-largest-dam-makes-a-strong-comeback-with-11-billion-cubic-meters-in-storage_PBXPBUY7TVBAZAH7EYR4MEN2IM/)),
  and Al Wahda close to its maximum level in June 2026.
* **Fifteen reservoirs are not every reservoir.** They are the largest stores in eight countries.
  Palestine, Jordan and Lebanon, whose reservoirs are small, and Saudi Arabia, Libya and the Gulf
  states, which rely on groundwater and desalination, are not yet covered.

## Data

* `STATUS.md`: this month's status of every reservoir, in English and Arabic.
* `data/reservoirs.csv`: the fifteen reservoirs, their reference points and the first year used.
* `data/areas_monthly.csv`: water area, share seen and occurrence histograms per reservoir, source
  and month.
* `outputs/tables/area_series.csv`: the joined, corrected monthly record with anomalies.
* `outputs/tables/area_summary.csv`: averages, lowest months and years, the last twelve months.
* `outputs/tables/gap_correction_check.csv`, `source_agreement.csv`, `spikes_removed.csv`: the checks
  above.
* `outputs/tables/storage_check.csv`: the comparison with GRACE storage.

## References

Donchyts, G., Winsemius, H., Baart, F., Dahm, R., Schellekens, J., Gorelick, N., Iceland, C., et al.
(2022). High-resolution surface water dynamics in Earth's small and medium-sized reservoirs.
*Scientific Reports*, 12.

Drusch, M., Del Bello, U., Carlier, S., et al. (2012). Sentinel-2: ESA's optical high-resolution
mission for GMES operational services. *Remote Sensing of Environment*, 120, 25–36.

Li, Y., Zhao, G., Allen, G. H., & Gao, H. (2023). Diminishing storage returns of reservoir
construction. *Nature Communications*, 14, 3203.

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
