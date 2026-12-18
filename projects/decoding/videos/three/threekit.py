"""threekit: drawing for `three` and its shorts (the observatory: three arched windows).

arch(c, x, y, w, h, colour, a)          a window frame;  in_arch(...): context manager that clips to it
mesh(c, x, y, r, lon, lat, t, a)        a net of points round a globe, with messages running along the threads (illustration)
funnel(c, x, y, s, t, a, head)          Aurora's map sizes as upright panes: 1, 1/2, 1/4, 1/4, 1/2, 1 (true ratios, Fig. 2)
gale(c, t, x, y, w, h, a, bend, centres)  particles on a drawn pressure map; bend 0 (straight in) .. 1 (along the lines)
porthole(c, x, y, r, number, t, a)      a drawn pattern whose size is wave number `number`, on a 45-degree-wide view of the globe
tube(c, x, y, w, h, level, colour, t)   a glass whose liquid stands at `level` (1 = the line)
along(curve, d)                         a CURVES list read at depth d (0..1)"""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from decokit import *
import decokit
from look import MAPS
decokit.look(**MAPS)

ORDER = ('graphcast', 'aurora', 'arches')
PRESS, MOIST = 'y', 'x'
EDGES = dict(graphcast=(), aurora=(6, 16, 24, 32, 42), arches=(4, 16, 28))


def along(v, d):
    return float(np.interp(clamp(d) * (len(v) - 1), np.arange(len(v)), v))


def curve(kind, model, key=None):
    v = CURVES[kind][NAME[model]]
    return v if key is None else v[key]


# ---------------------------------------------------------------- windows
def arch_path(x, y, w, h):
    b = skia.PathBuilder(); r = w / 2
    b.moveTo(x, y + h); b.lineTo(x, y + r)
    b.arcTo(skia.Rect.MakeXYWH(x, y, w, w), 180, 180, False)
    b.lineTo(x + w, y + h); b.close()
    return b.detach()


class in_arch:
    def __init__(self, c, x, y, w, h):
        self.c, self.p = c, arch_path(x, y, w, h)
    def __enter__(self):
        self.c.save(); self.c.clipPath(self.p, True)
    def __exit__(self, *a):
        self.c.restore()


def arch(c, x, y, w, h, colour, a=1.0, lit=1.0, sw=4):
    if a <= 0:
        return
    sh = skia.GradientShader.MakeRadial(skia.Point(x + w / 2, y + h * .5), h * .75, [col(colour, .22 * lit * a), col(colour, .05 * lit * a), col(colour, 0)], [0, .6, 1])
    c.drawPath(arch_path(x, y, w, h), skia.Paint(AntiAlias=True, Shader=sh))
    d = 12
    c.drawPath(arch_path(x - d, y - d, w + 2 * d, h + 2 * d), paint(mix('line', colour, .25 * lit), a, stroke=2))
    c.drawPath(arch_path(x, y, w, h), paint(mix('line', colour, lit), a, stroke=sw))


def glowline(c, pts, colour, a=1.0, w=5, prog=1.0):
    draw_poly(c, pts, colour, .18 * a, w * 3.4, prog)
    draw_poly(c, pts, colour, a, w, prog)


def xline(c, fy, x0, x1, d, colour, a=1.0, w=5, n=240):
    """A curve fy(u), u in 0..1, drawn as far as u = d, with a dot at its head."""
    if a <= 0 or d <= 0:
        return
    us = [u for u in np.linspace(0, 1, n) if u < d] + [d]
    pts = [(lerp(x0, x1, u), fy(u)) for u in us]
    if len(pts) > 1:
        glowline(c, pts, colour, a, w)
    circle(c, *pts[-1], 10, fill=colour, a=a)


# ---------------------------------------------------------------- GraphCast's net
@functools.lru_cache(maxsize=4)
def ico(level):
    p = (1 + 5 ** .5) / 2
    v = [np.array(q, float) / np.linalg.norm(q) for q in ((-1, p, 0), (1, p, 0), (-1, -p, 0), (1, -p, 0), (0, -1, p), (0, 1, p), (0, -1, -p), (0, 1, -p), (p, 0, -1), (p, 0, 1), (-p, 0, -1), (-p, 0, 1))]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    for _ in range(level):
        mid, g = {}, []
        def m(a, b):
            k = (min(a, b), max(a, b))
            if k not in mid:
                q = v[a] + v[b]; v.append(q / np.linalg.norm(q)); mid[k] = len(v) - 1
            return mid[k]
        for a, b, d in f:
            x, y, z = m(a, b), m(b, d), m(d, a)
            g += [(a, x, z), (b, y, x), (d, z, y), (x, y, z)]
        f = g
    e = sorted({(min(a, b), max(a, b)) for t in f for a, b in (t[:2], t[1:], (t[2], t[0]))})
    return np.array(v), np.array(e)


def mesh(c, x, y, r, lon, lat, t, a=1.0, level=3, grow_=1.0, colour=GC, rounds=None):
    """grow_ 0..1 lays the net from the left edge; rounds: if given, the number of message rounds so far (lights nodes in waves)."""
    if a <= 0:
        return
    v, e = ico(level)
    lo, la = math.radians(lon), math.radians(lat)
    X = v[:, 0] * math.cos(lo) - v[:, 1] * math.sin(lo); Y0 = v[:, 0] * math.sin(lo) + v[:, 1] * math.cos(lo)
    Z = Y0 * math.cos(la) - v[:, 2] * math.sin(la); Y = Y0 * math.sin(la) + v[:, 2] * math.cos(la)
    R = r * 1.035
    sx, sy = x + R * X, y - R * Y
    ok = (Z[e[:, 0]] > -.02) & (Z[e[:, 1]] > -.02) & (X[e[:, 0]] < -1.05 + 2.1 * grow_)
    z = (Z[e[:, 0]] + Z[e[:, 1]]) / 2
    for lv in range(3):
        b = skia.PathBuilder(); n = 0
        for i, j in e[ok & (z >= lv / 3) & (z < (lv + 1) / 3 + .01)]:
            b.moveTo(sx[i], sy[i]); b.lineTo(sx[j], sy[j]); n += 1
        if n:
            c.drawPath(b.detach(), paint(colour, a * (.25 + .22 * lv), stroke=1.6))
    vis = (Z > 0) & (X < -1.05 + 2.1 * grow_)
    c.drawPoints(skia.Canvas.kPoints_PointMode, [skia.Point(sx[i], sy[i]) for i in np.where(vis)[0]], skia.Paint(AntiAlias=True, Color=col('#d8e9ff', .85 * a), StrokeWidth=5, StrokeCap=skia.Paint.kRound_Cap))
    rng = np.random.default_rng(5); pick = np.where(ok)[0]
    ph = rng.random(len(e)); u = (t * .9 + ph) % 1
    on = [k for k in pick if ph[k] * 7 % 1 < .34]
    pts = [skia.Point(sx[e[k, 0]] + (sx[e[k, 1]] - sx[e[k, 0]]) * u[k], sy[e[k, 0]] + (sy[e[k, 1]] - sy[e[k, 0]]) * u[k]) for k in on]
    if pts and grow_ >= 1:
        c.drawPoints(skia.Canvas.kPoints_PointMode, pts, skia.Paint(AntiAlias=True, Color=col('y', .25 * a), StrokeWidth=15, StrokeCap=skia.Paint.kRound_Cap))
        c.drawPoints(skia.Canvas.kPoints_PointMode, pts, skia.Paint(AntiAlias=True, Color=col('#fff0c4', a), StrokeWidth=6, StrokeCap=skia.Paint.kRound_Cap))


# ---------------------------------------------------------------- Aurora's funnel
SIZES = (1, .5, .25, .25, .5, 1)


def funnel(c, x, y, s, t, a=1.0, shown=6.0, head=None, dx=250, full=520):
    """Upright panes from x rightwards, centred on y. head: lit pane (float)."""
    if a <= 0:
        return
    prev = None
    for i, z in enumerate(SIZES):
        k = e_out(clamp(shown - i))
        h = full * z * s * 1.0; w = h * .62
        cx = x + i * dx * s
        q = ((cx - w / 2, y - h / 2), (cx + w / 2, y - h / 2 + h * .17), (cx + w / 2, y + h / 2 - h * .03), (cx - w / 2, y + h / 2 + h * .10))
        if prev is not None and k > 0:
            for m in (1, 2):
                line(c, *prev[m], *[(q[0], q[3])[m - 1][n] for n in (0, 1)], AU, .35 * a * k, 2, dash=[4, 8])
        prev = q
    for i, z in enumerate(SIZES):
        k = e_out(clamp(shown - i))
        if k <= 0:
            continue
        h = full * z * s; w = h * .62
        cx = x + i * dx * s
        q = ((cx - w / 2, y - h / 2), (cx + w / 2, y - h / 2 + h * .17), (cx + w / 2, y + h / 2 - h * .03), (cx - w / 2, y + h / 2 + h * .10))
        hk = 0 if head is None else max(0, 1 - abs(head - i))
        im = flat_img(('aurora', 'z500', 'full') if i else ('aurora', 'z500', 'input'), 900)
        if z < 1:
            im = small_img(z)
        pane(c, im, q, a * k * (.55 + .45 * (hk if head is not None else 1)), mix('line', AU, .4 + .6 * hk), 2.5 + 2 * hk, glass=.6)


@functools.lru_cache(maxsize=8)
def small_img(z):
    """The map coarsened like the stage (blur only: what the numbers look like there is not shown in the paper)."""
    return flat_img(soft(F('aurora', 'z500', 'full'), 2.2 / z), 600)


def blocky(v, n):
    """Averages over n x n cells, kept on the same grid."""
    H, W_ = v.shape
    h, w = H // n * n, W_ // n * n
    b = v[:h, :w].reshape(h // n, n, w // n, n).mean((1, 3))
    o = np.repeat(np.repeat(b, n, 0), n, 1)
    return np.pad(o, ((0, H - h), (0, W_ - w)), mode='edge').astype(np.float32)


# ---------------------------------------------------------------- wind
@nb.njit(cache=True, fastmath=True)
def _advect(px, py, age, cs, th, speed, asp, steps, trail):
    n = len(px); out = np.empty((n, trail, 2))
    ct, st = np.cos(th), np.sin(th)
    for i in range(n):
        x, y = px[i] * asp, py[i]; dt = age[i] / steps
        for s in range(steps):
            if s >= steps - trail:
                out[i, s - steps + trail, 0] = x; out[i, s - steps + trail, 1] = y
            gx = gy = 0.0
            for k in range(cs.shape[0]):
                dx, dy = x - cs[k, 0] * asp, y - cs[k, 1]; r2 = cs[k, 3] ** 2
                e = cs[k, 2] * math.exp(-(dx * dx + dy * dy) / (2 * r2)) / r2
                gx -= dx * e; gy -= dy * e
            fx, fy = -gx, -gy                                  # down the pressure slope
            x += (fx * ct - fy * st) * dt * speed; y += (fx * st + fy * ct) * dt * speed
    return out


LOWHIGH = ((.36, .52, -1, .26), (.80, .42, .9, .24))


@functools.lru_cache(maxsize=12)
def _gale_bg(centres, w, h, gain):
    X, Y = np.meshgrid((np.arange(w // 4) + .5) / (w // 4), (np.arange(h // 4) + .5) / (h // 4))
    f = phi(centres, X, Y, w / h).astype(np.float32); z = np.zeros((4, 8), np.float32)
    return decokit._img(decokit._flat(f, z, z, h // 4, w // 4, 0., 1., 0., 1., 0., 1., 0., 1., *decokit._cols(), gain, 0., 0.))


def phi(centres, X, Y, asp):
    return sum(s * np.exp(-(((X - cx) * asp) ** 2 + (Y - cy) ** 2) / (2 * r * r)) for cx, cy, s, r in centres)


@functools.lru_cache(maxsize=12)
def _gale_iso(centres, asp, n):
    from matplotlib.figure import Figure
    gx, gy = np.linspace(0, 1, 240), np.linspace(0, 1, 160); X, Y = np.meshgrid(gx, gy)
    cs = Figure().add_subplot().contour(X, Y, phi(centres, X, Y, asp), levels=sorted(s * (k + .5) / n for s in (-1, 1) for k in range(n)))
    return [(lv, [simple(np.asarray(s)) for s in segs if len(s) > 3]) for lv, segs in zip(cs.levels, cs.allsegs)]


def simple(p):
    return p[::2] if len(p) > 60 else p


def gale(c, t, x, y, w, h, a=1.0, bend=1.0, centres=LOWHIGH, n=700, life=3.4, speed=.03, sw=3, iso=6, gain=.6, colour='#f4efe0', bg=1.0, seed=3):
    """bend: 0 = straight down the pressure slope, 1 = along the lines (90 degrees to the right of the push, northern hemisphere)."""
    if a <= 0:
        return
    asp = w / h
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h), True)
    draw_image(c, _gale_bg(centres, int(w), int(h), gain), x, y, w, h, a * bg)
    for lv, segs in _gale_iso(centres, round(asp, 3), iso):
        for s in segs:
            draw_poly(c, [(x + q[0] * w, y + q[1] * h) for q in s], '#9fd4f2' if lv < 0 else '#ffc9a0', .42 * a, 2)
    rng = np.random.default_rng(seed); p0, ph = rng.random((n, 2)), rng.random(n)
    age = (t / life + ph) % 1; born = np.floor(t / life + ph)
    px, py = (p0[:, 0] + .381966 * born) % 1, (p0[:, 1] + .618034 * born) % 1
    H_ = _advect(px, py, age * life, np.array(centres, float), bend * math.pi / 2, speed, asp, 60, 18)
    fade = np.sin(np.pi * age) ** .7
    for lv in range(4):
        b = skia.PathBuilder(); m = 0
        for i in np.where((fade > lv / 4) & (fade <= (lv + 1) / 4 + 1e-9))[0]:
            q = H_[i]
            b.moveTo(x + q[0, 0] * h, y + q[0, 1] * h); m += 1
            for k in range(3, 18, 3):
                b.lineTo(x + q[k, 0] * h, y + q[k, 1] * h)
            b.lineTo(x + q[17, 0] * h, y + q[17, 1] * h)
        if m:
            c.drawPath(b.detach(), paint(colour, a * (lv + 1) / 4 * .9, stroke=sw))
    c.restore()


# ---------------------------------------------------------------- patterns of a given size
_WN = np.geomspace(10, 380, 34)


@functools.lru_cache(maxsize=40)
def _patt(i, n=300, span=45.0):
    rng = np.random.default_rng(11); f = np.fft.rfft2(rng.standard_normal((n, n)))
    ky, kx = np.fft.fftfreq(n, 1 / n)[:, None], np.fft.rfftfreq(n, 1 / n)[None]
    k = np.hypot(ky, kx) * 360 / span; k0 = _WN[i]
    v = np.fft.irfft2(f * np.exp(-((np.log(k + 1e-6) - math.log(k0)) / .22) ** 2), s=(n, n))
    v = (v / np.abs(v).max() * 1.25).astype(np.float32); z = np.zeros((4, 8), np.float32)
    return decokit._img(decokit._flat(v, z, z, n, n, 0., 1., 0., 1., 0., 1., 0., 1., *decokit._cols(), 1.1, 1.6, 0.))


def porthole(c, x, y, r, number, t=0.0, a=1.0, colour='y'):
    if a <= 0:
        return
    f = float(np.interp(math.log(number), np.log(_WN), np.arange(len(_WN)))); i = min(len(_WN) - 2, int(f))
    c.save(); b = skia.PathBuilder(); b.addCircle(x, y, r); c.clipPath(b.detach(), True)
    draw_image(c, _patt(i), x - r, y - r, 2 * r, 2 * r, a); draw_image(c, _patt(i + 1), x - r, y - r, 2 * r, 2 * r, a * e_smooth(f - i))
    c.restore()
    circle(c, x, y, r, stroke=colour, sw=5, a=a); circle(c, x, y, r + 10, stroke=colour, sw=1.5, a=.4 * a)


def km(number):
    return 20000 / number


# ---------------------------------------------------------------- glasses
def tube(c, x, y, w, h, level, colour, t=0.0, a=1.0, top=1.12, phase=0.0):
    """Bottom-left at (x, y + h). level 1 reaches the line at h / top from the bottom."""
    if a <= 0:
        return
    r = w * .32
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    with layer(c, a):
        c.drawRRect(rr, paint('panel2', .55))
        c.save(); c.clipRRect(rr, True)
        ys = y + h - h / top * max(0, level)
        b = skia.PathBuilder(); b.moveTo(x, y + h)
        for k in range(13):
            u = k / 12
            b.lineTo(x + u * w, ys + 5 * math.sin(2.6 * t + 5 * u + phase) + 3 * math.sin(4.1 * t - 8 * u + phase))
        b.lineTo(x + w, y + h); b.close()
        sh = skia.GradientShader.MakeLinear([skia.Point(0, ys), skia.Point(0, y + h)], [col(colour, .95), col(mix(colour, 'ground', .45), .95)])
        c.drawPath(b.detach(), skia.Paint(AntiAlias=True, Shader=sh))
        for k in range(6):
            u = (t * (.16 + .03 * k) + k * .37 + phase) % 1
            yy = y + h - u * (y + h - ys)
            if yy > ys + 8:
                circle(c, x + w * (.2 + .6 * ((k * .618 + phase) % 1)), yy, 3 + k % 3, fill='#ffffff', a=.28)
        c.restore()
        c.drawRRect(rr, paint(mix('line', 'ink', .35), 1, stroke=3))
        line(c, x + w * .16, y + h * .12, x + w * .16, y + h * .86, '#ffffff', .22, 5)
