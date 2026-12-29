# Where the observations and the map come from

**Taza Research · Lucerne and Pilatus · Edition 1.0.0 · 29 December 2026**

[Open the comparison](https://taza.ae/research/satellite/lucerne-pilatus-sunshine/) · [Source manifest](src/sources.json) · [Input checksums](INPUTS.sha256) · [Licence by component](LICENSE)

## Sunshine and station metadata

**Source: MeteoSwiss** · SwissMetNet, stations LUZ and PIL. [Official collection](https://data.geo.admin.ch/api/stac/v1/collections/ch.meteoschweiz.ogd-smn) · [Terms of use](https://opendatadocs.meteoswiss.ch/general/terms-of-use) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Taza Research selected December, January and February of the ten winters beginning in 2016 through 2025, matched station records by the source date, and calculated daily differences, totals and runs. Fields carried over from MeteoSwiss include duration in minutes, the integer percentage of possible sunshine, the station identifiers, the published heights and the coordinates. The selected data are stored as UTF-8 CSV files with comma separators. The date of the input snapshot is 29 December 2026. The source archives may change.

- [Luzern, historical](https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/luz/ogd-smn_luz_d_historical.csv) · [Luzern, recent](https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/luz/ogd-smn_luz_d_recent.csv)
- [Pilatus, historical](https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/pil/ogd-smn_pil_d_historical.csv) · [Pilatus, recent](https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/pil/ogd-smn_pil_d_recent.csv)
- [Station metadata](https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/ogd-smn_meta_stations.csv) · [Parameter definitions](https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/ogd-smn_meta_parameters.csv)

The station tables, original analysis, accompanying prose and sunshine graphics are available under CC BY 4.0. Keep the source acknowledgements, link the licence, identify changes and do not imply endorsement. The study code is under the MIT licence. The name and logo identify the publisher. Reuse should not imply a partnership.

### Suggested credit for a sunshine chart

Taza Research, [Lucerne and Pilatus, ten winters of daily sunshine](https://taza.ae/research/satellite/lucerne-pilatus-sunshine/). Source: MeteoSwiss, SwissMetNet LUZ and PIL. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

German and French editions use the local names of the data provider, “Quelle: MeteoSchweiz” and “Source: MétéoSuisse”.

## Separate licence for the terrain

The 2021 Copernicus DEM GLO-30 digital surface model supplies geographic context. [Dataset DOI](https://doi.org/10.5270/ESA-c5d3d65) · [Copernicus Digital Elevation Model on the Registry of Open Data on AWS](https://registry.opendata.aws/copernicus-dem/), accessed 29 December 2026 · [Official Copernicus WorldDEM-30 licence, particularly Article 6](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf#page=23)

The sunshine licence does **not** cover the digital surface model, the surface profile or any terrain layer. This includes the embedded map in the web page, the data behind it and the PNG and SVG relief maps in all languages. The relief is derived from the two tile windows identified in the [manifest](src/sources.json). Taza Research combined the windows, sampled a geodesic profile and applied elevation colours and simulated shading. These are separate from the MeteoSwiss measurements.

For the supplied elevation samples in `src/surface.f32.zlib`

> © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

For adapted relief graphics, terrain profiles and derived layers

> produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

For both original and adapted material

> The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30.

Anyone redistributing these materials must preserve and pass on the applicable notices and the obligations of Article 6 to subsequent users. Do not suggest official endorsement. The original licensors retain their rights.
