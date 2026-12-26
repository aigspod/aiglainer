"""Doodles for the sky set, on top of owlkit (owl/videos/numbers) and inkkit (inference/videos/note): globes and maps with real weather on them, six
forecasters with a private handwriting each, their notebooks, and score bars.
The maps are ERA5 (data/weather.npz) and the scores come from `paper()` (data/paper.json, extract_paper.py). Everything else is illustration."""
import functools, json, os
from owlkit import *
from owlkit import cuer                                       # noqa: F401  (scenes hang their cues on words)

_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
SRC = 'Tempest et al. 2026'
PIN = dict(London=(-0.1, 51.5), Paris=(2.3, 48.9), Cairo=(31.2, 30.0), Winnipeg=(-97.1, 49.9), Nairobi=(36.8, -1.3), Lima=(-77.0, -12.0), Oslo=(10.8, 59.9), Reykjavik=(-21.9, 64.1),
           Greenland=(-42.0, 75.0), Antarctica=(20.0, -78.0), Kenya=(37.9, 0.5), Brazil=(-55.0, -8.0))


@functools.lru_cache(None)
def paper():
    return json.load(open(os.path.join(_DATA, 'paper.json')))


def pair(a, b, trained=True):
    """(raw, kept) out of 100 for two of the six, 1 June 2020 (Figs. 13 and 25)."""
    p = paper()['pairs']; return p.get(f'{a}-{b}', p.get(f'{b}-{a}'))[0 if trained else 1]


# ---------------------------------------------------------------- maps and globes
#           cold ............................................ warm
RAMPS = {'real': ('#33527d', '#5b86ad', '#97b9c9', '#cfdfd8', '#f3ead0', '#f3d08a', '#e9a356', '#d5723f', '#b4482f'),
         'A': ('#1f5a5a', '#3b8580', '#6fae9f', '#a9cfba', '#e2ead0', '#f1dba0', '#e6bd62', '#cf9a3a', '#a9762a'),
         'B': ('#4a3a78', '#7360a0', '#a08dc0', '#cbbbd9', '#eee0e2', '#f0c1bd', '#e29593', '#c96a70', '#a14555'),
         'blue': ('#1f3f66', '#3a6791', '#6d99b8', '#a8c7d3', '#dfe8df', '#f0dfb0', '#dcc07a', '#b99a4f', '#8a6f36'),
         'terra': ('#5a4a3a', '#86705a', '#b39e84', '#d8c8ae', '#f1e6cf', '#f2c79a', '#e39a68', '#c56a3e', '#94431f'),
         'odd1': ('#c98a3a', '#e0b465', '#efdba5', '#d9e3c0', '#9fc6b0', '#6ba19c', '#4b7a90', '#5a5a8a', '#7a4a80'),
         'odd2': ('#7d8f3c', '#a9b45c', '#d5d694', '#eee8c9', '#efc9a6', '#dc9a86', '#b96f7e', '#865a86', '#57507f'),
         'grey': ('#6d7a86', '#8b97a0', '#a9b2b8', '#c5cbcd', '#dedfdb', '#cfcdc4', '#b5b2a7', '#99958b', '#7e7a72')}
EDGES = (-28, -14, -4, 4, 11, 18, 24, 29)                      # degrees C between bands
TW, TH = 1440, 721


@functools.lru_cache(None)
def _field(name):
    from scipy.ndimage import zoom
    z = np.load(os.path.join(_DATA, 'weather.npz'))[name].astype(np.float32); z = np.concatenate([z, z[:, :1]], 1)
    return zoom(z, (TH / 121, (TW + 6) / 241), order=1)[:TH, :TW]


@functools.lru_cache(24)
def texture(key='0601', ramp='real', cloud=1.0, warm=1.0, cell=0):
    """The world as a 1440 x 721 picture: temperature in flat bands, cloud in white over it. cell: average over squares that many degrees wide."""
    t, cl = _field('t' + key) / 2.4 - 60, _field('c' + key) / 255
    if cell:
        n = int(round(cell * 4)); h, w = TH // n * n, TW // n * n
        f = lambda z: np.repeat(np.repeat(z[:h, :w].reshape(h // n, n, w // n, n).mean((1, 3)), n, 0), n, 1)
        t, cl = (np.concatenate([f(z), f(z)[-1:].repeat(TH - h, 0)], 0) for z in (t, cl))
    cols = np.array([hexrgb(q) for q in RAMPS[ramp]], np.float32)
    im = cols[np.digitize(t, EDGES)]
    if warm < 1:
        im = 238 + (im - 238) * warm
    k = np.clip((cl - .62) / .3, 0, 1); k = k * k * (3 - 2 * k) * .8 * cloud
    im = im + (np.array([253, 251, 244], np.float32) - im) * k[..., None]
    return np.concatenate([im, np.full((TH, TW, 1), 255, np.float32)], -1).astype(np.uint8)


@functools.lru_cache(None)
def _coasts():
    return [np.array(r, float) for r in json.load(open(os.path.join(_DATA, 'land.json')))]


@functools.lru_cache(16)
def _ortho(d, lat0):
    q = (np.arange(d) + .5) / d * 2 - 1; X, Y = np.meshgrid(q, -q); R2 = X * X + Y * Y; Z = np.sqrt(np.clip(1 - R2, 0, 1)); p = math.radians(lat0)
    lat = np.arcsin(np.clip(Y * math.cos(p) + Z * math.sin(p), -1, 1)); lon = np.arctan2(X, Z * math.cos(p) - Y * math.sin(p))
    return np.clip(((90 - np.degrees(lat)) * 4).astype(int), 0, TH - 1), np.degrees(lon) * 4, R2 <= 1


def spot(x, y, r, lon, lat, lon0, lat0=18.0):
    """Where a place sits on a globe at (x, y): (px, py, visible)."""
    la, lo, p = math.radians(lat), math.radians(lon - lon0), math.radians(lat0)
    X = math.cos(la) * math.sin(lo); Y = math.sin(la) * math.cos(p) - math.cos(la) * math.cos(lo) * math.sin(p); Z = math.sin(la) * math.sin(p) + math.cos(la) * math.cos(lo) * math.cos(p)
    return x + r * X, y - r * Y, Z > .02


def globe(c, x, y, r, t=0.0, lon0=0.0, lat0=18.0, key='0601', ramp='real', a=1.0, cloud=1.0, coast=1.0, rim=6, seed=900, half=None, cell=0, warm=1.0):
    """A globe with real weather, seen from above (lon0, lat0). half: 'left' or 'right' draws only that half."""
    if a <= .003 or r < 4:
        return
    d = int(min(640, 2 * r)); iy, dx, inside = _ortho(d, round(lat0, 1)); tx = texture(key, ramp, cloud, warm, cell)
    im = tx[iy, ((dx + (lon0 % 360) * 4).astype(int)) % TW].copy(); im[~inside] = 0
    img = skia.Image.fromarray(np.ascontiguousarray(im), colorType=skia.kRGBA_8888_ColorType)
    with layer(c, a):
        c.save()
        if half:
            c.clipRect(skia.Rect.MakeLTRB(x - r - 9 if half == 'left' else x, y - r - 9, x if half == 'left' else x + r + 9, y + r + 9), True)
        circle(c, x, y, r, fill=RAMPS[ramp][3]); draw_image(c, img, x - r, y - r, 2 * r, 2 * r)
        if coast > 0:
            p, la0 = skia.Path(), math.radians(lat0)
            for q in _coasts():
                lo, la = np.radians(q[:, 0] - lon0), np.radians(q[:, 1])
                Z = np.sin(la) * math.sin(la0) + np.cos(la) * np.cos(lo) * math.cos(la0)
                X, Y = x + r * np.cos(la) * np.sin(lo), y - r * (np.sin(la) * math.cos(la0) - np.cos(la) * np.cos(lo) * math.sin(la0)); up = False
                for i in range(len(q)):
                    if Z[i] <= .01:
                        up = False
                    elif up:
                        p.lineTo(X[i], Y[i])
                    else:
                        p.moveTo(X[i], Y[i]); up = True
            c.drawPath(p, paint(INK, .8 * coast, stroke=max(1.6, r / 105)))
        sh = skia.GradientShader.MakeRadial((x - .3 * r, y - .35 * r), 1.45 * r, [skia.Color(255, 250, 235, 40), skia.Color(27, 42, 68, 0), skia.Color(27, 42, 68, 95)], [0, .5, 1])
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=sh))
        ring(c, x, y, r, t, w=rim, seed=seed, amp=.9)
        c.restore()


def flat(c, x, y, w, t=0.0, key='0601', ramp='real', lon0=0.0, a=1.0, cloud=1.0, coast=1.0, cell=0, seed=905, lats=(84, -80), rim=5, rot=0.0, warm=1.0, label=None):
    """A flat map, w wide, centred on longitude lon0. Returns its height."""
    h = w * (lats[0] - lats[1]) / 360
    if a <= .003:
        return h
    tx = texture(key, ramp, cloud, warm, cell)
    tx = np.roll(tx, int(round((180 - lon0) * 4)), 1)[int((90 - lats[0]) * 4):int((90 - lats[1]) * 4)]
    with layer(c, a):
        c.save(); c.rotate(rot, x + w / 2, y + h / 2); rrect(c, x + 7, y + 10, w, h, 4, fill='shadow', fa=.22)
        draw_image(c, skia.Image.fromarray(np.ascontiguousarray(tx), colorType=skia.kRGBA_8888_ColorType), x, y, w, h)
        if coast > 0:
            c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h), True); p = skia.Path()
            for q in _coasts():
                X = (q[:, 0] - lon0 + 180) % 360; Y = y + (lats[0] - q[:, 1]) / (lats[0] - lats[1]) * h
                for i in range(len(q)):
                    (p.lineTo if i and abs(X[i] - X[i - 1]) < 180 else p.moveTo)(x + X[i] / 360 * w, Y[i])
            c.drawPath(p, paint(INK, .8 * coast, stroke=max(1.4, w / 560))); c.restore()
        box(c, x, y, w, h, t, w=rim, seed=seed)
        c.restore()
    if label:
        text(c, label, x + w / 2, y + h + 38, 28, 500, 'muted', a, 'center')
    return h


def onflat(x, y, w, lon, lat, lon0=0.0, lats=(84, -80)):
    return x + ((lon - lon0 + 180) % 360) / 360 * w, y + (lats[0] - lat) / 360 * w


def pin(c, x, y, name='', a=1.0, colour=RUST, size=30, side=1, r=9, halo=True):
    if a <= .003:
        return
    circle(c, x, y, r, fill=colour, stroke=INK, sw=3, a=a)
    if name:
        wd = text_width(name, size, 700)
        if halo:
            rrect(c, x + (16 if side > 0 else -24 - wd), y - size * .78, wd + 10, size * 1.12, 6, fill='#fffaf0', fa=.86 * a, a=a)
        text(c, name, x + 21 * side, y + size * .12, size, 700, 'ink', a, 'left' if side > 0 else 'right')


LINKS = (('London', 'Paris', 1), ('Oslo', 'London', 1), ('London', 'Cairo', 0), ('Lima', 'Nairobi', 1), ('Oslo', 'Nairobi', 0))


def links(c, x, y, w, t, t0, a=1.0, step=.55, ramp_='A', key='0601'):
    """A flat map with lines between places: green where the two lists are alike, a broken red where they aren't."""
    flat(c, x, y, w, t, key=key, ramp=ramp_, a=a, warm=.7)
    for i, (p, q, ok) in enumerate(LINKS):
        k = a * ramp(t, t0 + step * i, .5)
        (x0, y0), (x1, y1) = (onflat(x, y, w, *PIN[z]) for z in (p, q))
        if ok:
            arrowish(c, x0, y0, x1, y1, t, '#2f7a55', k, 7)
        else:
            line(c, x0, y0, x1, y1, '#c0392b', .9 * k, 4, dash=[10, 9])
    for p in ('London', 'Paris', 'Oslo', 'Cairo', 'Lima', 'Nairobi'):
        pin(c, *onflat(x, y, w, *PIN[p]), a=a, r=7)


def arrowish(c, x0, y0, x1, y1, t, colour, k, w):
    d = math.hypot(x1 - x0, y1 - y0); u = np.linspace(0, 1, 12); h = min(60, .22 * d + 8)
    ink(c, np.stack([x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - h * np.sin(np.pi * u)], 1), t, w, colour, k, 5, .8, prog=k)


# ---------------------------------------------------------------- the six forecasters
WHO = ('GCsmall', 'GCstd', 'GCop', 'AIFS', 'Aurora', 'Arches')
NAME = dict(GCsmall='GraphCast small', GCstd='GraphCast standard', GCop='GraphCast operational', AIFS='the European AI', Aurora='Aurora', Arches='ArchesWeather')
FILL = dict(GCsmall='#a8d3c4', GCstd='#8dc4b3', GCop='#73b3a2', AIFS='#93b5d6', Aurora='#bfaadb', Arches='#e3a078')
DARK = dict(GCsmall='#2f7a68', GCstd='#2f7a68', GCop='#2f7a68', AIFS='#2f6690', Aurora='#6d4f96', Arches='#a8512a')
SIZE = dict(GCsmall=.8, GCstd=.92, GCop=1.04, AIFS=1.0, Aurora=1.0, Arches=1.0)
RAMP = dict(GCsmall='A', GCstd='A', GCop='A', AIFS='blue', Aurora='B', Arches='terra')       # the made-up coloring of each one's picture
BLANK = '#d3d3cb'


def ai(c, who, x, y, s=1.0, t=0.0, a=1.0, look=(0.0, 0.0), mood=.4, blank=0.0, label=None, act=0.0, seed=None, lab=30, dials=0.0):
    """One forecaster, feet at (x, y), about 250 wide and 330 tall. blank 0..1: drains the colour out (never trained). dials: shows its settings on its belly."""
    if a <= .003 or s <= .01:
        return
    seed = seed or 1000 + 40 * WHO.index(who); f = mix(FILL[who], BLANK, blank); d_ = mix(DARK[who], '#6d6f70', blank); z = s * SIZE[who]; pale = mix(f, '#ffffff', .5); gc = who[:2] == 'GC'
    with layer(c, a), xform(c, x, y, z):
        b = 2.5 * math.sin(1.7 * t + seed) + act * 2.5 * math.sin(29 * t)
        if who != 'Arches':
            for d in (-1, 1):
                ink(c, [(46 * d, -40), (46 * d, 0), (68 * d, 0)], t, 8, seed=seed + 1 + d)
        c.save(); c.translate(0, b); ey = -212
        for d in (-1, 1):                                                     # arms
            ink(c, smooth([(98 * d, -120), (128 * d, -96), (118 * d, -58 - 14 * act * math.sin(9 * t))], False), t, 8, seed=seed + 4 + d)
        if gc:                                                                # round, with a mesh, and a weathervane on top
            line(c, 0, -280, 0, -330, INK, 1, 6); wv = 16 * math.sin(.9 * t + seed)
            ink(c, [(-34, -330 - wv * .4), (34, -330 + wv * .4)], t, 6, seed=seed + 7); ink(c, [(16, -344 + wv * .3), (38, -330 + wv * .4), (16, -316 + wv * .3)], t, 6, RUST if blank < .5 else INK, seed=seed + 8)
            ring(c, 0, -156, 126, t, w=7, fill=f, seed=seed + 9)
            for p in (((-104, -92), (-52, -134), (0, -92), (52, -134), (104, -92)), ((-52, -134), (52, -134)), ((-72, -54), (0, -92), (72, -54)), ((-104, -92), (104, -92)), ((-52, -92), (-72, -54), (0, -34), (72, -54), (52, -92))):
                ink(c, p, t, 3.5, d_, .55, seed + 10 + len(p), .8)
        elif who == 'AIFS':                                                   # a tower, with a wind gauge
            line(c, 0, -300, 0, -346, INK, 1, 6)
            for k in range(3):
                q = 2.4 * t + k * 2.094; line(c, 0, -346, 44 * math.cos(q), -346 + 7 * math.sin(q), INK, 1, 5); circle(c, 48 * math.cos(q), -346 + 8 * math.sin(q), 11, fill=RUST if blank < .5 else '#b5b5ad', stroke=INK, sw=4)
            ink(c, [(-92, -36), (-104, -262), (-66, -300), (66, -300), (104, -262), (92, -36)], t, 7, fill=f, seed=seed + 9, closed=True)
            for k in range(4):
                line(c, -78 + 3 * k, -128 + 24 * k, 78 - 3 * k, -128 + 24 * k, d_, .5, 4)
        elif who == 'Aurora':                                                 # a bell with a curtain of light for a hem
            hem = [(118 - 236 * k / 12, -48 + 14 * math.sin(k * 1.9 + 1.6 * t)) for k in range(13)]
            top = [(-122, -110), (-108, -210), (-62, -282), (0, -304), (62, -282), (108, -210), (122, -110)]
            ink(c, smooth(top, False).tolist() + hem, t, 7, fill=f, seed=seed + 9, closed=True)
            for k in range(7):
                q = -84 + 28 * k; line(c, q, -132 - 8 * math.sin(k + t), q + 4, -60 + 10 * math.sin(k * 1.9 + 1.6 * t), mix('#6fc49a', '#a8a8a0', blank), .85, 9)
            circle(c, 0, -322, 11, fill='#f2b93b' if blank < .5 else '#b5b5ad', stroke=INK, sw=4)
        else:                                                                 # an arch: two pillars and a round top
            u = np.linspace(math.pi, 0, 15); o = [(122 * math.cos(q), -178 - 122 * math.sin(q)) for q in u]; i_ = [(46 * math.cos(q), -78 - 46 * math.sin(q)) for q in u[::-1]]
            ink(c, [(-122, 0)] + o + [(122, 0), (46, 0)] + i_ + [(-46, 0)], t, 7, fill=f, seed=seed + 9, closed=True)
            for q in np.linspace(math.pi * .98, .02 * math.pi, 8):
                line(c, 104 * math.cos(q), -178 - 104 * math.sin(q), 120 * math.cos(q), -178 - 120 * math.sin(q), d_, .8, 4)
            for d in (-1, 1):
                for k in range(2):
                    line(c, 52 * d, -30 - 42 * k, 116 * d, -30 - 42 * k, d_, .55, 4)
        if dials > 0:
            r = np.random.default_rng(seed)
            for k in range(4):
                dial(c, -57 + 38 * k, -96, 17, r.uniform(-2.5, 2.5) + 5 * dials * (1 - dials) * math.sin(4 * t + k), t, min(1, 2 * dials), seed + k)
        rrect(c, -70, ey - 36, 140, 84, 34, fill=pale, fa=.92)
        op = 1 if (t * .26 + seed * .137) % 1 > .035 else .12
        for d in (-1, 1):
            ring(c, 33 * d, ey, 23, t, ry=23 * op, w=5, fill='#ffffff', seed=seed + 22 + d)
            if op == 1:
                if blank > .6:                                                # nobody home: a small open ring for a pupil
                    ring(c, 33 * d + 8 * look[0], ey + 8 * look[1], 7, t, w=3.5, seed=seed + 25 + d, amp=.4)
                else:
                    circle(c, 33 * d + 9 * look[0], ey + 9 * look[1], 9.5, fill=INK); circle(c, 33 * d + 9 * look[0] + 4, ey - 4 + 9 * look[1], 3, fill='#ffffff')
        u = np.linspace(-1, 1, 9); m = mood * (1 - blank); ink(c, np.stack([20 * u, ey + 34 + 9 * m * (1 - u ** 2) - 3 * m], 1), t, 5, seed=seed + 27, amp=.6)
        c.restore()
    if label:
        for i, q in enumerate(label.split('\n')):
            text(c, q, x, y + (i + 1) * lab * 1.24 + 6, lab, 600 if i == 0 else 500, 'ink' if i == 0 else 'muted', a, 'center')


def thought(c, x, y, r, t, ramp='real', a=1.0, lon=-10.0, to=(0, 1), key='0601', seed=950, shift=0.0, word=None):
    """A thought bubble with a globe in it (or a word); `to`: which way the little bubbles trail."""
    if a <= .003:
        return
    with layer(c, a), xform(c, x, y, .85 + .15 * a):
        n = 9; q = np.linspace(0, 2 * math.pi, n, endpoint=False) + .2; R = r * 1.2
        for k, v in enumerate((1.42, 1.68)):
            ring(c, to[0] * r * v + 0, to[1] * r * v, r * (.13 - .05 * k), t, w=4.5, fill='#fffdf6', seed=seed + k)
        for f, w in ((INK, 9), ('#fffdf6', 0)):
            for v in q:
                circle(c, R * math.cos(v) * .86, R * math.sin(v) * .86, r * .47 + (w and 5), fill=f)
        circle(c, 0, 0, R, fill='#fffdf6')
        if word:
            text(c, word, 0, r * .42, r * 1.25, 700, 'c', 1, 'center')
        else:
            globe(c, 0, 0, r, t, lon, 20, key, ramp, rim=4, seed=seed + 3)


# ---------------------------------------------------------------- handwriting and notebooks
def hand_of(who):
    return 'GC' if who[:2] == 'GC' else who


@functools.lru_cache(None)
def _glyph(script, k):
    """One made-up sign, in a 1 x 1 box standing on y = 0."""
    r = np.random.default_rng(7 * k + dict(GC=11, AIFS=2003, Aurora=4001, Arches=6007)[script]); p = skia.Path()
    if script == 'GC':                                                        # joined-up loops
        n = int(r.integers(1, 4)); u = np.linspace(0, 1, 26); up = r.choice([.45, .75, 1.0]); q = np.stack([.05 + .9 * u + .16 * np.sin(2 * math.pi * n * u), -.05 - up * (.5 - .5 * np.cos(2 * math.pi * n * u)) * np.interp(u, [0, .5, 1], r.uniform(.45, 1, 3))], 1)
        p.moveTo(*q[0]); [p.lineTo(*v) for v in q[1:]]
        if r.random() < .3:
            p.addCircle(.5, -1.02, .05)
    elif script == 'AIFS':                                                    # straight cuts, like runes
        x = r.choice([.25, .5, .75]); p.moveTo(x, 0); p.lineTo(x, -1)
        for _ in range(int(r.integers(1, 4))):
            y0 = r.choice([-1, -.75, -.5, -.25]); x1 = r.choice([0., 1.]); p.moveTo(x, y0); p.lineTo(.5 * (x + x1) + .25 * (x1 - x), y0 + r.choice([-.25, .25, .3]))
        if r.random() < .35:
            p.moveTo(.05, 0); p.lineTo(.95, 0)
    elif script == 'Aurora':                                                  # stacks of little waves
        for j in range(int(r.integers(2, 5))):
            y0 = -.1 - .25 * j; w = r.uniform(.4, 1); x0 = r.uniform(0, 1 - w); s = r.choice([-1, 1]); p.moveTo(x0, y0); p.cubicTo(x0 + w * .33, y0 - .22 * s, x0 + w * .66, y0 + .22 * s, x0 + w, y0)
    else:                                                                     # arches and dots
        n = int(r.integers(1, 3))
        for j in range(n):
            h = r.uniform(.4, 1); x0, x1 = j / n + .06, (j + 1) / n - .06; p.moveTo(x0, 0); p.lineTo(x0, -h * .55); p.cubicTo(x0, -h * 1.1, x1, -h * 1.1, x1, -h * .55); p.lineTo(x1, 0)
        for j in range(int(r.integers(0, 3))):
            p.addCircle(.2 + .3 * j, r.choice([-1.02, -.14]), .055)
    return p


GROUP = dict(London=1, Paris=1, Oslo=1, Reykjavik=2, Cairo=3, Nairobi=4, Lima=4, Kenya=4, Brazil=4, Greenland=5, Antarctica=5, Winnipeg=1)


def signs(who, place, n):
    """Which signs fill a page. Places in one group share about four signs in five; other pages share almost none. Made up."""
    base = np.random.default_rng(GROUP.get(place, 9) * 101).integers(0, 90, n); r = np.random.default_rng(sum(map(ord, place)) * 7 + 3); own = r.random(n) < .2
    return np.where(own, r.integers(90, 180, n), base), own


def write(c, who, ks, x, y, w, size=30, lead=1.5, colour=None, a=1.0, prog=1.0, hot=None, hotc=RUST, sw=None, gap=1.18):
    """A run of signs, wrapped in w. hot: a list of booleans; those signs are drawn in hotc."""
    if a <= .003:
        return
    n = max(1, int(w // (size * gap))); p, h, m = skia.Path(), skia.Path(), skia.Matrix()
    for i, k in enumerate(ks[:int(math.ceil(len(ks) * clamp(prog)))]):
        m.setAll(size * (.78 if hand_of(who) == 'AIFS' else 1), 0 if hand_of(who) != 'GC' else -.18 * size, x + (i % n) * size * gap, 0, size, y + (i // n + 1) * size * lead, 0, 0, 1)
        (h if hot is not None and hot[i] else p).addPath(_glyph(hand_of(who), int(k)), m)
    sw = sw or max(1.6, size * .085); c.drawPath(p, paint(colour or INK, a, stroke=sw))
    if hot is not None:
        c.drawPath(h, paint(hotc, a, stroke=sw * 1.35))


def leaf(c, who, place, x, y, w=330, h=420, t=0.0, a=1.0, rot=0.0, size=32, prog=1.0, match=None, title=True, seed=0, fill=PAPER, top=46):
    """One notebook page for one place, in that forecaster's own signs. match: 0..1 lights the signs it shares with the page of the same group."""
    if a <= .003:
        return
    with layer(c, a):
        c.save(); c.rotate(rot, x + w / 2, y + h / 2); rrect(c, x + 7, y + 11, w, h, 5, fill='shadow', fa=.22); box(c, x, y, w, h, t, w=5, fill=fill, seed=920 + seed)
        line(c, x + 6, y + top + 20, x + w - 6, y + top + 20, '#c0392b', .35, 2.5)
        if title:
            text(c, place, x + 24, y + top + 4, top * .9, 700, 'ink', 1, kind='hand')
        cols = int((w - 44) // (size * 1.18)); rows = int((h - top - 44) // (size * 1.5)); ks, own = signs(who, place, cols * rows)
        write(c, who, ks, x + 24, y + top + 22, w - 44, size, prog=prog, hot=None if match is None or match < .02 else ~own, hotc=mix(INK, RUST, match or 0), colour=mix(INK, '#b9b3a4', .75 * (match or 0)))
        c.restore()


def notebook(c, who, x, y, s=1.0, t=0.0, a=1.0, rot=0.0, blank=0.0):
    """A closed notebook, centred at (x, y), 200 x 260, with a line of its owner's signs on the label."""
    if a <= .003 or s <= .01:
        return
    f = mix(DARK[who], '#8d8f8c', blank)
    with layer(c, a), xform(c, x, y, s):
        c.save(); c.rotate(rot); rrect(c, -92, -120, 200, 260, 8, fill='shadow', fa=.25)
        box(c, -92, -124, 200, 256, t, r=6, w=5, fill=PAPER, seed=941); box(c, -100, -130, 200, 260, t, r=8, w=6, fill=mix(f, '#ffffff', .18), seed=940); rrect(c, -100, -130, 30, 260, 6, fill=INK, fa=.28)
        box(c, -56, -92, 138, 78, t, r=4, w=4, fill='#fbf4e2', seed=942)
        if blank < .5:
            write(c, who, signs(who, 'London', 8)[0], -44, -88, 126, 26, 1.25)
        c.restore()


# ---------------------------------------------------------------- scores
def bar(c, x, y, w, h, raw, kept, colour, a=1.0, t=0.0, k_raw=1.0, k_cut=0.0, num=True, seed=960, size=54, label=None, sub=None, zero=True):
    """A score out of 100. k_raw grows the raw score; k_cut 0..1 takes it down to what the globe test leaves, with the old end kept as a ghost."""
    if a <= .003:
        return
    v = lerp(raw * k_raw, kept, k_cut); fx = lambda q: x + w * q / 100
    box(c, x, y, w, h, t, w=4, fill='#fffaf0', a=a, seed=seed, amp=1)
    if k_cut > .02:
        rrect(c, x + 3, y + 3, max(0, w * raw / 100 - 6), h - 6, 3, fill=colour, fa=.13 * a, a=a); line(c, fx(raw), y + 4, fx(raw), y + h - 4, colour, .6 * a, 3, dash=[7, 7])
    if v > .4:
        rrect(c, x + 3, y + 3, max(1, w * v / 100 - 6), h - 6, 3, fill=colour, fa=.34 * a, a=a); hatch(c, x + 3, y + 3, max(1, w * v / 100 - 6), h - 6, colour, .85 * a, 14, 4, seed); ink(c, [(fx(v), y + 2), (fx(v), y + h - 2)], t, 5, colour, a, seed + 1, .8)
    if label:
        text(c, label, x, y - 18, 34, 600, 'ink', a)
    if sub:
        text(c, sub, x + w, y - 18, 26, 500, 'muted', a, 'right')
    if num:
        text(c, str(int(round(v))), x + w + 24, y + h / 2 + size * .36, size, 700, colour, a * min(1, 4 * k_raw))


def big_score(c, v, x, y, size=170, colour='ink', a=1.0, sub=None, subsize=30):
    text(c, str(int(round(v))), x, y, size, 700, colour, a, 'center')
    if sub:
        text(c, sub, x, y + subsize * 1.6, subsize, 500, 'muted', a, 'center')


def person(c, x, y, s=1.0, t=0.0, a=1.0, coat='#7fa9c4', hat=RUST, look=0.0, mood=.6, seed=980, wave=0.0):
    """Somebody from the waist up; (x, y) is the middle of the waist. About 230 wide and 330 tall."""
    if a <= .003:
        return
    with layer(c, a), xform(c, x, y, s):
        b = 2 * math.sin(1.5 * t + seed)
        ink(c, smooth([(-112, 0), (-106, -90), (-64, -142), (0, -152), (64, -142), (106, -90), (112, 0)], False), t, 6.5, fill=coat, seed=seed); ink(c, [(-26, -148), (0, -104), (26, -148)], t, 5, fill=PAPER, seed=seed + 1)
        line(c, 0, -104, 0, -4, INK, .5, 4)
        c.save(); c.translate(0, b); ring(c, 0, -214, 66, t, w=6, fill='#f1cda6', seed=seed + 2)
        ink(c, smooth([(-72, -232), (-56, -286), (0, -304), (56, -286), (72, -232)], False), t, 6, fill=hat, seed=seed + 3, closed=True); ink(c, [(-92, -234), (92, -234)], t, 9, seed=seed + 4)
        for d in (-1, 1):
            circle(c, 24 * d + 8 * look, -208, 7, fill=INK)
        u = np.linspace(-1, 1, 9); ink(c, np.stack([22 * u + 6 * look, -182 + 11 * mood * (1 - u ** 2)], 1), t, 5, seed=seed + 5, amp=.6); c.restore()


def ones(c, x, y, w, rows, t, seed=0, a=1.0, size=26, cols=1, near=None, mixk=0.0, colour='ink', lead=1.42):
    """A list of made-up numbers. near: another seed whose numbers it follows closely."""
    r = np.random.default_rng(5000 + (near if near is not None else seed)); v = r.normal(0, 1, rows * cols)
    if near is not None:
        v = v + .12 * np.random.default_rng(6000 + seed).normal(0, 1, rows * cols)
    for i in range(rows):
        for j in range(cols):
            text(c, f'{v[i * cols + j]:+.2f}'.replace('-', '−'), x + w * j / cols, y + (i + 1) * size * lead, size, 500, colour, a, kind='mono')
