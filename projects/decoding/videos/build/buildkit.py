"""buildkit: drawing for `build` and its two shorts.
  tile(row, k)          the paper's Fig. 3 (GraphCast latent channel 95) on our night colours: row 'raw'|'fixed', k 0..8 = after stage 0, 2, .. 16
  digits(c, t, ...)     a cloud of drifting numbers (illustration)
  stagepane(c, ...)     one standing glass pane;  panes(c, ...) sixteen in a row, with a light passing through
  morph_tile(c, row, d, x, y, s)   the tile at fractional depth d (0..16), cross-faded between the paper's panels"""
from decokit import *
from decokit import _img, _cols, _flat, _need
from scipy.spatial import cKDTree


@functools.lru_cache(maxsize=1)
def _f3():
    from PIL import Image
    return np.asarray(Image.open(_need('fig3.png')).convert('RGB')).astype(float)


@functools.lru_cache(maxsize=20)
def tile(row, k):
    from matplotlib import colormaps
    q = 3412 / 1700
    x0, y0 = int((42 + 169.4 * k + 7) * q), int(((65 if row == 'raw' else 239) + 8) * q)
    n = int(147 * q)
    p = _f3()[y0:y0 + int(150 * q), x0:x0 + n]
    lut = colormaps['RdBu_r'](np.linspace(0, 1, 256))[:, :3] * 255
    d, i = cKDTree(lut).query(p.reshape(-1, 3))
    v = (i.reshape(p.shape[:2]) / 127.5 - 1).astype(np.float32)
    v[d.reshape(v.shape) > 25] = 0
    z = np.zeros((4, 8), np.float32)
    return _img(_flat(v, z, z, 600, 600, 0., 1., 0., 1., 0., 1., 0., 1., *_cols(), .95, .5, 0.))


def put(c, im, x, y, s, a=1.0, edge='line', r=14, sw=2):
    if a <= .003:
        return
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, s, s), r, r), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, s, s), paint(LOOK['sea'], a))
    p = skia.Paint(AntiAlias=True); p.setAlphaf(clamp(a))
    c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, s, s), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p); c.restore()
    if edge:
        rrect(c, x, y, s, s, r, stroke=edge, sw=sw, a=a)


def morph_tile(c, row, d, x, y, s, a=1.0, edge='line', sw=2):
    """Depth d in stages, 0..16; holds on each panel, then cross-fades."""
    u = clamp(d / 2, 0, 8); k = min(7, int(u)); f = e_io(clamp((u - k - .45) / .55))
    put(c, tile(row, k), x, y, s, a, None)
    put(c, tile(row, k + 1), x, y, s, a * f, None)
    rrect(c, x, y, s, s, 14, stroke=edge, sw=sw, a=a)


def stage_of(d):
    return 2 * int(round(clamp(d / 2, 0, 8)))


_R = np.random.default_rng(11)
_DG = [(float(u), float(v), float(z), f'{q:+.2f}') for u, v, z, q in zip(_R.random(420), _R.random(420), _R.random(420), _R.normal(0, .8, 420))]


def digits(c, t, x, y, w, h, a=1.0, n=260, colour='cold', size=19, hole=None):
    """hole: (cx, cy, r) keeps the numbers outside a circle dim and inside bright."""
    if a <= .01:
        return
    for i, (u, v, z, s) in enumerate(_DG[:n]):
        yy = (v + t * (.010 + .018 * z)) % 1
        px, py = x + u * w, y + yy * h
        e = min(1, 8 * min(yy, 1 - yy))
        k = e * (.25 + .6 * z) * (.65 + .35 * math.sin(1.7 * t + 9 * u + 5 * v))
        if hole:
            k *= .45
            if math.hypot(px - hole[0], py - hole[1]) < hole[2]:
                continue
        text(c, s, px, py, size * (.75 + .5 * z), 500, LOOK['cold2'] if s[0] == '-' else LOOK['hot2'], a * k, 'center', kind='mono')


def stagepane(c, x, y, w, h, lit=0.0, a=1.0, skew=.22, colour=None, alpha=.20):
    """A standing pane seen at an angle; (x, y) centre."""
    colour = colour or LOOK['cold']
    d = h * skew / 2
    q = ((x - w / 2, y - h / 2 + d), (x + w / 2, y - h / 2 - d), (x + w / 2, y + h / 2 - d), (x - w / 2, y + h / 2 + d))
    b = skia.PathBuilder(); b.moveTo(*q[0])
    for p in q[1:]:
        b.lineTo(*p)
    b.close(); path = b.detach()
    g = skia.GradientShader.MakeLinear([skia.Point(*q[0]), skia.Point(*q[2])], [col(LOOK['cold2'], a * (alpha + .5 * lit)), col(colour, a * (alpha * .5 + .35 * lit)), col(colour, a * (alpha * .8 + .2 * lit))], [0, .5, 1])
    c.drawPath(path, skia.Paint(AntiAlias=True, Shader=g))
    c.drawPath(path, paint(mix(colour, '#ffffff', .25 + .7 * lit), a * (.55 + .45 * lit), stroke=2 + 2 * lit))


def glow(c, x, y, r, colour, a=1.0):
    if a <= 0:
        return
    sh = skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col('#ffffff', .95 * a), col(colour, .55 * a), col(colour, 0)], [0, .22, 1])
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=sh))


def panes(c, x0, x1, y, h, shown, pos=None, a=1.0, w=44, n=16, trail=True):
    """Sixteen panes from x0 to x1. shown: how many have arrived; pos: where the light is (in stages, 0..17) or None."""
    dx = (x1 - x0) / (n - 1)
    for i in range(n):
        k = e_out(clamp((shown - i) / 1.6))
        if k <= 0:
            continue
        lit = 0 if pos is None else math.exp(-((pos - i - 1) / .55) ** 2)
        stagepane(c, x0 + i * dx, y - 50 * (1 - k), w, h, lit, a * k)
    if pos is not None and -1 < pos < n + 2:
        glow(c, x0 + (pos - 1) * dx, y, 70, LOOK['hot2'], a)


def km(n):
    return 20015.0 / n


def big(c, s, x, y, size=52, colour='ink', a=1.0, align='left', kind='italic', w=400):
    text(c, s, x, y, size, w, colour, a, align, kind=kind)
