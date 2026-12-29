"""Read official MeteoSwiss daily aggregates and two Copernicus GLO-30 windows."""
import argparse
import csv
from datetime import date,datetime,timedelta
import hashlib
import io
import json
from pathlib import Path
import struct
import urllib.request
import zlib

ROOT = Path(__file__).resolve().parent
SRC = ROOT/'src'
SMN = 'https://data.geo.admin.ch/ch.meteoschweiz.ogd-smn/'
SMN_API = 'https://data.geo.admin.ch/api/stac/v1/collections/ch.meteoschweiz.ogd-smn'
GLO = 'https://copernicus-dem-30m.s3.amazonaws.com/'
STATIONS = ('LUZ','PIL')
PARAMS = ('sre000d0','sremaxdv')
START,STOP = 2016,2026
WINDOWS = ((47,640,3315,720,285),(46,640,0,720,195))
W,H = 720,480
# Point samples, 1/3600 degree, with row zero at 47 + 285/3600 degrees.
WEST,NORTH = 8+640/3600,47+285/3600


def days():
    for y in range(START,STOP):
        d = date(y,12,1)
        while d<date(y+1,3,1):
            yield d
            d += timedelta(days=1)


def write(path,rows,fields=None):
    with path.open('w',encoding='utf-8',newline='') as f:
        writer = csv.DictWriter(f,fields or rows[0].keys(),lineterminator='\n',extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_web(url,interval=None):
    headers = {'Range':'bytes='+interval} if interval else {}
    request = urllib.request.Request(url,headers=headers)
    with urllib.request.urlopen(request,timeout=60) as r:
        if interval:
            if r.status!=206:
                raise ValueError('Expected partial content (HTTP 206)')
            if not interval.startswith('-'):
                assert r.headers['Content-Range'].startswith('bytes '+interval+'/')
        if int(r.headers.get('Content-Length',0))>8500000:
            raise ValueError('Unexpectedly large response')
        return r.read()


def parse_csv(raw):
    return list(csv.DictReader(io.StringIO(raw.decode('cp1252')),delimiter=';'))


def metadata(dest,folder):
    def get(name):
        filename = f'ogd-smn_meta_{name}.csv'
        raw = (folder/filename).read_bytes() if folder else read_web(SMN+filename)
        return parse_csv(raw)
    stations = [r for r in get('stations') if r['station_abbr'] in STATIONS]
    fields = ['station_'+c for c in ('abbr','name','canton','wigos_id','dataowner','height_masl',
                                      'coordinates_wgs84_lat','coordinates_wgs84_lon','exposition_en','url_en')]
    assert len(stations)==2
    write(dest/'stations.csv',sorted(stations,key=lambda r:r['station_abbr']),fields)
    params = [r for r in get('parameters') if r['parameter_shortname'] in PARAMS]
    assert len(params)==2
    write(dest/'parameters.csv',sorted(params,key=lambda r:r['parameter_shortname']))


def daily(dest,folder):
    out = []
    eligible = set(days())
    for key in STATIONS:
        seen = set()
        for part in ('historical','recent'):
            name = key.lower()
            filename = f'ogd-smn_{name}_d_{part}.csv'
            link = SMN+name+'/'+filename
            if folder:
                raw = (folder/filename).read_bytes()
            elif part=='historical':
                # Read only the heading and the recent tail. Drop the partial first line.
                top = read_web(link,'0-1300').splitlines()[0]
                tail = read_web(link,'-730000').splitlines()[1:]
                raw = b'\n'.join([top]+tail)
            else:
                raw = read_web(link)
            for r in parse_csv(raw):
                stamp = datetime.strptime(r['reference_timestamp'],'%d.%m.%Y %H:%M')
                if stamp.date() not in eligible:
                    continue
                assert stamp.hour==stamp.minute==0 and r['station_abbr']==key
                assert stamp.date() not in seen
                seen.add(stamp.date())
                out.append({k:r[k] for k in ('station_abbr','reference_timestamp',*PARAMS)})
        if seen!=eligible:
            raise ValueError('Missing expected source dates. Review the historical and recent archives.')
    write(dest/'measurements.csv',sorted(out,key=lambda r:(r['station_abbr'],datetime.strptime(r['reference_timestamp'],'%d.%m.%Y %H:%M'))))


def tile_name(z):
    return f'Copernicus_DSM_COG_10_N{z}_00_E008_00_DEM'


def tile_url(z):
    name = tile_name(z)
    return GLO+name+'/'+name+'.tif'


def surface(z,c,r,w,h,folder):
    import rasterio
    from rasterio.io import MemoryFile
    from rasterio.windows import Window
    def collect(ds):
        assert ds.crs.to_epsg()==4326 and ds.shape==(3600,3600)
        assert ds.tags()['AREA_OR_POINT']=='Point' and ds.dtypes==('float32',)
        x,y = ds.xy(r,c)
        assert abs(x-(8+c/3600))<1e-10 and abs(y-(z+1-r/3600))<1e-10
        block = ds.read(1,window=Window(c,r,w,h))
        assert block.shape==(h,w) and block.min()>300 and block.max()<3000
        return block.astype('<f4').tobytes()
    if folder:
        with rasterio.open(folder/(tile_name(z)+'.tif')) as ds:
            return collect(ds)
    url = tile_url(z)
    header = read_web(url,'0-16383')
    if header[:4]!=b'II*\x00':
        raise ValueError('Expected little-endian classic TIFF')
    def unpack(fmt,i):
        return struct.unpack_from('<'+fmt,header,i)
    base, = unpack('I',4)
    tags = {k:(t,n,p) for k,t,n,p in (unpack('HHII',base+2+12*i) for i in range(unpack('H',base)[0]))}
    assert tags[322][2]==tags[323][2]==1024
    assert tags[324][:2]==tags[325][:2]==(4,16)
    offsets,counts = (unpack('16I',tags[k][2]) for k in (324,325))
    ids = [i*4+j for i in range(r//1024,(r+h-1)//1024+1) for j in range(c//1024,(c+w-1)//1024+1)]
    assert len(ids)==2 and max(ids)==min(ids)+1
    start,end = offsets[ids[0]]-4,offsets[ids[1]]+counts[ids[1]]+3
    assert 16384<start<end<50000000 and end-start<5500000
    with MemoryFile() as mem:
        mem.write(header)
        mem.seek(start)
        mem.write(read_web(url,f'{start}-{end}'))
        with mem.open() as ds:
            return collect(ds)


def fetch(dest,folder=None):
    dest.mkdir(exist_ok=True,parents=True)
    metadata(dest,folder)
    daily(dest,folder)
    inputs = {'station_metadata':SMN+'ogd-smn_meta_stations.csv',
              'parameter_metadata':SMN+'ogd-smn_meta_parameters.csv',
              'daily_files':[SMN+key+'/'+f'ogd-smn_{key}_d_{part}.csv'
                             for key in ('luz','pil') for part in ('historical','recent')],
              'measurements_sha256':sha((dest/'measurements.csv').read_bytes()),
              'surface_windows':[]}
    raw = b''
    for z,c,r,w,h in WINDOWS:
        grid = surface(z,c,r,w,h,folder)
        inputs['surface_windows'].append(dict(url=tile_url(z),column=c,row=r,width=w,height=h,
                                               sha256_little_endian_float32=sha(grid)))
        raw += grid
        print('GLO-30',z,len(grid),sha(grid))
    inputs['sha256_little_endian_float32'] = sha(raw)
    (dest/'surface.f32.zlib').write_bytes(zlib.compress(raw,9))
    (dest/'sources.json').write_text(json.dumps(inputs,indent=2)+'\n')
    print('Source table',inputs['measurements_sha256'])
    print('Combined surface',sha(raw))


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--web',action='store_true')
    mode.add_argument('--local',type=Path)
    p.add_argument('destination',type=Path)
    args = p.parse_args()
    fetch(args.destination,args.local)
