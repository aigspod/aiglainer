"""Real weather for the maps and globes: ERA5 on a 1.5 degree grid, from WeatherBench 2's public bucket, plus Natural Earth's coastline.
Writes data/weather.npz (temperature at 2 m and cloud cover, one byte a cell) and data/land.json. Run once; both are committed.

    python projects/sky/videos/globe/extract_weather.py            (needs numcodecs)

ERA5: Copernicus Climate Change Service, CC BY 4.0 ("Contains modified Copernicus Climate Change Service information"). Natural Earth: public domain.
"""
import datetime as dt, json, os, urllib.request
import numcodecs
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ZARR = 'https://storage.googleapis.com/weatherbench2/datasets/era5/1959-2023_01_10-6h-240x121_equiangular_with_poles_conservative.zarr'
LAND = 'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson'
WHEN = ['2020-06-01T18'] + [f'2020-07-{d:02d}T12' for d in (3, 4, 5, 8)] + ['2020-01-24T18']      # the paper's dates; July 3 is the Friday of its Fig. 3


def get(url):
    return urllib.request.urlopen(url, timeout=60).read()


def field(name, when):
    k = int((dt.datetime.fromisoformat(when + ':00') - dt.datetime(1959, 1, 1)).total_seconds() // 21600)
    raw = numcodecs.Blosc().decode(get(f'{ZARR}/{name}/{k // 8}.0.0'))
    return np.frombuffer(raw, '<f4').reshape(8, 240, 121)[k % 8].T          # latitude, longitude


lat = np.frombuffer(numcodecs.Blosc().decode(get(f'{ZARR}/latitude/0')), '<f8')
out = {}
for w in WHEN:
    t, cl = field('2m_temperature', w) - 273.15, field('total_cloud_cover', w)
    if lat[0] < lat[-1]:
        t, cl = t[::-1], cl[::-1]                                             # north first
    out['t' + w[5:7] + w[8:10]] = np.clip((t + 60) * 2.4, 0, 255).astype(np.uint8)      # -60 to 46 C
    out['c' + w[5:7] + w[8:10]] = np.clip(cl * 255, 0, 255).astype(np.uint8)
np.savez_compressed(os.path.join(HERE, 'data', 'weather.npz'), **out)
rings = [[[round(x, 1), round(y, 1)] for x, y in poly[0]] for f in json.loads(get(LAND))['features'] for poly in ([f['geometry']['coordinates']] if f['geometry']['type'] == 'Polygon' else f['geometry']['coordinates'])]
json.dump([r for r in rings if len(r) > 7], open(os.path.join(HERE, 'data', 'land.json'), 'w'), separators=(',', ':'))
print({k: (int(v.min()), int(v.max())) for k, v in out.items()}, len(rings), 'coastlines')
