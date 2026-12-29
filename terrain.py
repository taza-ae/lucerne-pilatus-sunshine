"""Georeference a satellite surface mosaic and draw a scale-aware coloured relief."""
from base64 import b64encode
import json
import struct
import zlib
import numpy as np
from pyproj import Geod

from extract import SRC, W, H, NORTH, WEST, sha
from analysis import read

GEO = Geod(ellps='WGS84')
STEPS = 250
BANDS = (425,500,675,900,1200,1450,1700,1910,2130)
RAMP = ('275C6B','427981','72A094','95B092','B8BD8A','DBC392','DCA676','E2CAC3','FAF7F2')
CREDIT = ('produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 '
          'provided under COPERNICUS by the European Union and ESA; all rights reserved.')
NOTICE = ('The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability '
          'for any use of the Copernicus WorldDEM-30.')
LICENSE = 'https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf'
DOI = 'https://doi.org/10.5270/ESA-c5d3d65'
REGISTRY = 'https://registry.opendata.aws/copernicus-dem/'


def grid():
    raw = zlib.decompress((SRC/'surface.f32.zlib').read_bytes())
    meta = json.loads((SRC/'sources.json').read_text())
    assert sha(raw)==meta['sha256_little_endian_float32']
    return np.frombuffer(raw,'<f4').reshape(H,W)


def position(lon,lat):
    return (lon-WEST)*3600,(NORTH-lat)*3600


def station_points():
    return [(float(r['station_coordinates_wgs84_lon']),float(r['station_coordinates_wgs84_lat'])) for r in read('stations.csv')]


def transect(a):
    city,top = station_points()
    az,_,distance = GEO.inv(*city,*top)
    places = [city]+GEO.npts(*city,*top,STEPS-1)+[top]
    points = []
    for j,(lon,lat) in enumerate(places):
        col,row = position(lon,lat)
        assert 0<=round(col)<W and 0<=round(row)<H
        h = float(a[round(row),round(col)])
        points.append([round(j/STEPS*distance,3),round(col+.5,4),round(row+.5,4),round(h,2)])
    return points


def spacing():
    lon,lat = WEST+W/7200,NORTH-H/7200
    dx = GEO.inv(lon,lat,lon+1/3600,lat)[2]
    dy = GEO.inv(lon,lat,lon,lat+1/3600)[2]
    return dx,dy


def smooth(h):
    p = np.pad(h,((0,0),(1,1)),mode='edge')
    x = (p[:,:-2]+2*p[:,1:-1]+p[:,2:])/4
    p = np.pad(x,((1,1),(0,0)),mode='edge')
    return (p[:-2,:]+2*p[1:-1,:]+p[2:,:])/4


def palette():
    colours = np.asarray([list(bytes.fromhex(c)) for c in RAMP])
    levels = np.linspace(BANDS[0],BANDS[-1],32)
    rgb = np.asarray([np.interp(levels,BANDS,c) for c in colours.T]).T
    scales = np.linspace(.51,1.18,8)
    return np.clip(np.rint(rgb[:,None,:]*scales[None,:,None]),0,255).astype('u1').reshape(-1,3)


def shade(a):
    # Simulated illumination for relief only, unrelated to the measured sunshine.
    dx,dy = spacing()
    ht = smooth(a).astype('f8')
    sy,sx = np.gradient(ht,dy,dx)
    light = (0.54*sx+0.47*sy+0.70)/np.sqrt(1+sx*sx+sy*sy)
    value = np.clip(1+.72*(light-.70),.51,1.18)
    brightness = np.rint((value-.51)/.67*7).astype('u1')
    band = np.rint(31*np.clip((a-BANDS[0])/(BANDS[-1]-BANDS[0]),0,1)).astype('u1')
    return band*8+brightness


def picture(a):
    def chunk(tag,b):
        return struct.pack('>I',len(b))+tag+b+struct.pack('>I',zlib.crc32(tag+b)&0xffffffff)
    labels = shade(a)
    raw = b''.join(b'\x00'+row.tobytes() for row in labels)
    png = (b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,3,0,0,0))
           +chunk(b'PLTE',palette().tobytes())+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b''))
    return 'data:image/png;base64,'+b64encode(png).decode('ascii')


def payload():
    a = grid()
    dx,dy = spacing()
    return dict(image=picture(a),points=transect(a),km_px=1000/dx,display_h=round(H*dy/dx,3))


if __name__=='__main__':
    a = grid()
    line = transect(a)
    print('Minimum / maximum',a.min(),a.max(),'metres')
    print('Relative to top left corner',line[0],line[-1])
    print('Point separation',spacing(),'metres')
