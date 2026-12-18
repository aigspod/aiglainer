"""decokit: drawing pieces shared by every decoding video and short (Beylich et al., arXiv:2610.24110). Import with
    sys.path.insert(1, <projects/decoding/videos>);  from decokit import *

Real maps (values recovered from the paper's Figs. 6 and 7 by ../extract_paper.py; units: the figure's colour-bar limit = 1)
  F(model, var, col)      model 'graphcast'|'aurora'|'arches'; var 'z500'|'t2m'; col 'input'|'skip'|'full'   (283, 496), lon -180..180
  REG[var][k]             GraphCast's corrections over the North Atlantic and Europe, blocks 1, 2, 14, 15; var 'z500'|'u10'
  grow(u, model, var)     a blend from 'skip' (u=0) to 'full' (u=1), big shapes first. OURS: tag it BLEND
  soft(v, s)              blur by s map cells
  CURVES                  loss, mse, centroid, balance at every depth (data/curves.json)
Drawing
  globe(c, v, x, y, r, lon, lat, a, ...)   a lit globe carrying map v;  globe_xy(lon, lat, ...) -> (x, y, visible)
  flat(c, v, x, y, w, a, ...)              the same map flat;  pane(c, v, quad, a)  in perspective (four corners)
  tower(c, vs, x, y, w, a, ...)            maps as tilted glass panes, the first at the back/bottom
  Wind(seed, n).draw(c, t, ...)            particles flowing round a low and a high (illustration); leak 0..1 = flow across the contours
  legend(c, x, y, a, lo, hi)               the colour key;  tag, fig, figcard, question_cards, TitleCard: as in the mistic kit
Colours: RISE (warm) and FALL (blue) follow the paper's red / blue; GC, AU, AR are the paper's Fig. 10 colours, lightened."""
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
ARXIV = 'arXiv:2610.24110'
CARD = '#f6f1e7'
ILLUS = 'illustration (our picture)'
BLEND = 'first and last maps: from the paper (Fig. 6)  ·  in between: our blend'
REAL = 'maps redrawn from the paper'
RISE, FALL = '#ff8a5c', '#4fb3ff'
GC, AU, AR = '#6aa8f5', '#ff8d57', '#3fcf97'
MODEL_COL = dict(graphcast=GC, aurora=AU, arches=AR)
NAME = dict(graphcast='GraphCast', aurora='Aurora', arches='ArchesWeather')
BLOCKS = dict(graphcast=16, aurora=48, arches=32)


# ---------------------------------------------------------------- data
def _need(name):
    p = os.path.join(TOPIC, 'data', 'figs', name)
    if not os.path.exists(p):
        raise SystemExit(f'missing {p}: not in git. Put the paper ({ARXIV}v1) at projects/decoding/paper/paper.pdf and run '
                         'projects/decoding/extract_paper.py (topic AGENTS.md, "Figures").')
    return p


_Z = np.load(_need('fields.npz'))
_M, _V, _C = ('graphcast', 'aurora', 'arches'), ('z500', 't2m'), ('input', 'skip', 'full')
REG = dict(z500=_Z['fig7'][0], u10=_Z['fig7'][1])
CURVES = json.load(open(os.path.join(TOPIC, 'data', 'curves.json')))
COAST = [np.array(l) for l in json.load(open(os.path.join(TOPIC, 'data', 'coast.json')))]


def F(model='graphcast', var='z500', col='full'):
    return _Z['fig6'][_M.index(model), _V.index(var), _C.index(col)]


@functools.lru_cache(maxsize=64)
def _soft(key, s):
    v = F(*key)
    return nd.gaussian_filter(v, s, mode=('nearest', 'wrap')).astype(np.float32) if s > 0 else v


def soft(v, s):
    return nd.gaussian_filter(v, s, mode=('nearest', 'wrap')).astype(np.float32) if s > .05 else np.asarray(v, np.float32)


_SIG = (22, 11, 5.5, 2.7, 1.2, 0)


@functools.lru_cache(maxsize=12)
def _bands(model, var):
    d = F(model, var, 'full') - F(model, var, 'skip')
    lv = [soft(d, s) for s in _SIG]
    return [lv[0]] + [b - a for a, b in zip(lv, lv[1:])]


def grow(u, model='graphcast', var='z500', blur0=0.0):
    """From the no-blocks map to the full map, big shapes first. Both ends are the paper's; the path between is ours."""
    v = F(model, var, 'skip') if blur0 <= 0 else _soft((model, var, 'skip'), round(blur0 * (1 - u), 1))
    v = v.astype(np.float32).copy()
    for i, b in enumerate(_bands(model, var)):
        v += b * e_smooth(clamp((u - .09 * i) / .55))
    return v


# ---------------------------------------------------------------- land and coast textures
TW, TH = 1440, 720


@functools.lru_cache(maxsize=1)
def _geo():
    """(land, coast) float textures, TH x TW."""
    s = skia.Surface(TW, TH); c = s.getCanvas()
    def path(c, p, close):
        b = skia.PathBuilder()
        b.moveTo(*p[0])
        for q in p[1:]:
            b.lineTo(*q)
        if close:
            b.close()
        return b.detach()
    segs = [np.stack([(l[:, 0] + 180) / 360 * TW, (90 - l[:, 1]) / 180 * TH], 1).tolist() for l in COAST]
    c.clear(skia.ColorBLACK)
    for p in segs:
        c.drawPath(path(c, p, False), skia.Paint(AntiAlias=True, Color=skia.ColorWHITE, Style=skia.Paint.kStroke_Style, StrokeWidth=1.5))
    coast = s.makeImageSnapshot().toarray()[:, :, 0] / 255.0
    m = np.load(_need('coastmask.npy'))
    land = nd.zoom(m, (TH / m.shape[0], TW / m.shape[1]), order=1)
    return land.astype(np.float32), coast.astype(np.float32)


def _rgb(h):
    return np.array(hexrgb(PAL.get(h, h)), np.float32)


@nb.njit(cache=True, fastmath=True)
def _bil(a, fy, fx):
    H, W = a.shape
    if fy < 0: fy = 0.0
    if fy > H - 1.001: fy = H - 1.001
    y0 = int(fy); x0 = int(math.floor(fx)); dy = fy - y0; dx = fx - x0
    x1 = (x0 + 1) % W; x0 = x0 % W
    return (a[y0, x0] * (1 - dx) + a[y0, x1] * dx) * (1 - dy) + (a[y0 + 1, x0] * (1 - dx) + a[y0 + 1, x1] * dx) * dy


@nb.njit(cache=True, fastmath=True)
def _shade(v, land, coast, relx, rely, sea, lnd, cst, hot, hot2, cold, cold2, gain, lit, coast_a, out, j, i, alpha, rim):
    """One pixel: base, the field's colour on top, a raised-paint sheen, the coast."""
    m = abs(v) * gain
    if m > 1.35: m = 1.35
    k = 1 - math.exp(-3.4 * m ** 1.45)
    w = m * m * .55
    if w > 1: w = 1.0
    for ch in range(3):
        b = sea[ch] + (lnd[ch] - sea[ch]) * land
        f = (hot[ch] + (hot2[ch] - hot[ch]) * w) if v > 0 else (cold[ch] + (cold2[ch] - cold[ch]) * w)
        x = b * (1 - k) + f * k
        s = (relx * .7 + rely * .7) * k
        x = x * (lit + .55 * s) + 255 * max(0.0, s) * .16
        x = x + (cst[ch] - x) * coast * coast_a
        x = x + rim * cold2[ch]
        out[j, i, ch] = 0 if x < 0 else 255 if x > 255 else int(x)
    out[j, i, 3] = int(255 * alpha)


@nb.njit(cache=True, fastmath=True)
def _globe(v, land, coast, n, lon0, lat0, sea, lnd, cst, hot, hot2, cold, cold2, gain, relief, coast_a, night):
    out = np.zeros((n, n, 4), np.uint8)
    H, W = v.shape; TH_, TW_ = land.shape
    r = n / 2 - 1.5; cl, sl = math.cos(lat0), math.sin(lat0)
    for j in range(n):
        y = (n / 2 - j - .5) / r
        for i in range(n):
            x = (i + .5 - n / 2) / r
            q = x * x + y * y
            e = (1 - math.sqrt(q)) * r + .5
            if e <= 0: continue
            al = e if e < 1 else 1.0
            z = math.sqrt(1 - q) if q < 1 else 0.0
            yy = y * cl + z * sl; zz = z * cl - y * sl
            if yy > 1: yy = 1.0
            if yy < -1: yy = -1.0
            la = math.asin(yy); lo = lon0 + math.atan2(x, zz)
            uf = (lo / (2 * math.pi) + .5) % 1.0; vf = .5 - la / math.pi
            fx, fy = uf * W - .5, vf * (H - 1)
            val = _bil(v, fy, fx)
            gx = _bil(v, fy, fx + 1.2) - _bil(v, fy, fx - 1.2); gy = _bil(v, fy + 1.2, fx) - _bil(v, fy - 1.2, fx)
            l = _bil(land, vf * (TH_ - 1), uf * TW_ - .5); c = _bil(coast, vf * (TH_ - 1), uf * TW_ - .5)
            lam = -.42 * x + .46 * y + .78 * z
            if lam < 0: lam = 0.0
            lit = night + (1.08 - night) * lam
            rim = (1 - z) ** 4 * .30 * (0.35 + .65 * lam)
            _shade(val, l, c, gx * relief, gy * relief, sea, lnd, cst, hot, hot2, cold, cold2, gain, lit, coast_a, out, j, i, al, rim)
    return out


@nb.njit(cache=True, fastmath=True)
def _flat(v, land, coast, h, w, y0, y1, x0, x1, gy0, gy1, gx0, gx1, sea, lnd, cst, hot, hot2, cold, cold2, gain, relief, coast_a):
    """v sampled over rows y0..y1, cols x0..x1 (fractions of v); the geography over gy, gx (fractions of the globe)."""
    out = np.zeros((h, w, 4), np.uint8)
    H, W = v.shape; TH_, TW_ = land.shape
    for j in range(h):
        a = (j + .5) / h
        for i in range(w):
            b = (i + .5) / w
            fy, fx = (y0 + (y1 - y0) * a) * (H - 1), (x0 + (x1 - x0) * b) * (W - 1.01)
            val = _bil(v, fy, fx)
            gx = _bil(v, fy, min(W - 1.0, fx + 1.2)) - _bil(v, fy, max(0.0, fx - 1.2)); gy = _bil(v, fy + 1.2, fx) - _bil(v, fy - 1.2, fx)
            ty, tx = (gy0 + (gy1 - gy0) * a) * (TH_ - 1), (gx0 + (gx1 - gx0) * b) * TW_ - .5
            _shade(val, _bil(land, ty, tx), _bil(coast, ty, tx), gx * relief, gy * relief, sea, lnd, cst, hot, hot2, cold, cold2,
                   gain, .96, coast_a, out, j, i, 1.0, 0.0)
    return out


LOOK = dict(sea='#0c1730', land='#22304d', coast='#b9c8e6', hot='#f0663c', hot2='#ffd9a8', cold='#2f8fe8', cold2='#c9f1ff')


def look(**kw):
    """Change the maps' colours for one video (call once at import): sea, land, coast, hot, hot2, cold, cold2."""
    LOOK.update(kw); _flat_img.cache_clear()


def _cols():
    return [_rgb(LOOK[k]) for k in ('sea', 'land', 'coast', 'hot', 'hot2', 'cold', 'cold2')]


def _img(a):
    return skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType, copy=True)


def globe(c, v, x, y, r, lon=0.0, lat=20.0, a=1.0, gain=1.0, relief=2.2, coast=.75, night=.22, halo=1.0, res=1.0):
    """Centre (x, y), radius r. v: map array (283, 496) or None for a bare Earth."""
    if a <= .003:
        return
    v = np.zeros((4, 8), np.float32) if v is None else np.asarray(v, np.float32)
    land, cst = _geo()
    if halo > 0:
        hc = LOOK['cold']
        sh = skia.GradientShader.MakeRadial(skia.Point(x, y), r * 1.28, [col(hc, .34 * halo * a), col(hc, .10 * halo * a), col(hc, 0)], [.76, .86, 1.0])
        c.drawCircle(x, y, r * 1.28, skia.Paint(AntiAlias=True, Shader=sh))
    n = max(16, int(2 * r * res))
    im = _img(_globe(v, land, cst, n, math.radians(lon), math.radians(lat), *_cols(), gain, relief, coast, night))
    draw_image(c, im, x - r, y - r, 2 * r, 2 * r, a)


def globe_xy(lon, lat, x, y, r, lon0, lat0):
    lo, la, p0 = math.radians(lon - lon0), math.radians(lat), math.radians(lat0)
    X = math.cos(la) * math.sin(lo); Y = math.cos(p0) * math.sin(la) - math.sin(p0) * math.cos(la) * math.cos(lo)
    Z = math.sin(p0) * math.sin(la) + math.cos(p0) * math.cos(la) * math.cos(lo)
    return x + r * X, y - r * Y, Z > 0


WORLD = (-180, 180, -90, 90)
EURO = (-60, 40, 20, 80)                            # the region of REG


def _flat_arr(v, w, h, box, vbox, gain, relief, coast):
    land, cst = _geo()
    (a0, a1, b0, b1), (p0, p1, q0, q1) = box, vbox
    fx = lambda lo: (lo - p0) / (p1 - p0); fy = lambda la: (q1 - la) / (q1 - q0)
    return _img(_flat(np.asarray(v, np.float32), land, cst, h, w, fy(b1), fy(b0), fx(a0), fx(a1), (90 - b1) / 180, (90 - b0) / 180,
                      (a0 + 180) / 360, (a1 + 180) / 360, *_cols(), gain, relief, coast))


@functools.lru_cache(maxsize=80)
def _flat_img(key, w, h, box, vbox, gain, relief, coast):
    v = REG[key[1]][key[2]] if key[0] == 'reg' else _soft(key, 0)
    return _flat_arr(v, w, h, box, vbox, gain, relief, coast)


def map_h(w, box=WORLD, stretch=1.0):
    return w * (box[3] - box[2]) / (box[1] - box[0]) * stretch


def flat_img(v, w, box=WORLD, gain=1.0, relief=2.0, coast=.75, stretch=1.0):
    """A map as an image. v: a key tuple (('graphcast','z500','full') or ('reg','u10',0); cached) or an array over WORLD (EURO if 257x339)."""
    w, h = int(w), int(map_h(w, box, stretch))
    reg = v[0] == 'reg' if isinstance(v, tuple) else np.shape(v) == (257, 339)
    vb = EURO if reg else WORLD
    if isinstance(v, tuple):
        return _flat_img(v, w, h, box, vb, gain, relief, coast)
    return _flat_arr(v, w, h, box, vb, gain, relief, coast)


def flat(c, v, x, y, w, a=1.0, box=WORLD, frame='line', radius=10, stretch=1.0, res=1.0, **kw):
    """Flat map, top-left (x, y), width w; returns its height. For EURO use stretch ~1.45 (looks right at 50N)."""
    h = map_h(w, box, stretch)
    if a <= .003:
        return h
    im = flat_img(v, max(8, int(w * res)), box, stretch=stretch, **kw)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), radius, radius), True)
    draw_image(c, im, x, y, w, h, a); c.restore()
    if frame:
        rrect(c, x, y, w, h, radius, stroke=frame, sw=2, a=a)
    return h


def pane(c, im, quad, a=1.0, edge=None, sw=2.5, glass=0.0):
    """Image im mapped onto four corners (tl, tr, br, bl)."""
    if a <= .003:
        return
    w, h = im.width(), im.height()
    m = skia.Matrix(); ok = m.setPolyToPoly([skia.Point(0, 0), skia.Point(w, 0), skia.Point(w, h), skia.Point(0, h)], [skia.Point(*q) for q in quad])
    c.save(); c.concat(m)
    p = skia.Paint(AntiAlias=True); p.setAlphaf(clamp(a))
    c.drawImageRect(im, skia.Rect.MakeWH(w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p)
    if glass > 0:
        g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(w, h)], [skia.Color(255, 255, 255, int(80 * glass * a)), skia.Color(255, 255, 255, 0), skia.Color(255, 255, 255, int(30 * glass * a))], [0, .45, 1])
        c.drawRect(skia.Rect.MakeWH(w, h), skia.Paint(AntiAlias=True, Shader=g))
    c.restore()
    if edge:
        b = skia.PathBuilder(); b.moveTo(*quad[0])
        for q in quad[1:]:
            b.lineTo(*q)
        b.close()
        c.drawPath(b.detach(), paint(edge, a, stroke=sw))


def tilt(x, y, w, h, sx=.34, sy=.5, persp=.12):
    """Corners of a w x h card lying back like a table top, front edge centred at (x, y)."""
    back = w * (1 - persp)
    return ((x - back / 2 + h * sx, y - h * sy), (x + back / 2 + h * sx, y - h * sy), (x + w / 2, y), (x - w / 2, y))


def tower(c, ims, x, y, w, a=1.0, gap=46, shown=None, sx=.34, sy=.5, edge=None, hot=None, lift=None, alpha=.92):
    """Panes stacked upward from (x, y) (front-bottom centre of the first). shown: how many (float) have arrived; hot: index to light up;
    lift: {index: extra height}. Returns a list of quads."""
    n = len(ims); shown = n if shown is None else shown; out = []
    for i, im in enumerate(ims):
        k = clamp(shown - i)
        h = w * im.height() / im.width()
        q = tilt(x, y - i * gap - (1 - e_out(k)) * 60 - (lift or {}).get(i, 0), w, h, sx, sy)
        out.append(q)
        if k <= 0:
            continue
        on = hot is not None and abs(hot - i) < 1
        hk = 1 - abs(hot - i) if on else 0
        pane(c, im, q, a * k * (alpha if hot is None else lerp(alpha * .55, 1, hk)), mix(edge or 'line', 'y', hk), 2 + 2 * hk, glass=.5)
    return out


# ---------------------------------------------------------------- wind round a low and a high (illustration)
class Wind:
    """Particles drifting along the contours of a drawn pressure pattern. leak: the share of the flow that cuts across them."""
    def __init__(self, seed=3, n=900, centres=((.33, .5, -1, .2), (.72, .48, 1, .22))):
        rng = np.random.default_rng(seed)
        self.p0, self.ph, self.c, self.n = rng.random((n, 2)), rng.random(n), centres, n

    def phi(self, x, y):
        return sum(s * np.exp(-((x - cx) ** 2 + (y - cy) ** 2 * .32) / (2 * r * r)) for cx, cy, s, r in self.c)

    def vel(self, x, y, leak):
        e = 2e-3
        gx = (self.phi(x + e, y) - self.phi(x - e, y)) / (2 * e); gy = (self.phi(x, y + e) - self.phi(x, y - e)) / (2 * e)
        u, v = gy, -gx * 1.0                          # along the contours, anticlockwise round the low on screen (y down)
        return u - leak * gx * .9, v - leak * gy * .9

    def draw(self, c, t, x, y, w, h, a=1.0, leak=0.0, colour='#dff1ff', life=3.2, speed=.045, sw=2.6, trail=14, contours=7, fill=True):
        if a <= 0:
            return
        if fill:
            g = self._bg(int(w // 3), int(h // 3))
            draw_image(c, g, x, y, w, h, a)
        for b, pts in self._iso(contours):
            for seg in pts:
                draw_poly(c, [(x + p[0] * w, y + p[1] * h) for p in seg], mix(LOOK['cold2'], 'muted', .4) if b < 0 else mix(LOOK['hot2'], 'muted', .4), .5 * a, 2)
        age = ((t / life + self.ph) % 1.0)
        born = np.floor(t / life + self.ph)
        px = (self.p0[:, 0] + .381966 * born) % 1; py = (self.p0[:, 1] + .618034 * born) % 1
        steps = 40; dt = age * life / steps
        hist = np.empty((steps + 1, self.n, 2)); hist[0] = np.stack([px, py], 1)
        for s in range(steps):
            u, v = self.vel(px, py, leak)
            px = px + u * dt * speed * 1.0; py = py + v * dt * speed * (w / h) ** 2 * .32
            hist[s + 1] = np.stack([px, py], 1)
        fade = np.sin(np.pi * age) ** .7
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h), True)
        for lv in range(4):
            ids = np.where((fade > lv / 4) & (fade <= (lv + 1) / 4 + 1e-9))[0]
            if not len(ids):
                continue
            b = skia.PathBuilder()
            for i in ids:
                h0 = hist[-min(trail, steps):, i]
                b.moveTo(x + h0[0, 0] * w, y + h0[0, 1] * h)
                for q in h0[3::3]:
                    b.lineTo(x + q[0] * w, y + q[1] * h)
            c.drawPath(b.detach(), paint(colour, a * (lv + 1) / 4 * .85, stroke=sw))
        c.restore()

    @functools.lru_cache(maxsize=8)
    def _bg(self, w, h):
        X, Y = np.meshgrid((np.arange(w) + .5) / w, (np.arange(h) + .5) / h)
        f = self.phi(X, Y).astype(np.float32)
        z = np.zeros((4, 8), np.float32)
        return _img(_flat(f, z, z, h, w, 0., 1., 0., 1., 0., 1., 0., 1., *_cols(), .62, 0., 0.))

    @functools.lru_cache(maxsize=4)
    def _iso(self, n):
        import matplotlib; matplotlib.use('Agg')
        from matplotlib.figure import Figure
        g = np.linspace(0, 1, 160); X, Y = np.meshgrid(g, g); f = self.phi(X, Y)
        cs = Figure().add_subplot().contour(X, Y, f, levels=[s * (k + .5) / n for s in (-1, 1) for k in range(n)][::1] if n else [0], ) if False else \
            Figure().add_subplot().contour(X, Y, f, levels=sorted(s * (k + .5) / n for s in (-1, 1) for k in range(n)))
        return [(lv, [np.asarray(s) for s in segs if len(s) > 3]) for lv, segs in zip(cs.levels, cs.allsegs)]


def legend(c, x, y, a=1.0, lo='falls', hi='rises', w=230, size=24):
    """A blue-to-red colour key, with a word at each end."""
    if a <= 0:
        return
    n = 64
    g = np.linspace(-1, 1, n, dtype=np.float32)[None].repeat(4, 0); z = np.zeros((4, 8), np.float32)
    im = _img(_flat(g, z, z, 12, 256, 0., 1., 0., 1., 0., 1., 0., 1., *_cols(), 1., 0., 0.))
    lw = text(c, lo, x, y + 8, size, 500, LOOK['cold'], a)
    draw_image(c, im, x + lw + 14, y - 9, w, 18, a)
    text(c, hi, x + lw + w + 28, y + 8, size, 500, LOOK['hot'], a)


# ---------------------------------------------------------------- paper figures, tags, cards
@functools.lru_cache(maxsize=16)
def fig(name):
    return skia.Image.open(_need(name + '.png'))


def tag(c, s, x, y, a=1.0, align='left', size=17):
    note(c, s, x, y, a, size, 'y' if s.startswith(('our', 'illustration', 'first and last')) else 'muted', align)


def figcard(c, name, x, y, w=None, h=None, a=1.0, src=None, label=None, pad=10, k=None):
    """A crop (src = x0, y0, x1, y1 as fractions) of a paper figure, top-left (x, y), width w (or height h). Returns (w, h)."""
    im = fig(name)
    sx0, sy0, sx1, sy1 = src or (0, 0, 1, 1)
    asp = (im.height() * (sy1 - sy0)) / (im.width() * (sx1 - sx0))
    if w is None:
        w = h / asp
    h = w * asp
    if a <= 0:
        return w, h
    k = a if k is None else k
    with layer(c, a):
        with xform(c, 0, 0, 0.96 + 0.04 * k, 0, x + w / 2, y + h / 2):
            rrect(c, x - pad, y - pad, w + 2 * pad, h + 2 * pad, 10, fill=CARD)
            r = skia.Rect.MakeLTRB(sx0 * im.width(), sy0 * im.height(), sx1 * im.width(), sy1 * im.height())
            c.drawImageRect(im, r, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True))
    if label:
        note(c, f'{label}  ·  {ARXIV}', x - pad, y + h + pad + 24, a, 16, 'muted')
    return w, h


def question_cards(c, t, qs, y0=340, dy=260, h=220, size=38):
    for i, (q, ti) in enumerate(qs):
        k = ramp(t, ti, 0.9, e_expo)
        if k <= 0:
            continue
        yy = y0 + i * dy
        with layer(c, k):
            with xform(c, 0, (1 - k) * 30):
                panel(c, MX, yy, W - 2 * MX, h)
                line(c, MX + 36, yy + 1, MX + 156, yy + 1, 'y', 1, 4, cap='butt')
                text(c, f'{i + 1}', MX + 50, yy + h * 0.63, 72, 300, 'y', 1, kind='italic')
                rich(c, q, MX + 150, yy + h * 0.45, size, W - 2 * MX - 220, t, ti + 0.3, 0.03, 0.45)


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
        text(c, 'from “Interpretability of AI weather models', x0, 700, 25, 500, 'muted', ramp(t, 1.6, 0.8))
        text(c, 'via intermediate decoding”', x0, 734, 25, 500, 'muted', ramp(t, 1.6, 0.8))
        text(c, 'M. Beylich  ·  K. I. Tempest  ·  T. Selz  ·  G. C. Craig', x0, 792, 26, 500, 'ink', ramp(t, 1.9, 0.8))
        kicker(c, 'preprint  ·  october 2026', x0, 842, ramp(t, 2.3, 0.8), 'muted', 16)
