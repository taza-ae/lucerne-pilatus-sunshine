"""Query the release CSV with Python alone. Dates use the MeteoSwiss daily labels."""
import argparse
import csv
from datetime import date
import json
from pathlib import Path
from statistics import median
import sys


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--start', type=date.fromisoformat, default=date(2016, 12, 1), metavar='YYYY-MM-DD')
    p.add_argument('--end', type=date.fromisoformat, default=date(2026, 2, 28), metavar='YYYY-MM-DD')
    p.add_argument('--first', choices=('luz', 'pil'), default='luz', help='Station subject to a maximum')
    p.add_argument('--cap', type=int, default=0, help='Maximum minutes at the first station (inclusive)')
    p.add_argument('--hours', type=int, default=6, help='Minimum hours at the other station (inclusive)')
    p.add_argument('--format', choices=('json', 'eligible', 'matches'), default='json',
                   help='Print a JSON summary or write selected rows to stdout as CSV')
    a = p.parse_args()
    if a.start > a.end or a.start < date(2016, 12, 1) or a.end > date(2026, 2, 28):
        p.error('Select dates in chronological order within 2016-12-01 to 2026-02-28.')
    if not (0 <= a.cap <= 1440 and 1 <= a.hours <= 24):
        p.error('The upper limit is 0 to 1,440 minutes. The lower limit is 1 to 24 hours.')
    other = 'pil' if a.first == 'luz' else 'luz'
    with (Path(__file__).parent / 'public' / 'days.csv').open(encoding='utf8', newline='') as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        days = [r for r in reader if a.start <= date.fromisoformat(r['date']) <= a.end]
    if not days:
        p.error('No winter observations in this interval. Choose dates in December, January or February.')
    eligible = [r for r in days if int(r[a.first + '_min']) <= a.cap]
    matches = [r for r in eligible if int(r[other + '_min']) >= 60 * a.hours]
    if a.format != 'json':
        writer = csv.DictWriter(sys.stdout, fields, lineterminator='\n')
        writer.writeheader()
        writer.writerows(eligible if a.format == 'eligible' else matches)
        return
    values = [int(r[other + '_min']) for r in eligible]
    out = dict(first_winter_date=days[0]['date'], last_winter_date=days[-1]['date'],
               winter_days=len(days), first=a.first, cap_min=a.cap, other=other, hours=a.hours,
               eligible=len(eligible), other_zero=values.count(0), other_at_least=len(matches),
               other_middle=sum(0 < v < 60 * a.hours for v in values),
               other_median_min=median(values) if values else None,
               other_sum_min_on_matches=sum(int(r[other + '_min']) for r in matches),
               source='Source: MeteoSwiss')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
