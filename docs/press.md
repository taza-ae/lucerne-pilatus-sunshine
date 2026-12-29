# For editors

[Interactive comparison](https://taza.ae/research/satellite/lucerne-pilatus-sunshine/) · [All 902 pairs](../public/days.csv) · [Source and rights](../NOTICE.md)

## A six-day lead

Between 25 and 30 December 2025, the Pilatus weather station in Switzerland measured 44 hours 44 minutes of sunshine. The station at Lucerne, 7.4 km away, recorded zero minutes. On 31 December the difference dropped to 74 minutes. Taza Research compared daily MeteoSwiss readings across ten winters.

## The question behind the comparison

On the 327 winter dates when Lucerne recorded zero minutes, Pilatus reached at least six hours on 118 days. More often, on 150 of the 327 dates, the mountain station also recorded zero. The other 59 days were in between. These comparisons concern two sensors, not an entire city or mountain range.

## Reusable artwork

The first two rows are sunshine charts under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Each PNG measures 2,400 × 2,400 pixels. For the map in the last row, retain the separate [WorldDEM notices and obligations](../NOTICE.md). Each edition has its credits inside the artwork.

| Illustration | English | Deutsch | Français |
|---|---|---|---|
| December and the 327 days | [PNG](../public/main.png) · [SVG](../public/main.svg) | [PNG](de/main.png) · [SVG](de/main.svg) | [PNG](fr/main.png) · [SVG](fr/main.svg) |
| All ten winters on one calendar | [PNG](calendar.png) · [SVG](calendar.svg) | [PNG](de/calendar.png) · [SVG](de/calendar.svg) | [PNG](fr/calendar.png) · [SVG](fr/calendar.svg) |
| Station locations and relief | [PNG](../public/relief.png) · [SVG](../public/relief.svg) | [PNG](de/relief.png) · [SVG](de/relief.svg) | [PNG](fr/relief.png) · [SVG](fr/relief.svg) |

### Credit for the sunshine illustrations

Taza Research · [Lucerne and Pilatus, ten winters of sunshine](https://taza.ae/research/satellite/lucerne-pilatus-sunshine/) · Source: MeteoSwiss · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

If you adapt the graphic, say what changed. Please retain the source, attribution and licence link. Avoid suggesting endorsement by the original data providers.

## Verify the story before publication

| Check | What to look for |
|---|---|
| Six days | In [days.csv](../public/days.csv) select 25–30 December 2025. The Pilatus values are 440, 448, 448, 448, 450 and 450 minutes. Lucerne has six zeroes. |
| Longest run | Sort [runs.csv](runs.csv) by `days`. One six-day run, one five-day run. |
| Reverse example | On 7 February 2022 Lucerne recorded 467 minutes and Pilatus 215. |
| Reporting choice | In [sensitivity.csv](sensitivity.csv) filter `period=all`, `first=luz` and `cap_min=0`. The number reaching seven hours on Pilatus is 100. |
| Sensor height | The [stations](../src/stations.csv) are at 454 m and 2,105 m above sea level. The relief grid is a separate product. |

Sunshine duration comes from ground stations. The satellite layer shows elevations. A zero daily total cannot establish darkness, persistent fog or a specific cause. Do not add both stations’ hours as a measure of simultaneous sunshine. Missing readings were not treated as zero. The sample contains each December, January and February from winter 2016/17 through winter 2025/26. It excludes December 2026.
