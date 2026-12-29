"""Match two daily station reports, preserving reported zero and missing values."""
import csv
from datetime import datetime,timedelta
from itertools import product
from statistics import median

from extract import ROOT, SRC, STATIONS, days, sha, write

WEB, DOC = ROOT/'public', ROOT/'docs'
HUB = 'https://taza.ae/research/satellite/lucerne-pilatus-sunshine/'
GIT = 'https://github.com/taza-ae/lucerne-pilatus-sunshine'
CREDIT = 'Source: MeteoSwiss'
PERIODS = ['all','m12','m01','m02']+[str(y) for y in range(2016,2026)]
CAPS = (0,15,30,60)
HOURS = (4,5,6,7,8)


def read(name):
    with (SRC/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))


def verify():
    for line in (ROOT/'INPUTS.sha256').read_text().splitlines():
        code,path = line.split('  ')
        if sha((ROOT/path).read_bytes())!=code:
            raise ValueError('Input changed: '+path)


def station_pairs():
    obs = {}
    for row in read('measurements.csv'):
        site = row['station_abbr']
        d = datetime.strptime(row['reference_timestamp'],'%d.%m.%Y %H:%M').date()
        if (site,d) in obs or site not in STATIONS:
            raise ValueError('Unexpected or duplicate station date')
        mins,pct = row['sre000d0'],row['sremaxdv']
        # Empty fields are missing. Do not silently turn them into zeroes.
        if mins=='' or pct=='':
            raise ValueError('Missing value. This edition expects complete station pairs.')
        assert 0<=int(mins)<1440 and 0<=int(pct)<=100
        obs[site,d] = int(mins),int(pct)
    out = []
    for d in days():
        a,ap = obs.pop(('LUZ',d))
        b,bp = obs.pop(('PIL',d))
        winter = d.year - (d.month<3)
        out.append(dict(date=d.isoformat(),winter_start=winter,luz_min=a,pil_min=b,
                        pil_minus_luz_min=b-a,luz_reported_pct=ap,pil_reported_pct=bp,
                        both_zero=int(a==b==0),luz_zero_pil_6h=int(a==0 and b>=360),
                        pil_zero_luz_6h=int(b==0 and a>=360),source=CREDIT))
    assert len(out)==902 and not obs
    return out


def group(all_dates,period):
    if period=='all':
        return all_dates
    if str(period).startswith('m'):
        return [r for r in all_dates if r['date'][5:7]==period[1:]]
    return [r for r in all_dates if r['winter_start']==int(period)]


def runs(rows,key='luz_zero_pil_6h'):
    out = []
    prev = None
    for r in rows:
        d = datetime.fromisoformat(r['date']).date()
        if r[key]:
            if prev!=d-timedelta(days=1):
                out.append(dict(first=r['date'],last=r['date'],days=0,luz_sum_min=0,pil_sum_min=0,source=CREDIT))
            prev = d
            out[-1]['days'] += 1
            out[-1]['last'] = r['date']
            for k in ('luz','pil'):
                out[-1][k+'_sum_min'] += r[k+'_min']
    return out


def aggregate(rows):
    a = [r['luz_min'] for r in rows]
    b = [r['pil_min'] for r in rows]
    return dict(start=rows[0]['date'],end=rows[-1]['date'],days=len(rows),
                luz_total_min=sum(a),pil_total_min=sum(b),pil_minus_luz_total_min=sum(b)-sum(a),
                luz_zero=a.count(0),pil_zero=b.count(0),both_zero=sum(r['both_zero'] for r in rows),
                luz_zero_pil_1_to_359=sum(x==0 and 0<y<360 for x,y in zip(a,b)),
                luz_zero_pil_6h=sum(r['luz_zero_pil_6h'] for r in rows),
                pil_zero_luz_6h=sum(r['pil_zero_luz_6h'] for r in rows),
                luz_longer=sum(x>y for x,y in zip(a,b)),equal=sum(x==y for x,y in zip(a,b)),
                pil_longer=sum(x<y for x,y in zip(a,b)),source=CREDIT)


def stats(series,period='all',first='luz',cap=0,hours=6):
    second = 'pil' if first=='luz' else 'luz'
    population = group(series,period)
    others = [r[second+'_min'] for r in population if r[first+'_min']<=cap]
    n = len(others)
    count = sum(v>=60*hours for v in others)
    zeros = others.count(0)
    return dict(period=period,first=first,cap_min=cap,other=second,hours=hours,
                days=len(population),eligible=n,other_zero=zeros,other_middle=n-zeros-count,
                other_at_least=count,other_median_min=median(others) if n else '',source=CREDIT)


def make():
    verify()
    x = station_pairs()
    winters = [dict(winter_start=y,**aggregate(group(x,y))) for y in range(2016,2026)]
    months = [aggregate([r for r in x if r['date'].startswith(key)]) for key in sorted(set(r['date'][:7] for r in x))]
    changes = [stats(x,*args) for args in product(PERIODS,('luz','pil'),CAPS,HOURS)]
    streaks = runs(x)
    assert len(changes)==560 and len(months)==30 and all(r['eligible'] for r in changes)
    assert max(r['days'] for r in streaks)==6
    WEB.mkdir(exist_ok=True)
    DOC.mkdir(exist_ok=True)
    for folder,name,rows in [(WEB,'days',x),(WEB,'winters',winters),(DOC,'months',months),
                             (DOC,'sensitivity',changes),(DOC,'runs',streaks)]:
        write(folder/(name+'.csv'),rows)
    return x, winters


if __name__=='__main__':
    rows,_ = make()
    print(aggregate(rows))
    print(max(runs(rows),key=lambda r:r['days']))
