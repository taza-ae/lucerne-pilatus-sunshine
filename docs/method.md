# Two station records, one calendar

[Story](../README.md) · [Daily pairs](../public/days.csv) · [Exact inputs](../src/sources.json) · [Reproduction](reproduce.md) · [Attribution](../NOTICE.md)

## Selection

**Source: MeteoSwiss** · SwissMetNet daily aggregates. This release uses only the dates from 1 December through the last day of February in each winter starting from 2016 to 2025. Winter 2016/17 starts on 1 December 2016 and ends on 28 February 2017. The final winter ends on 28 February 2026. The two additional dates are 29 February 2020 and 29 February 2024.

The [raw selection](../src/measurements.csv) contains four columns retained from the station archives. The key is the station identifier and source date. The code reads the date in `reference_timestamp` as supplied and never shifts it into another time zone. This timestamp labels an aggregate, not an instantaneous midnight observation. All 902 expected dates have both measurements at both stations. The script rejects duplicates, unexpected dates and missing values. A reported zero is an observation.

| Identifier | Source name | Elevation | Latitude | Longitude | WIGOS |
|---|---|---:|---:|---:|---|
| LUZ | Luzern | 454 m | 47.036439 | 8.301022 | 0-20000-0-06650 |
| PIL | Pilatus | 2,105 m | 46.978869 | 8.252256 | 0-20000-0-06659 |

The current [station metadata](../src/stations.csv) locate the stations. They do not establish the full history of instrument changes, relocations or exposure at each site. This study makes no trend estimate.

## Daily table

The units in the [MeteoSwiss metadata](../src/parameters.csv) determine how the two source variables are handled.

| Field in days.csv | Meaning |
|---|---|
| `date` | Date from the published daily record, in ISO format |
| `winter_start` | Calendar year of December for that winter |
| `luz_min`, `pil_min` | Daily sunshine duration, in integer minutes, from `sre000d0` |
| `pil_minus_luz_min` | Signed difference in minutes. Positive means longer sunshine on Pilatus. |
| `luz_reported_pct`, `pil_reported_pct` | Source integers from `sremaxdv`, relative duration. No percentage is inferred from the minutes. |
| `both_zero` | 1 when both instruments report 0 minutes, otherwise 0 |
| `luz_zero_pil_6h` | 1 when LUZ = 0 minutes and PIL ≥360 minutes, otherwise 0 |
| `pil_zero_luz_6h` | 1 when PIL = 0 minutes and LUZ ≥360 minutes, otherwise 0 |
| `source` | Provider attribution |

A zero relative percentage coincided with positive minutes on 14 days in Lucerne and 16 on Pilatus. The counts use the minutes directly.

## Totals and sequences

[Winters](../public/winters.csv) and [months](months.csv) use inclusive `start` and `end` fields. The winter table also reports `winter_start`. Fields ending in `_total_min` sum the daily minutes or signed differences. Fields ending in `_zero` count days with zero recorded minutes at the indicated station or both stations. The group of three `luz_zero_pil_*` cases can be reconstructed with the shared `both_zero` count, `luz_zero_pil_1_to_359` and `luz_zero_pil_6h`. The reverse threshold has its own column. The `luz_longer`, `pil_longer` and `equal` fields partition all dates.

The [68 runs](runs.csv) use the default condition `luz_zero_pil_6h = 1`. A run is maximal within this study if the date before its start and the date after its end are absent or fail the condition. Even when the last day of February and first day of December both qualify, the calendar interruption splits them. The first and last dates are inclusive. Runs touching a winter boundary could extend outside the observed season.

## Sensitivity

The [560 comparisons](sensitivity.csv) use 14 periods × 2 station orders × 4 caps × 5 thresholds. Periods include the complete sample, three pooled calendar months and ten individual winters. The rows overlap, so do not add them.

1. Filter the period. `all` spans all 902 pairs. `m12`, `m01` and `m02` pool December, January and February respectively. A four-digit year indicates the start of one winter.
2. Select dates with `first` station minutes ≤ `cap_min`, chosen from 0, 15, 30 and 60. The resulting count is `eligible`. The unfiltered count is `days`.
3. Compare `other` station minutes to `hours` × 60. The threshold ranges from 4 to 8 hours in one-hour increments. A day qualifies at the exact threshold.
4. The fields `other_zero`, `other_middle` and `other_at_least` partition the eligible dates. The middle group is strictly above zero and below the threshold. `other_median_min` is the median over all eligible dates, including zero readings.

The main count divided by all days is 118/902, or 13.1%. Divided by Lucerne zero days it is 118/327, or 36.1%. These describe different populations. Repeated weather patterns can produce runs, limiting the usefulness of an independent daily trial model. We make no probabilistic forecast.

## Surface profile

The [input manifest](../src/sources.json) records two windows of the 2021 [Copernicus DEM GLO-30](https://registry.opendata.aws/copernicus-dem/) meeting at latitude 47° N. Coordinates are WGS84. The tiles supply point samples one arcsecond apart. A digital surface model can include buildings and trees.

| Source tile | First column | First row | Width | Height |
|---|---:|---:|---:|---:|
| N47 E008 | 640 | 3,315 | 720 | 285 |
| N46 E008 | 640 | 0 | 720 | 195 |

Indexes start at zero. In `src/surface.f32.zlib` the northern window precedes the southern one. The uncompressed data consist of 480 rows of 720 little-endian 32-bit floating point samples, west to east, with the first row at 47 + 285/3600 degrees north. The leftmost column is at 8 + 640/3600 degrees east.

The WGS84 geodesic between the published coordinates is 7,396.878 metres. The [profile](../terrain.py) samples the nearest cell at the two endpoints and 249 equally spaced intermediate positions. Several samples may use the same point. The nearest cells return about 454.51 m and 2,067.55 m. Station heights in the article come from MeteoSwiss. The surface colours saturate at the ends of the legend. Map aspect and scale use ground spacing at the centre. Shading uses a smoothed surface and artificial illumination. The profile uses the unsmoothed surface.

The [separate WorldDEM terms](../NOTICE.md) apply to terrain and its derivatives. The satellite layer has no role in calculating sunshine.
