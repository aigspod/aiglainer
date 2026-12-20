"""mundokit: drawing pieces shared by every mundo video and short (Delefosse, Tavernier et al., arXiv:2611.30868). Import with
    sys.path.insert(1, <projects/mundo/videos>);  from mundokit import *

Real data (recovered from the paper's figures by ../extract_paper.py)
  Z['rain_era5'][k], Z['rain_dis'][m][k], Z['rain_int'][m][k]   rain over Europe, mm/h, at HOURS[k];  Z['rain_mean'], ['rain_d0'], ['rain_d1']
  Z['ns'|'gp'][row][k]     fluid fields, rows ROWS;  Z['ns_mean'], Z['gp_ends']
  CURVES['fig3'][task_name], CURVES['fig16'][place]             the ensembles and the daily temperature cycle
  film(key, hour)          rain at any hour 0..23, moved along an estimated flow between the shown hours. OURS in between: tag it BLEND
Drawing
  Cam(...)                 a camera over the map;  cam(lon, lat, height) -> x, y
  europe(c, v, cam, a, ..) the tilted, lit slab carrying rain v;  rainfall(c, t, v, cam, a)  falling drops with splashes (illustration)
  flatmap(c, v, x, y, w, a)      the map seen from straight above
  water(c, t, x, y, w, h, level, a)   a glass cell of water;  cells(c, t, vals, ...)  a row of them
  DAY                      an invented day (24 amounts) and its exact averages at every split: DAY[0] 1 value .. DAY[4] 24 values (ILLUS)
  threads(c, curves, box, a, prog)    glowing curves;  field(c, v, x, y, s, a)  a fluid tile
  tag, question_cards, TitleCard, glow, big"""
import functools, json, math, os
import numpy as np
import numba as nb
import skia
from scipy import ndimage as nd
from aiglainer.core import *
from aiglainer.core import PAL
from aiglainer.kit import *
from aiglainer.timeline import Scene
from aiglainer.notes import swash

TOPIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ARXIV = 'arXiv:2611.30868'
ILLUS = 'illustration (our picture)'
BLEND = 'shown hours: from the paper (Fig. 6)  ·  motion between them: our blend'
REAL = 'maps redrawn from the paper (Fig. 6)'
HOURS = (0, 6, 12, 18, 23)
ROWS = ('truth', 'steps', 'once', 'flow', 'single')
BOX = (-25., 45., 35., 72.)                          # lon0, lon1, lat0, lat1


def _need(name):
    p = os.path.join(TOPIC, 'data', 'figs', name)
    if not os.path.exists(p):
        raise SystemExit(f'missing {p}: not in git. Put the paper ({ARXIV}v1) at projects/mundo/paper/paper.pdf and run '
                         'projects/mundo/extract_paper.py')
    return p


Z = dict(np.load(_need('fields.npz')))
CURVES = json.load(open(os.path.join(TOPIC, 'data', 'curves.json')))
COAST = [np.array(l) for l in json.load(open(os.path.join(TOPIC, 'data', 'coast.json')))]

LOOK = dict(sea='#0a1428', land='#273652', coast='#a9bddf', low='#1b6fd0', mid='#3fd0ff', high='#eafcff', side='#101d38', warm='#ffc46b')


def look(**kw):
    LOOK.update(kw); _tex_cached.cache_clear()


def _rgb(h):
    return np.array(hexrgb(PAL.get(h, h)), np.float32)


def _img(a):
    return skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType, copy=True)


# ---------------------------------------------------------------- the map as a texture
TW, TH = 1456, 772


@functools.lru_cache(maxsize=1)
def _geo():
    s = skia.Surface(TW, TH); c = s.getCanvas(); c.clear(skia.ColorBLACK)
    p = skia.Paint(AntiAlias=True, Color=skia.ColorWHITE, Style=skia.Paint.kStroke_Style, StrokeWidth=1.7)
    for l in COAST:
        b = skia.PathBuilder(); q = [((a + 25) / 70 * TW, (72 - o) / 37 * TH) for a, o in l]
        b.moveTo(*q[0])
        for u in q[1:]:
            b.lineTo(*u)
        c.drawPath(b.detach(), p)
    coast = s.makeImageSnapshot().toarray()[:, :, 0] / 255.
    lab, n = nd.label(coast < .25)
    at = lambda lo, la: lab[int(np.clip((72 - la) / 37 * TH, 0, TH - 1)), int(np.clip((lo + 25) / 70 * TW, 0, TW - 1))]
    sea = {at(*q) for q in ((-20, 50), (3, 56), (19, 57.5), (5, 40), (18, 35.5), (12, 39.5), (15, 43), (34, 43.3), (25, 38), (0, 71), (40, 71), (-5, 53.8), (37, 46.2), (20.5, 63.5),
                              (38, 65.6), (28, 40.7), (10.5, 43), (-24, 70), (30, 35.3))}
    sea.discard(0)
    water = np.isin(lab, list(sea))
    d1, d0 = nd.distance_transform_edt(water | (lab == 0)), nd.distance_transform_edt(~water)
    land = nd.gaussian_filter((~water & ~((lab == 0) & (d0 < d1))).astype(np.float32), .8)
    rng = np.random.default_rng(4)
    rough = sum(nd.gaussian_filter(rng.normal(size=(TH, TW)), q) * q for q in (3, 8, 20)); rough = (rough / rough.std()).astype(np.float32)
    return land.astype(np.float32), coast.astype(np.float32), rough


@nb.njit(cache=True, fastmath=True, parallel=True)
def _shade(v, land, coast, rough, sea, lnd, cst, lo, mi, hi, gain, coast_a, relief):
    h, w = land.shape; H, W = v.shape
    out = np.zeros((h, w, 4), np.uint8)
    for j in nb.prange(h):
        fy = min(max((j + .5) / h * H - .5, 0.), H - 1.001); y0 = int(fy); dy = fy - y0
        for i in range(w):
            fx = min(max((i + .5) / w * W - .5, 0.), W - 1.001); x0 = int(fx); dx = fx - x0
            a = v[y0, x0] * (1 - dx) + v[y0, x0 + 1] * dx; b = v[y0 + 1, x0] * (1 - dx) + v[y0 + 1, x0 + 1] * dx
            x = (a * (1 - dy) + b * dy) * gain
            xb = min(x0 + 2, W - 1); yb = min(y0 + 2, H - 1); xa = max(x0 - 1, 0); ya = max(y0 - 1, 0)      # smooth slope: blend central differences
            gx = ((v[y0, x0 + 1] - v[y0, xa]) * (1 - dx) + (v[y0, xb] - v[y0, x0]) * dx) * .5
            gy = ((v[y0 + 1, x0] - v[ya, x0]) * (1 - dy) + (v[yb, x0] - v[y0, x0]) * dy) * .5
            s = max(-.45, min(.45, (gx + gy) * gain * relief))
            g = rough[j, i] - rough[max(j - 2, 0), max(i - 2, 0)]
            k = 1 - math.exp(-5.5 * max(x - .02, 0.)); m = min(1., x * 1.05)
            for ch in range(3):
                base = sea[ch] * (1 + .10 * (1 - j / h)) + (lnd[ch] * (1 + .35 * g) - sea[ch]) * land[j, i]
                f = lo[ch] + (mi[ch] - lo[ch]) * min(1., m * 2.2) if m < .4545 else mi[ch] + (hi[ch] - mi[ch]) * (m - .4545) / .5455
                q = base * (1 - k) + f * k
                q = q * (1 + .9 * s) + (cst[ch] - q) * coast[j, i] * coast_a
                out[j, i, ch] = 0 if q < 0 else 255 if q > 255 else int(q)
            out[j, i, 3] = 255
    return out


ZERO = np.zeros((193, 364), np.float32)


def texture(v, gain=1.0, coast=.75, relief=1.0):
    return _img(_shade(np.asarray(ZERO if v is None else v, np.float32), *_geo(), *[_rgb(LOOK[k]) for k in ('sea', 'land', 'coast', 'low', 'mid', 'high')], gain, coast, relief))


@functools.lru_cache(maxsize=48)
def _tex_cached(key, gain, coast):
    return texture(get(key), gain, coast)


def get(key):
    """('era5', k) | ('dis', m, k) | ('int', m, k) | 'mean' | 'd0' | 'd1'"""
    if isinstance(key, str):
        return Z['rain_' + key]
    return Z['rain_' + key[0]][key[1]] if len(key) == 2 else Z['rain_' + key[0]][key[1]][key[2]]


def tex_of(v, gain=1.0, coast=.75):
    return _tex_cached(v, gain, coast) if isinstance(v, (tuple, str)) else texture(v, gain, coast)


# ---------------------------------------------------------------- rain between the shown hours (ours)
def _flow(a, b, levels=(16, 8, 4, 2)):
    """Coarse-to-fine Horn-Schunck displacement (rows, cols) carrying a onto b."""
    f = lambda z, s: nd.gaussian_filter(np.sqrt(np.maximum(z, 0)), s)
    Y, X = np.mgrid[:a.shape[0], :a.shape[1]].astype(np.float32)
    u, v = np.zeros_like(X), np.zeros_like(X)
    for s in levels:
        A, B = f(a, s), f(b, s)
        for _ in range(4):
            Aw = nd.map_coordinates(A, [Y - .5 * v, X - .5 * u], order=1, mode='nearest'); Bw = nd.map_coordinates(B, [Y + .5 * v, X + .5 * u], order=1, mode='nearest')
            gy, gx = np.gradient((Aw + Bw) / 2); dt = Bw - Aw
            al = 2.0 * float((gx ** 2 + gy ** 2).mean()) + 1e-9
            U, V = u.copy(), v.copy()
            for _ in range(60):
                ub, vb = nd.uniform_filter(U, 5), nd.uniform_filter(V, 5)
                r = (gx * (ub - u) + gy * (vb - v) + dt) / (al + gx ** 2 + gy ** 2)
                U, V = ub - gx * r, vb - gy * r
            u, v = nd.gaussian_filter(U, s * .8), nd.gaussian_filter(V, s * .8)
            m = np.hypot(u, v); q = np.minimum(1, 45 / (m + 1e-6)); u, v = u * q, v * q
    return np.stack([v, u]).astype(np.float32)


@functools.lru_cache(maxsize=1)
def _flows():
    p = os.path.join(TOPIC, 'data', 'figs', 'flows.npz')
    if os.path.exists(p):
        return dict(np.load(p))
    out = {}
    for n, s in (('era5', Z['rain_era5']), ('dis0', Z['rain_dis'][0]), ('dis1', Z['rain_dis'][1]), ('int0', Z['rain_int'][0]), ('int1', Z['rain_int'][1])):
        out[n] = np.stack([_flow(s[k], s[k + 1]) for k in range(4)])
    np.savez_compressed(p, **out)
    return out


@nb.njit(cache=True, fastmath=True, parallel=True)
def _warp(a, b, f, u):
    H, W = a.shape; out = np.zeros((H, W), np.float32)
    for j in nb.prange(H):
        for i in range(W):
            s = 0.0
            for z, w, g in ((a, 1 - u, -u), (b, u, 1 - u)):
                y = min(max(j + g * f[0, j, i], 0.), H - 1.001); x = min(max(i + g * f[1, j, i], 0.), W - 1.001)
                y0 = int(y); x0 = int(x); dy = y - y0; dx = x - x0
                s += w * ((z[y0, x0] * (1 - dx) + z[y0, x0 + 1] * dx) * (1 - dy) + (z[y0 + 1, x0] * (1 - dx) + z[y0 + 1, x0 + 1] * dx) * dy)
            out[j, i] = s
    return out


def film(key, hour):
    """key 'era5' | 'dis0' | 'dis1' | 'int0' | 'int1'."""
    s = Z['rain_era5'] if key == 'era5' else Z['rain_' + key[:3]][int(key[3])]
    hour = clamp(hour, 0, 23); k = min(3, int(np.searchsorted(HOURS, hour, 'right')) - 1)
    u = (hour - HOURS[k]) / (HOURS[k + 1] - HOURS[k])
    return s[k] if u <= 0 else s[k + 1] if u >= 1 else _warp(s[k], s[k + 1], _flows()[key][k], float(u))


# ---------------------------------------------------------------- the tilted slab
class Cam:
    """Looks down on the map. (x, y): where the map's centre lands; w: width in px at the centre; pitch 90 = straight down; yaw turns it."""
    def __init__(self, x=960, y=600, w=1500, pitch=42, yaw=0, dist=2.6):
        self.x, self.y, self.w, self.d = x, y, w, dist
        self.cp, self.sp, self.cy, self.sy = math.cos(math.radians(pitch)), math.sin(math.radians(pitch)), math.cos(math.radians(yaw)), math.sin(math.radians(yaw))

    def uv(self, u, v, h=0.0):
        """u 0..1 west to east, v 0..1 north to south, h height (1 = the map's width). Works on arrays."""
        X, Y = np.asarray(u) - .5, (.5 - np.asarray(v)) * 37 / 70 * 1.42          # 1.42: Europe looks right at ~50N
        X, Y = X * self.cy - Y * self.sy, X * self.sy + Y * self.cy
        up = Y * self.sp + np.asarray(h) * self.cp; depth = Y * self.cp - np.asarray(h) * self.sp
        k = self.d / (self.d + depth)
        return self.x + self.w * X * k, self.y - self.w * up * k

    def __call__(self, lon, lat, h=0.0):
        return self.uv((np.asarray(lon) + 25) / 70, (72 - np.asarray(lat)) / 37, h)

    def quad(self, h=0.0):
        return [tuple(map(float, self.uv(a, b, h))) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]


def _poly(q):
    b = skia.PathBuilder(); b.moveTo(*q[0])
    for p in q[1:]:
        b.lineTo(*p)
    b.close()
    return b.detach()


def pane(c, im, quad, a=1.0, edge=None, sw=2.5, glass=0.0):
    if a <= .003:
        return
    w, h = im.width(), im.height()
    m = skia.Matrix(); m.setPolyToPoly([skia.Point(0, 0), skia.Point(w, 0), skia.Point(w, h), skia.Point(0, h)], [skia.Point(*q) for q in quad])
    c.save(); c.concat(m); p = skia.Paint(AntiAlias=True); p.setAlphaf(clamp(a))
    c.drawImageRect(im, skia.Rect.MakeWH(w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p)
    if glass > 0:
        g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(w, h)], [skia.Color(255, 255, 255, int(70 * glass * a)), skia.Color(255, 255, 255, 0), skia.Color(255, 255, 255, int(26 * glass * a))], [0, .45, 1])
        c.drawRect(skia.Rect.MakeWH(w, h), skia.Paint(AntiAlias=True, Shader=g))
    c.restore()
    if edge:
        c.drawPath(_poly(quad), paint(edge, a, stroke=sw))


def europe(c, v, cam, a=1.0, gain=1.0, coast=.75, thick=.022, edge=None, halo=1.0, shadow=True):
    """v: a key for get(), an array, or None for dry land."""
    if a <= .003:
        return
    top, bot = cam.quad(), cam.quad(-thick)
    if halo > 0:
        x, y = cam.uv(.5, .5); r = cam.w * .72
        c.save(); c.translate(float(x), float(y)); c.scale(1, .55)
        sh = skia.GradientShader.MakeRadial(skia.Point(0, 0), r, [col(LOOK['low'], .30 * halo * a), col(LOOK['low'], .10 * halo * a), col(LOOK['low'], 0)], [0, .6, 1])
        c.drawCircle(0, 0, r, skia.Paint(AntiAlias=True, Shader=sh)); c.restore()
    if thick > 0:
        for i, j in ((3, 2), (2, 1), (0, 3)):
            q = [top[i], top[j], bot[j], bot[i]]
            c.drawPath(_poly(q), paint(mix(LOOK['side'], LOOK['low'], .12 if (i, j) == (3, 2) else .0), a))
            line(c, *bot[i], *bot[j], LOOK['mid'], .20 * a, 2)
    pane(c, tex_of(v, gain, coast), top, a, edge or mix(LOOK['side'], LOOK['mid'], .45), 2)


_RD = np.random.default_rng(21).random((5200, 4))


def rainfall(c, t, v, cam, a=1.0, n=2600, height=.17, speed=1.0, gain=1.0, sw=2.0):
    """Drops fall where it rains, then splash. Their number follows the map; the drops are illustration."""
    if a <= .01 or v is None:
        return
    v = get(v) if isinstance(v, (tuple, str)) else v
    H, W = v.shape
    r = _RD[:n]; per = .75 + .5 * r[:, 3]; ph = t * speed / per + r[:, 2]; cyc = np.floor(ph); f = ph - cyc
    u, w = (r[:, 0] + .618034 * cyc) % 1, (r[:, 1] + .754878 * cyc) % 1
    k = np.clip(v[(w * (H - 1)).astype(int), (u * (W - 1)).astype(int)] * gain * 1.6, 0, 1)
    on = k > .07; u, w, f, k = u[on], w[on], f[on], k[on]
    fall = f < .8
    z = height * (1 - f / .8); L = .034 * (cam.w / 1500) ** 0
    x0, y0 = cam.uv(u, w, np.maximum(z, 0)); x1, y1 = cam.uv(u, w, np.maximum(z, 0) + L)
    al = np.clip(np.minimum(f / .12, 1), 0, 1) * (.35 + .65 * k)
    for lv in range(3):
        m = fall & (al > lv / 3) & (al <= (lv + 1) / 3 + 1e-6)
        if m.any():
            b = skia.PathBuilder()
            for p, q, s, e in zip(x0[m], y0[m], x1[m], y1[m]):
                b.moveTo(float(p), float(q)); b.lineTo(float(s), float(e))
            c.drawPath(b.detach(), paint(mix(LOOK['mid'], LOOK['high'], .5), a * (lv + 1) / 3 * .8, stroke=sw))
    m = ~fall
    gx, gy = cam.uv(u[m], w[m]); g = (f[m] - .8) / .2; R = cam.w * .0062
    for p, q, s, e in zip(gx, gy, g, k[m]):
        c.drawOval(skia.Rect.MakeXYWH(float(p - R * s * 1.5), float(q - R * s * .75), float(3 * R * s), float(1.5 * R * s)), paint(LOOK['high'], a * (1 - s) * .75 * (.4 + .6 * e), stroke=1.6))


def flatmap(c, v, x, y, w, a=1.0, gain=1.0, coast=.75, frame='line', radius=10, sw=2, stretch=1.42):
    h = w * 37 / 70 * stretch
    if a <= .003:
        return h
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), radius, radius), True)
    p = skia.Paint(AntiAlias=True); p.setAlphaf(clamp(a))
    c.drawImageRect(tex_of(v, gain, coast), skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p); c.restore()
    if frame:
        rrect(c, x, y, w, h, radius, stroke=frame, sw=sw, a=a)
    return h


# ---------------------------------------------------------------- water in glass: one day, cut and cut again (illustration)
def _day():
    r = np.random.default_rng(12)
    h = np.arange(24); d = .25 + 1.9 * np.exp(-((h - 15.2) / 2.1) ** 2) + .85 * np.exp(-((h - 5) / 1.5) ** 2) + .5 * r.random(24) ** 2
    d[[0, 1, 9, 10, 21]] *= .25
    d = d / d.mean()
    return [d.reshape(n, -1).mean(1) for n in (1, 2, 4, 8, 24)]


DAY = _day()
SPLITS = (2, 2, 2, 3)


def water(c, t, x, y, w, h, level, a=1.0, colour=None, glass=1.0, r=10, wave=1.0, lit=0.0):
    """A glass cell, top-left (x, y); level 0..1 of its height."""
    if a <= .003 or w < 1:
        return
    lo, mi = LOOK['low'], colour or LOOK['mid']
    r = min(r, w / 3)
    rc = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    c.save(); c.clipRRect(rc, True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(LOOK['side'], .55 * a * glass))
    top = y + h * (1 - clamp(level))
    if level > .002:
        am = wave * min(5., w * .05, h * level * .4); n = 24
        for k, (s, al) in enumerate(((1.0, .38), (-1.3, 1.0))):
            b = skia.PathBuilder(); b.moveTo(x - 2, y + h + 2)
            for i in range(n + 1):
                q = i / n
                b.lineTo(x + w * q, top + am * math.sin(2 * math.pi * (q * max(1., w / 260) + s * .45 * t) + k * 2 + x * .01) - (4 * wave if k == 0 else 0))
            b.lineTo(x + w + 2, y + h + 2); b.close()
            g = skia.GradientShader.MakeLinear([skia.Point(0, top - 6), skia.Point(0, y + h)], [col(mix(mi, LOOK['high'], .35 + .5 * lit), a * al), col(mi, a * al * .9), col(lo, a * al * .85)], [0, .22, 1])
            c.drawPath(b.detach(), skia.Paint(AntiAlias=True, Shader=g))
    if w > 18:
        g = skia.GradientShader.MakeLinear([skia.Point(x, 0), skia.Point(x + w, 0)], [skia.Color(255, 255, 255, int(46 * a * glass)), skia.Color(255, 255, 255, 0), skia.Color(255, 255, 255, int(20 * a * glass))], [0, .3, 1])
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), skia.Paint(Shader=g))
    c.restore()
    c.drawRRect(rc, paint(mix(LOOK['mid'], LOOK['high'], .3 + .6 * lit), a * (.5 + .5 * lit) * glass, stroke=2 + lit))


def cells(c, t, vals, x, y, w, h, vmax=3.2, a=1.0, gap=8, shown=None, lit=None, colour=None, wave=1.0):
    """A row of equal-width cells filled to vals / vmax."""
    n = len(vals); cw = (w - gap * (n - 1)) / n
    for i, v in enumerate(vals):
        k = 1 if shown is None else e_out(clamp(shown - i))
        water(c, t, x + i * (cw + gap), y, cw, h, v / vmax, a * k, colour, lit=lit(i) if callable(lit) else (lit or 0), wave=wave)


def split(c, t, lev, u, x, y, w, h, vmax=3.2, a=1.0, gap=8, colour=None):
    """Row `lev` of DAY turning into row lev + 1 as u goes 0..1: a wall drops in, then water moves between the parts. Amounts are kept at every instant."""
    if lev >= 4 or u <= 0:
        return cells(c, t, DAY[min(lev, 4)], x, y, w, h, vmax, a, gap, colour=colour)
    p, q = DAY[lev], DAY[lev + 1]; k = SPLITS[lev]; n, m = len(p), len(q)
    wall, mv = e_io(clamp(u / .4)), e_io(clamp((u - .35) / .65))
    pw, cw = (w - gap * (n - 1)) / n, (w - gap * (m - 1)) / m
    for i in range(n):
        for j in range(k):
            b = i * k + j
            xa, xb = x + i * (pw + gap) + j * pw / k, x + b * (cw + gap)
            water(c, t, lerp(xa, xb, wall), y, lerp(pw / k, cw, wall), h, lerp(p[i], q[b], mv) / vmax, a, colour, lit=.8 * math.sin(math.pi * mv), r=lerp(2, 10, wall))


# ---------------------------------------------------------------- threads and fluids
def thread_pts(curve, box, xr, yr):
    x, y, w, h = box; p = np.asarray(curve)
    return np.stack([x + w * (p[:, 0] - xr[0]) / (xr[1] - xr[0]), y + h * (1 - (p[:, 1] - yr[0]) / (yr[1] - yr[0]))], 1)


def thread(c, pts, colour, a=1.0, w=2.5, prog=1.0, glow_=0.0):
    if a <= .003 or prog <= 0:
        return
    if glow_ > 0:
        draw_poly(c, pts, colour, a * .22 * glow_, w * 4.5, prog)
    draw_poly(c, pts, colour, a, w, prog)


def threads(c, curves, box, xr, yr, colour, a=1.0, w=2.0, prog=1.0, shown=None, glow_=.6):
    for i, q in enumerate(curves):
        k = 1 if shown is None else clamp(shown - i)
        thread(c, thread_pts(q, box, xr, yr), colour if isinstance(colour, str) else colour[i % len(colour)], a * k, w, prog if shown is None else e_io(k), glow_)


FLUID = dict(lo='#0b1030', a='#233a8f', b='#1fa6b8', c='#8df0c0', hi='#fff6c8')


@functools.lru_cache(maxsize=2)
def _fl(key=None):
    s = [_rgb(FLUID[k]) for k in ('lo', 'a', 'b', 'c', 'hi')]; x = np.linspace(0, 4, 512); i = np.minimum(3, x.astype(int)); f = (x - i)[:, None]
    return np.stack([s[j] for j in i]) * (1 - f) + np.stack([s[j + 1] for j in i]) * f


def field_img(v, lo=-2.6, hi=2.9, relief=.5):
    z = nd.zoom(nd.gaussian_filter(np.asarray(v, np.float32), 1.0), 4, order=3); gy, gx = np.gradient(z)
    r = _fl()[np.clip((z - lo) / (hi - lo) * 511, 0, 511).astype(int)] * (1 - np.clip((gx + gy) * relief, -.5, .5))[..., None]
    return _img(np.dstack([np.clip(r, 0, 255), np.full(z.shape, 255)]).astype(np.uint8))


def fluid(name, row, u):
    """Fluid field at fractional time u 0..4 (the shown times), cross-faded in between (ours)."""
    s = Z[name][row]; k = min(3, int(clamp(u, 0, 4))); f = e_smooth(clamp(u - k))
    return s[k] * (1 - f) + s[k + 1] * f


def field(c, v, x, y, s, a=1.0, lo=-2.6, hi=2.9, frame='line', r=16, sw=2, relief=.5):
    if a <= .003:
        return
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, s, s), r, r), True); draw_image(c, field_img(v, lo, hi, relief), x, y, s, s, a); c.restore()
    if frame:
        rrect(c, x, y, s, s, r, stroke=frame, sw=sw, a=a)


# ---------------------------------------------------------------- words, tags, cards
def glow(c, x, y, r, colour, a=1.0):
    if a > 0:
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col('#ffffff', .95 * a), col(colour, .55 * a), col(colour, 0)], [0, .22, 1])))


def big(c, s, x, y, size=52, colour='ink', a=1.0, align='left', kind='italic', w=400):
    text(c, s, x, y, size, w, colour, a, align, kind=kind)


def tag(c, s, x, y, a=1.0, align='left', size=17, bg=False):
    size = max(size, 22)
    while size > 17 and text_width(s, size, 500, 'mono', .04) > 1680:
        size -= 1
    if bg and a > 0:
        w = text_width(s, size, 500, 'mono', .04) + 28
        rrect(c, x - 14 - (w - 28) * {'left': 0, 'center': .5, 'right': 1}[align], y - size - 8, w, size + 20, 10, fill='ground', fa=.8 * a)
    note(c, s, x, y, a, size, 'y' if s.startswith(('our', 'illustration', 'shown hours')) else 'muted', align)


def clock(c, x, y, r, hour, a=1.0, colour='y'):
    """An ordinary twelve-hour dial; pair it with hhmm(), which says morning or afternoon."""
    if a <= 0:
        return
    circle(c, x, y, r, fill=LOOK['side'], a=.85 * a); circle(c, x, y, r, stroke='faint', sw=3, a=a)
    for i in range(12):
        q = math.pi * i / 6; r0 = .74 if i % 3 == 0 else .84
        line(c, x + r0 * r * math.cos(q), y + r0 * r * math.sin(q), x + .92 * r * math.cos(q), y + .92 * r * math.sin(q), 'muted', a, 3.5 if i % 3 == 0 else 2)
    q = 2 * math.pi * hour / 12 - math.pi / 2
    line(c, x, y, x + .6 * r * math.cos(q), y + .6 * r * math.sin(q), colour, a, 5); circle(c, x, y, 5, fill=colour, a=a)


def hhmm(h):
    return f'{int(h) % 24:02d}:00'


class TitleCard(Scene):
    dur = 9.0
    fade_in = 0.2
    cues = [(0.0, 'impact_soft')]
    LINE1, LINE2, SIZE = '', '', 92

    def art(self, c, t):
        pass

    def draw(self, c, t):
        self.art(c, t)
        x0 = MX + 20
        kicker(c, f'an explainer of {ARXIV}', x0, 330, ramp(t, 0.2, 0.8), 'muted', 18)
        k = ramp(t, 0.1, 1.0, e_expo)
        with layer(c, k):
            text(c, self.LINE1, x0, 460 + (1 - k) * 40, self.SIZE, 700, 'ink', 1, tracking=-0.01)
            w = text(c, self.LINE2, x0, 580 + (1 - k) * 40, self.SIZE, 400, 'y', 1, kind='italic')
            swash(c, x0 - 4, x0 + w + 6, 606, 'y', 1, ramp(t, 0.8, 0.9, e_io), w=4)
        text(c, 'from “MUNDO: a multiresolution generative', x0, 700, 25, 500, 'muted', ramp(t, 1.6, 0.8))
        text(c, 'framework for temporal downscaling”', x0, 734, 25, 500, 'muted', ramp(t, 1.6, 0.8))
        text(c, 'A. Delefosse  ·  M. Tavernier  ·  J. Keisler', x0, 792, 26, 500, 'ink', ramp(t, 1.9, 0.8))
        text(c, 'A. Charantonis  ·  D. Béréziat', x0, 828, 26, 500, 'ink', ramp(t, 1.9, 0.8))
        kicker(c, 'preprint  ·  november 2026', x0, 876, ramp(t, 2.3, 0.8), 'muted', 16)


# ---------------------------------------------------------------- stacks of hours, pours and the end card
@functools.lru_cache(maxsize=110)
def hour_tex(key, h, gain=1.0):
    """The map at whole hour h, half size, kept."""
    im = texture(film(key, h), gain, .55)
    return im.resize(TW // 2, TH // 2, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))


def stack(c, key, cam, spread=.5, a=1.0, n=24, shown=None, first=0.0, ghost=0.0, edge=None, cover=.62):
    """n hour-maps hovering over each other, hour 0 lowest; spread: height of the top one. ghost 1 = only outlines. shown: how many have arrived."""
    for i in range(n):
        k = 1 if shown is None else e_out(clamp(shown - i))
        if k <= 0:
            continue
        q = cam.quad(first + spread * (i + 1) / n + .25 * (1 - k))
        h = round(i * 23 / max(1, n - 1))
        if ghost < 1:
            pane(c, hour_tex(key, h), q, a * k * (1 - ghost) * (cover if i < n - 1 else .95), None)
        c.drawPath(_poly(q), paint(edge or LOOK['mid'], a * k * .55, stroke=1.6))


def even(n=24):
    return np.ones(n)


def showers(*s, base=.06, n=24):
    """An invented day whose average is exactly 1: (hour, width, size) each."""
    h = np.arange(n); v = np.full(n, float(base))
    for m, w, g in s:
        v = v + g * np.exp(-((h - m) / w) ** 2)
    return v * n / v.sum()


def stream(c, t, x, y0, y1, w, a=1.0):
    """Falling water."""
    if a <= 0:
        return
    g = skia.GradientShader.MakeLinear([skia.Point(x - w / 2, 0), skia.Point(x + w / 2, 0)], [col(LOOK['low'], .7 * a), col(LOOK['high'], .95 * a), col(LOOK['mid'], .7 * a)], [0, .4, 1])
    b = skia.PathBuilder(); n = 14
    L = [(x - w / 2 + 1.5 * math.sin(9 * t + i), lerp(y0, y1, i / n)) for i in range(n + 1)]; R = [(x + w / 2 + 1.5 * math.sin(8 * t + i * 1.3), lerp(y0, y1, i / n)) for i in range(n, -1, -1)]
    b.moveTo(*L[0])
    for p in L[1:] + R:
        b.lineTo(*p)
    b.close(); c.drawPath(b.detach(), skia.Paint(AntiAlias=True, Shader=g))


def hours_axis(c, x, y, w, a=1.0, size=24, gap=8, marks=((0, 'midnight'), (6, '6 am'), (12, 'noon'), (18, '6 pm'))):
    cw = (w + gap) / 24
    for h, s in marks:
        text(c, s, x + h * cw + cw / 2 - gap / 2, y, size, 500, 'muted', a, 'center')


class EndCard(Scene):
    """QUESTION: rich text with {y:amber} words, shown while the question is asked; art() behind."""
    dur = 18.0
    cues = [(0.2, 'whoosh_soft')]
    QUESTION, SIZE, T_LINK = '', 60, 10.5

    def art(self, c, t):
        pass

    def draw(self, c, t):
        self.art(c, t)
        kicker(c, 'a question to think about', 960, 300, ramp(t, .2, .8), 'y', 22, 'center')
        rich(c, self.QUESTION, 960, 420, self.SIZE, 1350, t, .6, .07, .7, 1, 'center')
        k = ramp(t, self.T_LINK, .9)
        text(c, 'MUNDO: a multiresolution generative framework for temporal downscaling', 960, 850, 30, 500, 'ink', k, 'center')
        text(c, ARXIV + '  ·  linked in the description', 960, 898, 24, 500, 'muted', k, 'center', kind='mono')
        text(c, 'an unofficial explainer  ·  the aigs pod', 960, 940, 22, 500, 'muted', k, 'center', kind='mono')
