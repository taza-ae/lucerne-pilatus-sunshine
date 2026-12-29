# Reproduce the release

[Study](../README.md) · [Methods](method.md) · [Inputs](../src/sources.json) · [Source credits](../NOTICE.md)

## Read or audit offline

Open `public/index.html` in a modern browser. Keep the files in `public/` together so that the links to downloadable tables and graphics work. The language switch and calculations run locally.

Run the following commands from the repository root. They require Python 3.9 or later. The original run used Python 3.9. Leave assertions enabled.

```sh
python3 -B check.py
python3 -B compare.py --start 2025-12-25 --end 2025-12-30
```

The first command recalculates the daily, monthly and winter tables from the input calendar, checks every threshold row and reconstructs the run boundaries independently. It checks input digests and both windows of the surface model. It does not change the release. The second command prints a summary for the selected dates. Neither requires external packages or a network connection.

Use `shasum -a 256 -c SHA256SUMS` on macOS or `sha256sum -c SHA256SUMS` on Linux to verify all distributed files before rebuilding. The checksum list excludes itself.

## Rebuild the tables and artwork

Use a working copy. These commands replace the generated content in that copy. The analysis reads the five fixed files in `src/`. The optional site build starts from the same inputs.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python analysis.py
python terrain.py
python figure.py
python calendar_chart.py
python build.py
python check.py
```

The station tables require only the standard library. NumPy and pyproj support the map and profile. The two figure commands regenerate the nine SVG files. Pre-rendered PNGs are included. Run the browser steps below to regenerate the PNGs, then rebuild the page to copy the translated charts into its download folder.

## Optional browser checks

The scripts were tested with Node.js 26 and Playwright 1.62.1 using Chromium. The following commands use an isolated local installation. To use an existing Chromium binary, set `BROWSER_BIN` to its path instead of downloading one.

```sh
npm install --no-save --no-package-lock playwright@1.62.1
npx playwright install chromium
node render.cjs
python build.py
node qa.cjs
```

The renderer checks text boundaries and overlap before writing 2,400 × 2,400 PNGs. Installed fonts, rendering engines and compression libraries can change image bytes. Use the release checksums for the original files. For new renders, verify the values and review the graphics visually. The browser tests exercise the page offline with ten viewport widths, JavaScript disabled for a fallback pass and all 560 comparison settings against the prepared table.

## Fetch a fresh source snapshot

Original source files are hosted by MeteoSwiss and the Copernicus DEM archive. This step is optional and requires network access. Review [usage and attribution](../NOTICE.md) before redistribution.

```sh
python -m pip install -r requirements-extract.txt
python extract.py --web tmp/fresh
diff -ru src tmp/fresh
```

The extractor reads current and historical MeteoSwiss CSVs, selecting the station and parameter fields and matching the 902 dates. It requests byte ranges for the historical files and for two adjacent cloud-optimised elevation tiles. It checks the expected file layout and stops on missing dates, duplicates, unexpected source formats or incomplete responses.

Source archives change. A new snapshot can differ from this release, especially as the historical files grow and the recent records roll into the historical series. Review the available date coverage and inspect the differences before modifying the selection or the byte range. A difference in compressed surface bytes can be checked against the uncompressed hashes in `src/sources.json`.

For a local extraction, put the six CSVs and two GeoTIFFs in one directory using the basenames from the [manifest](../src/sources.json). Then use `python extract.py --local /path/to/source-files tmp/fresh-local`. The input directory and output directory must be distinct. Do not replace the archived input files to reproduce the published edition.
