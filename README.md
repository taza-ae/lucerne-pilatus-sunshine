# Six days of sunshine on Pilatus, zero minutes in Lucerne

**Taza Research · Central Switzerland · 902 winter days at two MeteoSwiss stations**

[Explore the days](https://taza.ae/research/satellite/lucerne-pilatus-sunshine/) · [Auf Deutsch](docs/de/README.md) · [En français](docs/fr/README.md) · [Daily CSV](public/days.csv) · [For editors](docs/press.md) · [Credits](NOTICE.md)

On Christmas Eve 2025, the weather stations at Lucerne and Pilatus agreed. Both reported zero minutes of sunshine. On Christmas Day, the Lucerne instrument still registered zero. The one on Pilatus counted **7 hours 20 minutes**.

For the next five days, Lucerne stayed at zero. The Pilatus instrument added another 37 hours 24 minutes. By the evening of 30 December, the two stations, only **7.4 km apart**, had recorded a difference of **44 hours 44 minutes** in six days.

Then the gap almost disappeared. On 31 December, Lucerne recorded 6 hours 16 minutes and Pilatus 7 hours 30 minutes. The stations were 74 minutes apart.

![Daily sunshine in minutes from 21 to 31 December 2025, with the six consecutive days highlighted](public/main.png)

[Download the chart](public/main.png) · [Vector artwork](public/main.svg) · [German](docs/de/main.png) · [French](docs/fr/main.png)

## If Lucerne records zero, what happens higher up?

The Christmas week is memorable. A more common outcome is that **both instruments record zero**.

Across ten complete winters, Lucerne recorded zero minutes of sunshine on 327 days. On those dates the Pilatus instrument recorded zero on 150 days, less than six hours but more than zero on 59, and at least six hours on 118. The median across those 327 mountain readings was just **23 minutes**.

| Sunshine at Lucerne | Pilatus 0 min | Pilatus 1–359 min | Pilatus ≥6 h | All |
|---|---:|---:|---:|---:|
| 0 min | 150 | 59 | **118** | 327 |
| 1–359 min | 50 | 298 | 115 | 463 |
| ≥6 h | **0** | 4 | 108 | 112 |
| **All** | **200** | **361** | **341** | **902** |

Read across the first row to answer the question about Lucerne. Read down the first column to reverse it. **None of the 200 days with zero minutes on Pilatus had six hours in Lucerne.** That still leaves 50 days when the lower station recorded some sunshine and the upper one recorded none.

## One unusual week, 68 separate runs

We looked for consecutive calendar dates with zero minutes in Lucerne and at least six hours on Pilatus. The 118 qualifying dates formed **68 separate runs**. The only six-day run was 25–30 December 2025. The next longest lasted five days, 19–23 January 2017.

![Ten rows of daily observations, with the six consecutive orange strips in December 2025 in the final row](docs/calendar.png)

[Calendar PNG](docs/calendar.png) · [SVG](docs/calendar.svg) · [German](docs/de/calendar.png) · [French](docs/fr/calendar.png) · [Every run](docs/runs.csv)

The last winter did not have the most qualifying days. In 2016/17, Pilatus reached six hours on **23 of the 36** days Lucerne recorded zero minutes. In 2025/26, the same denominator of 36 gave **15** qualifying days. The concentration of dates in a single week made the later winter stand out.

| Winter | Paired dates | Zero in Lucerne | Zero at both stations | Zero in Lucerne and ≥6 h on Pilatus |
|---|---:|---:|---:|---:|
| 2016/17 | 90 | 36 | 10 | 23 |
| 2017/18 | 90 | 49 | 25 | 14 |
| 2018/19 | 90 | 27 | 19 | 5 |
| 2019/20 | 91 | 19 | 6 | 10 |
| 2020/21 | 90 | 39 | 22 | 5 |
| 2021/22 | 90 | 21 | 8 | 9 |
| 2022/23 | 90 | 33 | 16 | 11 |
| 2023/24 | 91 | 29 | 15 | 7 |
| 2024/25 | 90 | 38 | 15 | 19 |
| 2025/26 | 90 | 36 | 14 | 15 |
| **Total** | **902** | **327** | **150** | **118** |

[Winter totals](public/winters.csv) · [Monthly totals](docs/months.csv)

## The day Lucerne led by four hours

On 7 February 2022, Lucerne registered 467 minutes and Pilatus 215. That **252-minute advantage** was the largest for Lucerne in the study. The largest difference in the other direction was 616 minutes on 25 February 2018, with Lucerne at zero.

Across all 902 pairs, Lucerne recorded more sunshine on **199** days, Pilatus on **547** and the stations tied on **156**. On six of the tied dates both instruments had positive readings. A tie in daily duration gives no information about whether the sunshine occurred at the same time.

## Why the unit and the threshold matter

The source has two fields for sunshine. On 14 January 2019 the Lucerne station reports **0%** and **2 minutes** for the same day. Both are integers. Counting zero percentages as zero minutes would wrongly add 14 days in Lucerne and 16 on Pilatus. We use the duration field for every comparison.

Six hours is a reporting choice. Keep the same 327 days in Lucerne and change the minimum duration at Pilatus.

| Minimum at Pilatus | 4 h | 5 h | 6 h | 7 h | 8 h |
|---|---:|---:|---:|---:|---:|
| Days out of 327 | 136 | 129 | 118 | 100 | 29 |

Across the ten Decembers, Pilatus reached six hours on 59 of 153 Lucerne zero days. January gave 36 of 101 and February 23 of 73. The opportunity for a long day of sunshine changes with the season. An absolute number of minutes and a proportion of possible sunshine answer different questions.

Use the [interactive comparison](https://taza.ae/research/satellite/lucerne-pilatus-sunshine/#compare) or [all 560 settings](docs/sensitivity.csv) to select the period, reverse the stations or allow up to 15, 30 or 60 minutes at the first station. Each row reports its own denominator.

## What the satellite layer adds

MeteoSwiss lists the Lucerne station at 454 m above sea level and Pilatus at 2,105 m. The difference is **1,651 m**. The 7.4 km distance is measured between the published coordinates along the WGS84 ellipsoid.

![Shaded Copernicus terrain and the two MeteoSwiss stations. The line links their coordinates.](public/relief.png)

[Explore the surface profile](https://taza.ae/research/satellite/lucerne-pilatus-sunshine/#relief) · [Map PNG](public/relief.png) · [Map SVG](public/relief.svg) · [Map terms](NOTICE.md)

The map and profile use the 2021 Copernicus GLO-30 digital surface model. The nearest elevation sample to the Pilatus coordinates is about **2,068 m**. That sample describes a point on a grid. For station height we use the published instrument location, 2,105 m. The shading is simulated to make the relief visible.

The stations measured the sunshine. Neither their daily totals nor this surface model can tell us when a cloud layer formed, whether there was fog, or how much of a difference came from altitude. These are two locations and ten winters. The counts describe these observations and cannot predict tomorrow’s conditions or establish a climate trend.

## Check a date in under a minute

Download the repository. Python 3.9 or newer is enough for the following checks. They run offline and leave the source files untouched.

```sh
python3 check.py
python3 compare.py
python3 compare.py --start 2025-12-25 --end 2025-12-30
python3 compare.py --first pil
python3 compare.py --cap 15 --hours 7 --format matches > selected.csv
```

The six-day command gives 2,684 minutes on Pilatus. Use `--format eligible` to keep every date that clears the first filter, including those that miss the second. Dates outside December, January and February are absent. Output from `--format matches` includes only dates meeting both inclusive thresholds. The default JSON reports the baseline population, direction, eligible dates, conditional median and count.

| Purpose | Files |
|---|---|
| Read the original fields | [1,804 observations](src/measurements.csv) · [Stations](src/stations.csv) · [Parameter definitions](src/parameters.csv) |
| Inspect every published number | [Daily pairs](public/days.csv) · [Winters](public/winters.csv) · [Months](docs/months.csv) · [Runs](docs/runs.csv) · [Sensitivity](docs/sensitivity.csv) |
| Check sources and transformations | [Methods and field definitions](docs/method.md) · [Manifest](src/sources.json) · [Input checksums](INPUTS.sha256) |
| Rebuild the charts and interactive | [Reproduction steps](docs/reproduce.md) · [Release checksums](SHA256SUMS) |

## Citation and reuse

[Taza Research (taza.ae)](https://taza.ae/) (2026). *Daily winter sunshine at Lucerne and Pilatus, Switzerland, 2016/17 to 2025/26*. Version 1.0.0. [Study and visualisations](https://taza.ae/research/satellite/lucerne-pilatus-sunshine/) · [Citation file](CITATION.cff)

**Source: MeteoSwiss** · SwissMetNet LUZ and PIL. The station data, analysis and sunshine charts are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please retain the source, credit Taza Research for the analysis and indicate changes. Code is under MIT.

The elevation samples, relief and terrain profile have [separate terms](NOTICE.md). The map was produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30. Retain these notices and pass on the [licence obligations](NOTICE.md). No endorsement is implied.
