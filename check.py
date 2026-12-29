"""Replay every published comparison without importing the production tabulator."""
import csv
import hashlib
import json
from datetime import date, datetime, timedelta
from itertools import product
from pathlib import Path
from statistics import median
from xml.etree import ElementTree
import zlib

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError('Assertions are required. Run python without -O.')


def table(path):
    with (ROOT / path).open(encoding='utf8', newline='') as f:
        rows = list(csv.DictReader(f))
    assert rows and all(None not in row and None not in row.values() for row in rows)
    if not path.startswith('src/'):
        assert all(row['source'] == 'Source: MeteoSwiss' for row in rows)
    return rows


def sha(blob):
    return hashlib.sha256(blob).hexdigest()


def check_files():
    for line in (ROOT / 'INPUTS.sha256').read_text().splitlines():
        digest, name = line.split('  ')
        assert sha((ROOT / name).read_bytes()) == digest, name
    meta = json.loads((ROOT / 'src/sources.json').read_text())
    raster = zlib.decompress((ROOT / 'src/surface.f32.zlib').read_bytes())
    assert len(raster) == 720 * 480 * 4
    assert sha(raster) == meta['sha256_little_endian_float32']
    i = 0
    for crop in meta['surface_windows']:
        j = i + 4 * crop['width'] * crop['height']
        assert sha(raster[i:j]) == crop['sha256_little_endian_float32']
        i = j
    assert i == len(raster)
    assert sha((ROOT / 'src/measurements.csv').read_bytes()) == meta['measurements_sha256']
    for folder in ('public', 'docs/de', 'docs/fr'):
        credit = ' '.join(ElementTree.parse(ROOT / folder / 'relief.svg').getroot().itertext())
        assert 'produced using Copernicus WorldDEM-30' in credit and 'all rights reserved' in credit
        assert 'do not incur any liability' in credit
    print('Inputs, both GLO-30 windows and map notices verified.')


def daily():
    first, stop = date(2016, 12, 1), date(2026, 3, 1)
    dates = [first + timedelta(days=d) for d in range((stop - first).days)]
    dates = [d for d in dates if d.month in (1, 2, 12)]
    data = {}
    for r in table('src/measurements.csv'):
        stamp = datetime.strptime(r['reference_timestamp'], '%d.%m.%Y %H:%M')
        k = stamp.date(), r['station_abbr']
        assert stamp.hour == stamp.minute == 0 and k not in data
        data[k] = int(r['sre000d0']), int(r['sremaxdv'])
    assert len(dates) == 902 and set(data) == set(product(dates, ('LUZ', 'PIL')))
    raw = table('public/days.csv')
    assert [r['date'] for r in raw] == [d.isoformat() for d in dates]
    result = {}
    for d, r in zip(dates, raw):
        (a, ar), (b, br) = data[d, 'LUZ'], data[d, 'PIL']
        winter = d.year if d.month == 12 else d.year - 1
        assert [int(r[k]) for k in ('winter_start', 'luz_min', 'pil_min', 'pil_minus_luz_min',
                                    'luz_reported_pct', 'pil_reported_pct', 'both_zero',
                                    'luz_zero_pil_6h', 'pil_zero_luz_6h')] == [
            winter, a, b, b - a, ar, br, a == b == 0, a == 0 and b >= 360, b == 0 and a >= 360
        ], d
        result[d] = (a, b)
    assert [sum(m > 0 and pct == 0 for (d, s), (m, pct) in data.items() if s == station)
            for station in ('LUZ', 'PIL')] == [14, 16]
    assert sum(a > b for a, b in result.values()) == 199
    assert sum(a == b for a, b in result.values()) == 156
    assert sum(a < b for a, b in result.values()) == 547
    assert max((b - a, d.isoformat()) for d, (a, b) in result.items()) == (616, '2018-02-25')
    assert min((b - a, d.isoformat()) for d, (a, b) in result.items()) == (-252, '2022-02-07')
    assert result[date(2025, 12, 31)] == (376, 450)
    print('1,804 station observations matched to 902 expected winter dates.')
    return result


def summaries(pairs):
    for path, nrows in (('public/winters.csv', 10), ('docs/months.csv', 30)):
        rows = table(path)
        covered = []
        assert len(rows) == nrows
        for r in rows:
            left, right = date.fromisoformat(r['start']), date.fromisoformat(r['end'])
            assert left.day == 1 and (right + timedelta(days=1)).day == 1
            if 'winter_start' in r:
                assert (left.year, left.month, right.year, right.month) == (
                    int(r['winter_start']), 12, int(r['winter_start']) + 1, 2)
            else:
                assert (left.year, left.month) == (right.year, right.month)
            days = [left + timedelta(days=j) for j in range((right - left).days + 1)]
            covered += days
            values = [pairs[d] for d in days]
            x, y = zip(*values)
            want = dict(days=len(days), luz_total_min=sum(x), pil_total_min=sum(y),
                        pil_minus_luz_total_min=sum(y)-sum(x), luz_zero=x.count(0), pil_zero=y.count(0),
                        both_zero=values.count((0, 0)), luz_zero_pil_1_to_359=sum(a == 0 and 1 <= b <= 359 for a, b in values),
                        luz_zero_pil_6h=sum(a == 0 and b >= 360 for a, b in values),
                        pil_zero_luz_6h=sum(b == 0 and a >= 360 for a, b in values),
                        luz_longer=sum(a > b for a, b in values), equal=sum(a == b for a, b in values),
                        pil_longer=sum(a < b for a, b in values))
            assert all(int(r[k]) == v for k, v in want.items()), (left, want, r)
        assert covered == list(pairs)
    print('10 winter and 30 monthly summaries verified, including two leap days.')


def thresholds(pairs):
    periods = {'all': list(pairs.values())}
    for d, pair in pairs.items():
        periods.setdefault(d.strftime('m%m'), []).append(pair)
        y = (d - timedelta(days=70)).year
        periods.setdefault(str(y), []).append(pair)
    unseen = set(product(periods, ('luz', 'pil'), (0, 15, 30, 60), (4, 5, 6, 7, 8)))
    assert len(unseen) == 560
    for r in table('docs/sensitivity.csv'):
        p, s, cap, h = r['period'], r['first'], int(r['cap_min']), int(r['hours'])
        unseen.remove((p, s, cap, h))
        i = int(s == 'pil')
        assert r['other'] == ('luz' if i else 'pil')
        q = [x[1-i] for x in periods[p] if x[i] <= cap]
        assert [int(r[k]) for k in ('days', 'eligible', 'other_zero', 'other_middle', 'other_at_least')] == [
            len(periods[p]), len(q), q.count(0), sum(0 < v < 60 * h for v in q), sum(v >= 60 * h for v in q)
        ], (p, s, cap, h)
        assert float(r['other_median_min']) == median(q)
    assert not unseen
    print('All 560 threshold comparisons and conditional medians verified.')


def streaks(pairs):
    # Identify starts and ends by membership on adjacent calendar dates.
    one = timedelta(days=1)
    selected = {d for d, (a, b) in pairs.items() if a == 0 and b >= 360}
    first = sorted(d for d in selected if d-one not in selected)
    last = sorted(d for d in selected if d+one not in selected)
    rows = table('docs/runs.csv')
    assert len(selected) == 118 and len(rows) == len(first) == len(last) == 68
    for r, a, b in zip(rows, first, last):
        assert (r['first'], r['last']) == (a.isoformat(), b.isoformat())
        assert int(r['days']) == (b-a).days + 1 and int(r['luz_sum_min']) == 0
        assert int(r['pil_sum_min']) == sum(pairs[d][1] for d in selected if a <= d <= b)
    assert [(r['first'], r['last'], int(r['pil_sum_min'])) for r in rows if int(r['days']) >= 6] == [
        ('2025-12-25', '2025-12-30', 2684)]
    print('Verified 68 runs and one six-day stretch, totalling 44 h 44 min on Pilatus.')


if __name__ == '__main__':
    check_files()
    matches = daily()
    summaries(matches)
    thresholds(matches)
    streaks(matches)
