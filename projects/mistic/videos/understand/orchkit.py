"""orchkit: the orchestra seated like a map (our picture), for `understand` and its shorts. Light paper look.

FIELDS: name -> 45 x 90 array in [-1, 1] (schematic, never data): ocean (warm equatorial Pacific), rain (wet centre, dry Indonesia),
        wind (weaker trades), base (zero)
seats(c, x, y, w, a, field, k, t): chairs as dots on a map, height SEAT_H * w; k scales the field's tint; t makes players breathe
sheets(c, x, y, w, a, vals, t, gap, lift, labels): the surface and three air layers as tilted sheets, surface at the bottom
slip(c, x, y, s, rot, a, up): a paper slip with an up or down arrow;  cloud: a small rain cloud"""
import functools, json
import numpy as np
from mistickit import *

HERE = os.path.dirname(os.path.abspath(__file__))
HOT, CHILL, WET, GUST = '#d9641e', '#2f7fc0', '#1f8f6a', '#8a5fa8'
LAND = np.array([[ch == '#' for ch in r] for r in json.load(open(os.path.join(HERE, 'data', 'land.json')))['rows']])
LON, LAT = np.meshgrid(2 + 4 * np.arange(90), 88 - 4 * np.arange(45))
J0, J1 = 5, 38                                   # rows shown: 68N to 60S
SEAT_H = (J1 - J0) / 90


def _g(lon, lat, sx, sy):
    return np.exp(-((LON - lon) / sx) ** 2 - ((LAT - lat) / sy) ** 2)


_ocean = np.clip(1.15 * _g(225, 0, 42, 8) * ~LAND, 0, 1)
_rain = np.clip(1.1 * _g(200, 2, 26, 8) - 1.0 * _g(122, 2, 24, 11), -1, 1)
_wind = np.clip(_g(178, 0, 24, 8) + .5 * _g(215, -12, 24, 6), 0, 1)
FIELDS = dict(base=0 * _ocean, ocean=_ocean, rain=_rain, wind=_wind)
TINT = dict(ocean=(HOT, CHILL), rain=(WET, '#b08a4a'), wind=(GUST, CHILL), base=(HOT, CHILL))


def seat_xy(lon, lat, x, y, w):
    return x + lon / 360 * w, y + (90 - 4 * J0 - lat) / 4 / 90 * w


@functools.lru_cache(maxsize=64)
def _buckets(field):
    """Seat points (unit map width 900) grouped by rounded field strength and land/sea, so a frame needs few draw calls."""
    f, out = FIELDS[field], {}
    for j in range(J0, J1):
        for i in range(90):
            key = (int(round(f[j, i] * 8)), bool(LAND[j, i]), (i * 7 + j * 13) % 3 if abs(f[j, i]) > .06 else 0)
            out.setdefault(key, []).append(skia.Point(10 * i + 5, 10 * (j - J0) + 5))
    return list(out.items())


def seats(c, x, y, w, a=1.0, field='base', k=1.0, t=0.0, sheet=False):
    if a <= 0:
        return
    hot, cold = TINT[field]
    c.save(); c.translate(x, y); c.scale(w / 900, w / 900)
    if sheet:
        rrect(c, -8, -8, 916, 900 * SEAT_H + 16, 10, fill='#fffdf7', fa=.9 * a, stroke='faint', sw=2, a=a)
    for (b, land, ph), pts in _buckets(field):
        v = b / 8 * k * (1 + .10 * math.sin(2.2 * t + 2.1 * ph))
        base = '#b3a88f' if land else '#dcd5c5'
        colr = mix(base, hot if v > 0 else cold, min(1, abs(v)) ** .7) if abs(v) > .02 else base
        p = skia.Paint(AntiAlias=True, Color=col(colr, a), StrokeWidth=5.2 + 4.6 * min(1.2, abs(v)), StrokeCap=skia.Paint.kRound_Cap)
        c.drawPoints(skia.Canvas.kPoints_PointMode, pts, p)
    c.restore()


def sheet_xy(u, v, n, x, y, w, gap):
    """Canvas point of map fraction (u, v) on sheet n (0 = surface, 1-3 = air)."""
    h = SEAT_H * w
    return x + u * w + (1 - v) * h * .55, y - n * gap + v * h * .52


SHEETS = ['surface', 'air, low', 'air, middle', 'air, high']


def sheets(c, x, y, w, a=1.0, vals=None, t=0.0, gap=120, lift=1.0, labels=True):
    """vals: {sheet: (field, k)}. lift 0-1 raises the air layers out of the surface. (x, y): top-left of the surface sheet."""
    if a <= 0:
        return
    h = SEAT_H * w
    for n in range(4):
        an = a * (1 if n == 0 else clamp(lift * 4 - (n - 1)))
        if an <= 0:
            continue
        f, k = (vals or {}).get(n, ('base', 0))
        yy = y - n * gap * (1 if n == 0 else min(1, lift * 4 / n))
        c.save()
        c.concat(skia.Matrix().setAll(1, -.55, x + h * .55, 0, .52, yy, 0, 0, 1))
        seats(c, 0, 0, w, an, f, k, t, sheet=True)
        c.restore()
        if labels:
            text(c, SHEETS[n], x - 10, yy + h * .52 - 4, 21, 600, 'ink' if n == 0 else 'muted', an, 'right', kind='mono')


def slip(c, x, y, s=1.0, rot=0.0, a=1.0, up=True, colr=None):
    if a <= 0:
        return
    with xform(c, x, y, s, rot):
        rrect(c, -20, -25, 43, 54, 4, fill='#8a7f6a', fa=.25 * a)
        rrect(c, -22, -28, 44, 56, 4, fill='#fffdf4', fa=a, stroke='#a89b80', sw=1.8, a=a)
        cc = colr or (HOT if up else CHILL)
        d = -1 if up else 1
        line(c, 0, -13 * d, 0, 13 * d, cc, a, 4)
        line(c, 0, 13 * d, -9, 4 * d, cc, a, 4); line(c, 0, 13 * d, 9, 4 * d, cc, a, 4)


def cloud(c, x, y, s=1.0, a=1.0, t=0.0, rain=1.0):
    if a <= 0:
        return
    with layer(c, a):
        for dx, dy, r in ((-34, 4, 24), (0, -10, 34), (34, 4, 26)):
            circle(c, x + dx * s, y + dy * s, r * s, fill='#8d97a5')
        rrect(c, x - 58 * s, y + 2 * s, 118 * s, 27 * s, 13 * s, fill='#8d97a5')
        for j in range(5):
            u = (t * .9 + j * .37) % 1
            xx = x + (-40 + 20 * j) * s
            line(c, xx, y + (36 + 42 * u) * s, xx - 5 * s, y + (50 + 42 * u) * s, WET, rain * (1 - u), 3.5 * s)
