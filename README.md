# Reservoirs of the Middle East and North Africa from space

### The water-surface area of fifteen major reservoirs, month by month from 2002, renewed every month

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25163967.svg)](https://doi.org/10.5281/zenodo.25163967)

**This month, in plain language (English and Arabic):** [STATUS.md](STATUS.md)

In October 2024, Al Massira, Morocco's second-largest reservoir, covered 5.6 km². In 2010–2015 it
had averaged 120 km². For four decades it had supplied drinking water to Casablanca, and more
recently Marrakech, and irrigation water to the Doukkala plain. By 2021 irrigation from it had been
stopped to save the water for the cities, and by the end of the 2018–2024 drought all but 5% of its
surface had gone. Then, in the winter of 2025–26, the rains came back. By November 2026 Al Massira
was back to its 2002–2021 average, and Al Wahda, the country's largest reservoir, had reached its
largest extent since 2002.

Iraq tells a similar story. Its five main reservoirs (Mosul, Tharthar, Haditha, Dukan
and Darbandikhan) together covered 1,810 km² in December 2025, two-thirds of their 2002–2021
average; a month earlier the Mosul reservoir had covered 91 km², a third of its average and the
lowest in 24 years. Eleven months later the five covered 2,767 km², 5% more than average.

These are the swings that matter most for water security in the region, and they are rarely
published as they happen. National agencies measure their reservoirs, but few release the records,
and almost none across borders. This study builds the record from satellites alone, the same way
for every reservoir: Landsat from 2002, Sentinel-2 from 2017, one record joined across the two, with
gaps from clouds and sensor faults filled by a tested correction. It is renewed every month.

![Water-surface area of fifteen reservoirs, 2002 to November 2026](outputs/figures/reservoir_areas.png)

## What the record shows

* **Morocco's drought emptied its reservoirs, and one wet winter refilled most of them.** Al Massira
  fell from 120 km² (2010–2015 average) to 5.6 km² in October 2024 and Bin El Ouidane to 7.5 km² in
  August 2024, both the lowest in the record. Over the winter of 2025–26 Bin El Ouidane went from
  12 to 36 km², its largest extent since 2002, and Al Wahda from 74 to 116 km², above anything since
  2002. Al Wahda's rise matches reports that the reservoir was close to full by June 2026
  ([Morocco World News, 2026](https://www.moroccoworldnews.com/2026/06/312863/moroccos-largest-dam-nears-full-capacity/)).
* **Iraq went through its lowest reservoir levels in two and a half decades in 2025.** Mosul,
  Dukan and Tharthar had their lowest years in 2025; Haditha fell in 2023 to 44% of its normal
  extent, as low as in the 2009 drought. The recovery in 2026 was just as broad: Dukan stood at 119%
  of its average over the past twelve months and Darbandikhan at 149%. Haditha, Mosul and Tharthar refilled more
  slowly and, over the twelve months to November 2026, were still 24%, 11% and 8% below average.
* **Tunisia's Sidi Salem has not recovered.** It was below its 2002–2021 average in ten of the
  eleven years since 2016, and between 2022 and 2025 it held at about 58% to 61% of its average.
  In November 2026 it was still 22% below average for the time of year.
* **Lake Assad, Syria's largest reservoir, had its lowest year in 2025** at 90% of its average.
  Its steep banks mean that a small change in area stands for a large change in volume.
* **The Nile reservoirs are full.** Lake Nasser has been above its 2002–2021 average every year
  since 2019 and stood 24% above it over the past twelve months. Sudan's Merowe follows the same
  sharp cycle each year: drawn down before the flood, then refilled within weeks.

![Where each reservoir stands now](outputs/figures/reservoirs_now.png)

## Change over two decades

Wet and dry years come in runs here, so a fall over a few years is not yet a trend. Tested over the
complete years 2002–2025, with the significance corrected for those runs (Yue and Wang, 2004), four
reservoirs have shrunk beyond their wet and dry spells and one has grown. Slopes are Theil–Sen
estimates (Sen, 1968), in percentage points of the reservoir's normal area per decade:

| Reservoir | Change per decade (90% range) | Significance after correction |
|---|---|---|
| Sidi Salem, Tunisia | −25 (−40 to −12) | p = 0.01 |
| Mosul, Iraq | −15 (−23 to −5) | p = 0.01 |
| Al Wahda, Morocco | −9 (−13 to −5) | p = 0.01 |
| Lake Assad, Syria | −3 (−4 to −1) | p = 0.01 |
| Merowe, Sudan | +5 (+2 to +8) | p = 0.01 |

Al Massira (−67 per decade), Bin El Ouidane (−25), Tharthar (−6) and Lake Nasser (+11) moved as
much or more, but in long wet and dry spells; once the runs are allowed for, their changes cannot be
told from chance (p = 0.16 to 0.53). Al Massira's collapse was a drought, not yet a trend, and the
2026 recovery, outside the test, is consistent with that; so is Al Wahda's record extent in 2026,
which a test ending in 2025 does not see. The other six show no clear change.

## Reservoirs and the water bill

The companion study, [Hidden drought and the water bill of the Middle East and North
Africa](https://github.com/Inesgas/mena-drought-risk-mapping), measures from GRACE and GRACE-FO how
much water each country's soils, aquifers and reservoirs lose in drought. GRACE weighs all stored
water at once. The reservoirs are part of what it weighs, so the two records are not independent;
but if both are right, the reservoirs should fall and rise with total storage, and where they move
together the reservoirs carry much of the swing that GRACE sees.

Reservoir area anomalies, summed over a country's reservoirs, against its GRACE storage anomalies
(2002–2024):

| Country | Reservoirs | Years | Annual r (90% range) | Annual r, trend removed | Monthly r |
|---|---|---|---|---|---|
| Morocco | 3 | 15 | 0.97 (0.94 to 0.99) | 0.90 | 0.95 |
| Iraq | 5 | 13 | 0.91 (0.71 to 0.96) | 0.92 | 0.65 |
| Tunisia | 1 | 18 | 0.78 (0.58 to 0.92) | 0.64 | 0.77 |
| Algeria | 1 | 12 | 0.76 (0.58 to 0.93) | 0.65 | 0.60 |
| Syria | 1 | 22 | 0.55 (0.34 to 0.74) | 0.37 | 0.46 |
| Sudan | 1 | 16 | 0.51 (0.06 to 0.79) | 0.15 | 0.10 |
| Iran | 2 | 22 | 0.10 (−0.18 to 0.38) | 0.67 | 0.13 |
| Egypt | 1 | 23 | 0.05 (−0.21 to 0.32) | 0.87 | 0.04 |

The ranges come from resampling whole years. With 12 to 23 years per country they are wide: only
Morocco and Iraq are firm, and Sudan's could be almost anything.

In Morocco and Iraq the reservoirs and total storage move almost as one: the storage that the
water bill counts in those countries rises and falls largely with their reservoirs. Egypt is the
instructive case. The long decline of its groundwater hides the link, and once that trend is
removed, Lake Nasser follows the year-to-year swings of the country's storage (r = 0.87). Iran
shows the same pattern more weakly. In Syria and Sudan a single reservoir on a river fed from
upstream says little about national storage. This agrees with Longuevergne et al. (2013), who found
reservoirs to dominate GRACE storage changes in the lower Nile and to weigh heavily in the
Tigris–Euphrates, where a reservoir's effect on GRACE can be up to twice its true volume because
the mass is concentrated in one place.

For Iraq the share can be put in km³. Where a radar altimeter has followed a reservoir for most of
the period, area and water level together give the change in stored volume (area fitted to level explains 99%
of the variance at Mosul and Tharthar). On twelve-month averages, from the high after the 2019 floods
to the low of 2023–24, Mosul and Tharthar alone lost 31 km³ (±0.1 km³ from refitting the area–level relation; offsets of a few centimetres
between successive Jason altimeters add at most a few tenths) while Iraq's total storage fell by 46
km³: the two reservoirs account for about two-thirds of the decline, and since GRACE can register a
concentrated mass at up to twice its size, possibly for most of what it recorded. Over the whole
Tigris–Euphrates basin, reservoirs took about 40% of the water regained after the 2019 floods
(Abdelmohsen et al., 2022), a share of the same order. This is a longer
span, and a different measure, than the water bill's 15 km³ for the 2021–22 drought itself, which
counts only the loss beyond the earlier trend. Year by year, over the years both reservoirs were
measured (2002 and 2008–2024), their combined volume follows Iraq's GRACE storage with r = 0.85. The
comparison stops in 2024, where the storage table of the companion study ends.

## Checked against satellite water levels

Water levels measured by radar altimeters are independent of the images used for area: NASA and the
US Department of Agriculture publish them for 11 of the 15 reservoirs (G-REALM; Birkett et al.,
2011), from the Jason satellites since 2002 at Lake Nasser, Tharthar, Mosul and Karkheh, from
Envisat in 2002–2010 and from Sentinel-3 since 2016–2018 elsewhere. A reservoir's level and area
are tied by its shape, so a sound area record must rise and fall with the level.

It does. Month by month, the rank correlation between area and level has a median of 0.94 over the
14 pairs of reservoir and altimeter: 0.99 at Tharthar and Haditha, 0.98 at Mosul, 0.96 at
Darbandikhan and Karkheh, 0.93 at Lake Assad, 0.91 at Lake Nasser. It is weaker at Dez with
Sentinel-3 (0.81), a narrow reservoir in a steep valley where the radar footprint also takes in the
banks, and at Beni Haroun (0.71), which is held almost full, so that its area barely changes. The
Sentinel-2 years agree as closely as the Landsat years (median 0.96 and 0.93). The gap correction raises the
agreement in 11 of the 13 Landsat comparisons (at Merowe by only 0.001), most at Tharthar (from 0.68 to 0.98) and Darbandikhan
(0.84 to 0.96), and lowers it in two (Dez with Sentinel-3, Karkheh with Envisat, by 0.02 and 0.03).

## How this relates to existing records

Reservoir area from satellites is an established field, including in this region. Landsat has
followed Mosul and Haditha through war and drought since the 1980s (Hasan et al., 2019); imagery and
altimetry together have tracked the Tigris–Euphrates reservoirs over 2018–2022 (Narin et al., 2025),
and Landsat, Sentinel-2 and Sentinel-1 the area, level and storage of Mosul, Dukan and Darbandikhan
over 2000–2025 (Mohammed, 2026);
and GRACE has shown how the basin's dams buffered the 2007–2018 drought and caught about 40% of the
water it regained in 2019 (Abdelmohsen et al., 2022). The Global Reservoir Surface Area Dataset
(Zhao and Gao, 2018) gives monthly area for more than 7,000 reservoirs from 1984 to 2020, from the
same Landsat water maps and with the gap correction used here; storage has been derived from it with
reservoir bathymetry (Li et al., 2023). Global Water Watch (Donchyts et al., 2022) publishes area and
storage for tens of thousands of reservoirs worldwide, and NASA's VIIRS reservoir product (VJ128C3)
gives monthly area, elevation and storage for 164 large reservoirs. Joining Landsat and Sentinel-2
into one monthly record, with gaps filled from the long-term water occurrence, was done for 32 lakes
and reservoirs by Schwatke et al. (2019), and harmonised Landsat–Sentinel-2 data now give sub-weekly
area across the United States (Yadav et al., 2025). Where volume is needed, those products, or the
altimetry-based volumes of DAHITI and Hydroweb, are the better source.

None of the methods used here is new. This record does something narrower. It follows the
reservoirs that matter most for drought in the Middle East and North Africa, one method for all of them, and keeps them current to last month, so
that it covers the 2026 recovery as well as the 2022–2025 crisis, which most research archives end
before. It joins Sentinel-2 to Landsat with a gap correction whose out-of-sample error is stated, sets
each reservoir against satellite water levels and GRACE water storage, turns area into volume where
a long altimetry record allows, tests the newer Dynamic World and Sentinel-1 water maps against the
Landsat record for arid-zone reservoirs, and reads alongside the drought outlook and the water bill
of the two companion studies.

## For drought plans and shared rivers

Reservoir storage is where a hydrological drought turns into decisions: irrigation allocations are
cut, drinking water is rationed, releases downstream are renegotiated. In integrated drought
management, which rests on monitoring and early warning, impact and risk assessment, and
mitigation, preparedness and response (WMO and GWP, Integrated Drought Management Programme), this
record belongs to the first pillar and is meant to serve the third.

* **Drought stages.** Drought plans often declare their stages from reservoir levels. The monthly
  status classes in `STATUS.md` rank each reservoir against the same month of 2002–2021, with a
  guard against measurement noise, so they can act as an independent and comparable stage indicator
  across countries whose official bulletins differ in method and timing, or are not published. Al
  Massira shows what is at stake: irrigation from it had already been stopped in 2021, and by
  October 2024 its surface was under 5% of its 2010–2015 average.
* **Shared rivers.** Mosul, Haditha, Tharthar and Lake Assad lie on the Tigris and the Euphrates;
  Merowe and Lake Nasser on the Nile. One method, open code and a monthly update give every riparian
  state the same baseline for discussing releases and drought-sharing, one that does not depend on
  any single country's data.
* **Storage is not supply in a long drought.** Morocco's National Programme for Drinking Water Supply
  and Irrigation 2020–2027, now budgeted at MAD 143 billion, combines new dams with desalination
  (Morocco World News, 2023). The record shows the limit of storage alone: after six years of drought Al
  Massira held almost no water, and it refilled in 2026 because the rain returned. Dams and
  desalination answer different risks, and a drought plan needs to know which reservoirs fail first.
* **Adaptation reporting.** Under the Paris Agreement, the UAE Framework for Global Climate Resilience
  sets a target of significantly reducing climate-induced water scarcity (decision 2/CMA.5), and the
  59 Belém Adaptation Indicators adopted in 2025 include the level of water stress accounting for
  climate hazards (UNFCCC, 2025). Reservoir anomalies against a fixed baseline are a monthly,
  comparable measure of how climate hazards reach water supply, which national adaptation plans can
  use for their drought component.

## How the record is built

**Outlines.** Each reservoir is outlined once from the JRC Global Surface Water occurrence map
(Pekel et al., 2016): the connected water body, at the reservoir's location, of all pixels that were
water in at least 5% of observations since 1984, widened by 500 m so that high stands are not cut off.
Where a reservoir is joined to its river, the outline includes the river reach inside the search
area; this adds a near-constant area and does not change the anomalies.

**Two satellite records.** From 2002 to 2021, water area comes from the JRC Monthly Water History,
built from every Landsat scene (30 m). From 2017, it comes from Sentinel-2 (Drusch et al., 2012)
through Dynamic World (Brown et al., 2022), Google's deep-learning land-cover product: a pixel is
water when its mean water probability over the month exceeds one half. Because Dynamic World can call
cloud and shadow water, pixels with a Sentinel-2 cloud probability of 40% or more are removed before
the month is averaged.

**Choosing how to detect water.** Four ways of measuring Sentinel-era water were compared with
Landsat over 2017–2021, in months Landsat saw almost entirely: a threshold on the modified
normalised difference water index (Xu, 2006) with the scene classification removing cloud
(Main-Knorn et al., 2017); Dynamic World; Sentinel-1 radar, which sees through cloud (backscatter
below −16 dB); and the optical index with radar filling cloudy months. Medians over the 15
reservoirs:

| Method | Difference from Landsat | Agreement of monthly anomalies (r) | Months usable |
|---|---|---|---|
| Dynamic World (used) | 2.0% | 0.98 | 100% |
| Water index (MNDWI) | 2.3% | 0.95 | 98% |
| Water index, radar in cloudy months | 2.3% | 0.95 | 100% |
| Sentinel-1 radar | 3.7% | 0.93 | 100% |

Dynamic World followed Landsat more closely at 9 of the 15 reservoirs, most of all where the water
index struggled: Lake Assad (r = 0.99 against 0.64), Tharthar (1.00 against 0.84) and Karkheh (0.98
against 0.86). It did less well at Merowe and Beni Haroun. Radar added nothing that the optical
records did not already give. Landsat is the reference here, not ground truth, so the comparison
measures agreement with the long record, not accuracy; that is why the record is also checked
against satellite water levels.

**Filling the gaps.** Landsat 7 has had stripes of missing data since 2003, and clouds hide parts of
many scenes. Leaving out every month that is not fully seen would throw away most of the record
before 2013; counting only what is seen would underestimate the area. Following the idea of Zhao and
Gao (2018), the water that is seen shows how far the water reached that month on the long-term
occurrence map. Unseen pixels at or above that occurrence are counted as water, and pixels that are
rarely water are never filled. The correction was tested on the 32 months of 2017–2021, at 13
reservoirs, in which Landsat saw only part of a reservoir while Sentinel-2 saw all of it:

| | Median error | Median absolute error | Within 10% |
|---|---|---|---|
| Seen area only | −17.4% | 17.4% | 28% |
| Corrected, shoreline at the 2nd percentile (used) | −0.2% | 2.8% | 75% |
| Corrected, 5th percentile | −2.1% | 3.2% | 78% |
| Corrected, 10th percentile | −3.3% | 3.5% | 75% |
| Corrected, 20th percentile | −4.2% | 5.5% | 69% |

Chosen one reservoir at a time on the other twelve only, the correction keeps the same error
(2.8%, bias −0.2%), so the choice is not tuned to the test. Months in which less than half of the
reservoir was seen are left out. Even so, the record is thinner before 2013: 61% of the months in
which the reservoirs were operating survive in 2002–2012, against 82% in 2013–2021.

**One record from two satellites.** Over the months both observed well, Landsat and Sentinel-2 differ
by a median of 0.5% (Tharthar) to 5.8% (Merowe). The Sentinel-2 areas are put on the Landsat scale
with one factor per reservoir, the median ratio of the two (0.96 to 1.06), so that the record runs
on from 2022 without a jump. A ratio keeps the size of the month-to-month changes, which a fitted
line would shrink.

**Removing misclassified months.** A month is removed when, after the reservoir's own seasonal cycle
is taken out, it lies far below or above both of its neighbours: more than 15% of the reservoir's
typical area beyond the two months before and the two after. Large reservoirs do not lose that much
water and regain it within weeks, and such months are scenes spoilt by haze, shadow or glint. This
removes 57 months, under 2% of the record, most of them Landsat months at Al Massira when it was
nearly empty and at Darbandikhan, in mountains with frequent cloud and deep shadow. At Merowe,
drawn down each summer and refilled by the Nile flood within weeks, fast changes are real, so only
months under half or over twice both neighbours are removed there.

**Normal for the time of year.** Anomalies are measured against each reservoir's normal for the
calendar month over 2002–2021. Because cloudy winter months are missing more often in the early
years, the normal is not a plain average by month: a level for every year and an offset for every
month are fitted together, and the normal is the average year's level plus the month's offset. This
moves anomalies by a median of 0.7 percentage points, and by 3.5 at Haditha.

Merowe enters the record from 2009, once it was filled, and Beni Haroun from 2012.

## How far the results can be trusted

* **Area is not volume.** The record measures surface area. Where banks are steep, as at Lake Assad,
  Dez and Karkheh, a large loss of volume barely changes the area; where they are shallow, as at
  Haditha and Al Massira, the area changes sharply. Comparisons between reservoirs are best made in
  anomalies, not in km².
* **The latest month is provisional.** It cannot yet be checked against the month after it, and
  Sentinel-2 scenes can arrive late. Each update takes the two latest months again.
* **Small changes are within the noise.** After 2021 the record rests on Sentinel-2 put on the
  Landsat scale; the two differ by 0.5% to 5.8% depending on the reservoir. A change smaller than
  that is reported as near normal and drawn in grey.
* **Some outlines include river reaches.** At Lake Assad, Merowe and Mosul the outline takes in the
  river where it joins the reservoir. This adds a near-constant area, so percentage changes there
  are somewhat smaller than the reservoir's own.
* **Cloud and terrain.** The mountain reservoirs of Iraq and Iran are seen less often in winter, and
  their records are noisier.
* **No gauge data.** The record uses no national measurements. Satellite water levels support it
  at 11 reservoirs (above), and published reports agree where they exist: Al Massira was reported at
  about 2% of capacity at its low and about 42% after the recovery
  ([Le360](https://en.le360.ma/economy/moroccos-second-largest-dam-makes-a-strong-comeback-with-11-billion-cubic-meters-in-storage_PBXPBUY7TVBAZAH7EYR4MEN2IM/)),
  and Al Wahda close to its maximum level in June 2026. Volumes are estimated only where a long
  altimetry record exists.
* **Fifteen reservoirs are not every reservoir.** They are the largest stores in eight countries.
  Palestine, Jordan and Lebanon, whose reservoirs are small, and Saudi Arabia, Libya and the Gulf
  states, which rely on groundwater and desalination, are not yet covered.

## Data

* `STATUS.md`: this month's status of every reservoir, in English and Arabic. Each is classed by
  where the month falls among the same month in 2002–2021 (under the 10th percentile well below
  normal, 10th to 30th below, 30th to 70th near, and so on upwards), and any change smaller than
  its measurement noise counts as near normal.
* `data/reservoirs.csv`: the fifteen reservoirs, their reference points and the first year used.
* `data/areas_monthly.csv`: water area, share seen and occurrence histograms per reservoir, source
  and month.
* `outputs/tables/area_series.csv`: the joined, corrected monthly record with anomalies.
* `outputs/tables/area_summary.csv`: averages, lowest months and years, the last twelve months.
* `outputs/tables/gap_correction_check.csv`, `source_agreement.csv`, `spikes_removed.csv`: the checks
  above.
* `data/altimetry_levels.csv`: monthly satellite water levels (G-REALM) for 11 reservoirs.
* `outputs/tables/altimetry_check.csv`: area against water level, by reservoir and altimeter.
* `outputs/tables/volume_series.csv`, `volume_check.csv`: volume change from area and level, and the
  comparison with Iraq's GRACE storage.
* `outputs/tables/method_check.csv`: the comparison of water-detection methods.
* `outputs/tables/storage_check.csv`: the comparison with GRACE storage.
* `outputs/tables/trend_check.csv`: change over 2002–2025 by reservoir.

Sources and credit. Landsat water maps: JRC Global Surface Water v1.4 (Pekel et al., 2016; EC
JRC/Google). Sentinel-2 water: Dynamic World V1 (Brown et al., 2022; CC BY 4.0) with the Sentinel-2
cloud-probability layer; contains modified Copernicus Sentinel data (2015–2026). The radar comparison
uses Sentinel-1, also modified Copernicus Sentinel data. Water levels: G-REALM, USDA Foreign
Agricultural Service and NASA (Birkett et al., 2011). GRACE: JPL mascons RL06.3Mv04 (Watkins et al.,
2015; Wiese et al., 2023); GRACE land data are available at https://grace.jpl.nasa.gov, supported by
the NASA MEaSUREs Program. Third-party data remain under their providers' terms.

## References

Abdelmohsen, K., Sultan, M., Save, H., Abotalib, A. Z., Yan, E., & Zahran, K. H. (2022). Buffering the
impacts of extreme climate variability in the highly engineered Tigris Euphrates river system.
*Scientific Reports*, 12, 4178.

Birkett, C. M., Reynolds, C., Beckley, B., & Doorn, B. (2011). From research to operations: the
USDA global reservoir and lake monitor. In S. Vignudelli et al. (Eds.), *Coastal Altimetry*
(pp. 19–50). Springer.

Brown, C. F., Brumby, S. P., Guzder-Williams, B., et al. (2022). Dynamic World, near real-time
global 10 m land use land cover mapping. *Scientific Data*, 9, 251.

Donchyts, G., Winsemius, H., Baart, F., Dahm, R., Schellekens, J., Gorelick, N., Iceland, C., et al.
(2022). High-resolution surface water dynamics in Earth's small and medium-sized reservoirs.
*Scientific Reports*, 12.

Drusch, M., Del Bello, U., Carlier, S., et al. (2012). Sentinel-2: ESA's optical high-resolution
mission for GMES operational services. *Remote Sensing of Environment*, 120, 25–36.

Hasan, M., Moody, A., Benninger, L., & Hedlund, H. (2019). How war, drought, and dam management impact
water supply in the Tigris and Euphrates Rivers. *Ambio*, 48, 264–279.

Li, Y., Zhao, G., Allen, G. H., & Gao, H. (2023). Diminishing storage returns of reservoir
construction. *Nature Communications*, 14, 3203.

Longuevergne, L., Wilson, C. R., Scanlon, B. R., & Crétaux, J. F. (2013). GRACE water storage
estimates for the Middle East and other regions with significant reservoir and lake storage.
*Hydrology and Earth System Sciences*, 17, 4817–4830.

Main-Knorn, M., Pflug, B., Louis, J., Debaecker, V., Müller-Wilm, U., & Gascon, F. (2017). Sen2Cor for
Sentinel-2. *Proceedings of SPIE*, 10427, 1042704.

Mohammed, N. (2026). Satellite record of surface area, level and storage change for the Mosul, Dukan
and Darbandikhan reservoirs, Iraq (2000–2025). Zenodo, doi:10.5281/zenodo.24378957.

Morocco World News (2023, 9 May). King Mohammed VI instructs government to invest $14.3 billion
additional budget to address water crisis.

Narin, O. G., Lindenbergh, R., & Abdikan, S. (2025). Temporal analysis of reservoirs, lakes, and rivers
in the Euphrates–Tigris basin from multi-sensor data between 2018 and 2022. *Remote Sensing*, 17,
2913.

Pekel, J.-F., Cottam, A., Gorelick, N., & Belward, A. S. (2016). High-resolution mapping of global
surface water and its long-term changes. *Nature*, 540, 418–422.

Schwatke, C., Scherer, D., & Dettmering, D. (2019). Automated extraction of consistent time-variable
water surfaces of lakes and reservoirs based on Landsat and Sentinel-2. *Remote Sensing*, 11, 1010.

Sen, P. K. (1968). Estimates of the regression coefficient based on Kendall's tau. *Journal of the
American Statistical Association*, 63, 1379–1389.

UNFCCC (2023). Decision 2/CMA.5, Global goal on adaptation (UAE Framework for Global Climate
Resilience). UNFCCC (2025). Belém Adaptation Indicators, adopted at CMA 7.

Watkins, M. M., Wiese, D. N., Yuan, D.-N., Boening, C., & Landerer, F. W. (2015). Improved methods for
observing Earth's time variable mass distribution with GRACE using spherical cap mascons. *Journal
of Geophysical Research: Solid Earth*, 120, 2648–2671.

Wiese, D. N., Yuan, D.-N., Boening, C., Landerer, F. W., & Watkins, M. M. (2023). JPL GRACE and
GRACE-FO Mascon Ocean, Ice, and Hydrology Equivalent Water Height CRI Filtered, RL06.3Mv04. PO.DAAC.
https://doi.org/10.5067/TEMSC-3JC634

WMO and GWP. Integrated Drought Management Programme.
https://wmo.int/activities/integrated-drought-management-programme-idmp/integrated-drought-management-programme

Xu, H. (2006). Modification of normalised difference water index (NDWI) to enhance open water
features in remotely sensed imagery. *International Journal of Remote Sensing*, 27, 3025–3033.

Yue, S., & Wang, C. (2004). The Mann-Kendall test modified by effective sample size to detect trend
in serially correlated hydrological series. *Water Resources Management*, 18, 201–218.

Yadav, A., Zhang, S., Zhao, B., Allen, G. H., Pearson, C., Huntington, J., Holman, K., McQuillan, K., &
Gao, H. (2025). Mapping reservoir water surface area in the contiguous United States using the
high-temporal Harmonized Landsat and Sentinel (HLS) data at a sub-weekly time scale. *Geophysical
Research Letters*, 52, e2024GL114046.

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
area, 2002 to the present*. Zenodo. https://doi.org/10.5281/zenodo.25163967

The text, figures and derived results are licensed under
[Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) (see
[LICENSE-CONTENT.md](LICENSE-CONTENT.md)); the code is under the [MIT licence](LICENSE). Both
require the copyright notice to be kept. Citation metadata is in [CITATION.cff](CITATION.cff).

Dr. Ines Gasmi works on climate adaptation and resilience, drought management and agricultural
science, and on turning satellite and climate data into evidence for policy.

Dr. Ines Gasmi · [ines-gasmi.netlify.app](https://ines-gasmi.netlify.app)
