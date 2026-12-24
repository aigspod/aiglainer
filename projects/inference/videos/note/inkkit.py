"""Ink doodles on paper for `note`: wobbly lines that redraw themselves a few times a second, a clerk at a desk, notes on a wall. Illustration,
except the bars drawn by `inkbar`, whose numbers the scenes take from the cited tables."""
import functools, math
import numpy as np
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.notes import swash
from aiglainer.timeline import Scene

INK = 'ink'
ILLUS = 'illustration'
PAPER, PAPER2, RUST, BLUE, GREEN = '#fdf8ec', '#ecdfc4', '#c4622d', '#2f6690', '#3c7a4c'
BOIL = 5                                    # redraws a second


def tag(c, s, x=MX, y=1005, a=1.0, align='left', size=23):
    text(c, s, x, y, size, 400, 'muted', a, align, kind='mono', tracking=.03)


def big(c, s, x, y, size=52, colour='ink', a=1.0, align='left'):
    text(c, s, x, y, size, 400, colour, a, align, kind='italic')


def scrawl(c, s, x, y, size=44, colour='ink', a=1.0, align='left', w=600):
    text(c, s, x, y, size, w, colour, a, align, kind='hand')


@functools.lru_cache(maxsize=4096)
def _jit(seed, n):
    r = np.random.default_rng(seed)
    e = r.normal(0, 1, (n, 2))
    return (e + np.roll(e, 1, 0) + np.roll(e, -1, 0)) / 1.75


def wob(pts, seed=0, t=0.0, amp=1.5, step=26, closed=False):
    """pts resampled about every `step` px and nudged; the nudge changes BOIL times a second."""
    p = np.asarray(pts, float)
    if closed:
        p = np.vstack([p, p[:1]])
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    n = max(2, int(d[-1] / step) + 1)
    s = np.unique(np.concatenate([np.linspace(0, d[-1], n), d]))
    q = np.stack([np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])], 1)
    q = q + _jit(seed * 7 + int(t * BOIL) % 3, len(q)) * amp
    if closed:
        q[-1] = q[0]
    return q


def smooth(pts, closed=True, per=7):
    """A round curve through the points (Catmull-Rom), for shapes that shouldn't have corners."""
    p = np.asarray(pts, float); n = len(p); u = np.linspace(0, 1, per, endpoint=False)[:, None]
    g = (lambda i: p[i % n]) if closed else (lambda i: p[min(max(i, 0), n - 1)])
    out = [.5 * (2 * g(i) + (g(i + 1) - g(i - 1)) * u + (2 * g(i - 1) - 5 * g(i) + 4 * g(i + 1) - g(i + 2)) * u ** 2 + (3 * g(i) - g(i - 1) - 3 * g(i + 1) + g(i + 2)) * u ** 3)
           for i in range(n if closed else n - 1)]
    return np.vstack(out if closed else out + [p[-1:]])


def path(q, close=False):
    p = skia.Path(); p.moveTo(*q[0])
    for i in range(1, len(q) - 1):
        p.quadTo(*q[i], *((q[i] + q[i + 1]) / 2))
    p.lineTo(*q[-1])
    if close:
        p.close()
    return p


def ink(c, pts, t=0, w=5, colour=INK, a=1.0, seed=0, amp=1.5, closed=False, prog=1.0, fill=None, step=26):
    if a <= .003:
        return
    q = wob(pts, seed, t, amp, step, closed)
    if fill:
        c.drawPath(path(q, True), paint(fill, a))
    if w <= 0:
        return
    if prog < 1:
        if prog > .01:
            draw_poly(c, q, colour, a, w, prog=prog)
        return
    c.drawPath(path(q, closed), paint(colour, a, stroke=w))


def box(c, x, y, wide, high, t=0, r=0, **k):
    if r:
        th = np.linspace(0, math.pi / 2, 5)
        pts = []
        for (cx, cy, o) in ((x + wide - r, y + r, -math.pi / 2), (x + wide - r, y + high - r, 0), (x + r, y + high - r, math.pi / 2), (x + r, y + r, math.pi)):
            pts += [(cx + r * math.cos(o + q), cy + r * math.sin(o + q)) for q in th]
    else:
        pts = [(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)]
    ink(c, pts, t, closed=True, **k)


def ring(c, x, y, r, t=0, ry=None, **k):
    th = np.linspace(0, 2 * math.pi, max(10, int(r / 3) + 8), endpoint=False)
    ink(c, np.stack([x + r * np.cos(th), y + (ry or r) * np.sin(th)], 1), t, closed=True, **k)


def hatch(c, x, y, w, h, colour=INK, a=.35, gap=15, sw=2.2, seed=0):
    if a <= .003 or w <= 0:
        return
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h), True)
    r = np.random.default_rng(seed)
    for k in np.arange(-h, w + h, gap):
        j = r.normal(0, 1.6, 2)
        line(c, x + k + j[0], y + h, x + k + h * .8 + j[1], y, colour, a, sw)
    c.restore()


def arrowink(c, x0, y0, x1, y1, t=0, colour=INK, a=1.0, w=5, prog=1.0, bend=0.0, seed=1, head=22):
    u = np.linspace(0, 1, 18)
    nx, ny = -(y1 - y0), x1 - x0
    pts = np.stack([x0 + (x1 - x0) * u + nx * bend * np.sin(np.pi * u), y0 + (y1 - y0) * u + ny * bend * np.sin(np.pi * u)], 1)
    ink(c, pts, t, w, colour, a, seed, 1.0, prog=prog)
    if prog > .95:
        d = pts[-1] - pts[-3]; an = math.atan2(d[1], d[0])
        for s in (-1, 1):
            line(c, x1, y1, x1 - head * math.cos(an + .5 * s), y1 - head * math.sin(an + .5 * s), colour, a, w)


# ---------------------------------------------------------------- the clerk
def clerk(c, x, y, s=1.0, t=0.0, look=(0.0, 0.0), a=1.0, mood=0.0, write=1.0, desk=True, back=False):
    """A box-headed clerk behind a desk; (x, y) is the middle of the desk's front edge. look: where the pupils point, -1..1. mood: -1 worried, 1 glad."""
    if a <= .003:
        return
    with layer(c, a), xform(c, x, y, s):
        b = 3 * math.sin(1.7 * t)
        ink(c, [(-92, 0), (-104, -120), (-70, -172), (70, -172), (104, -120), (92, 0)], t, 6, fill='#7fa3b8', seed=11, closed=True)      # jacket
        ink(c, [(-26, -172), (0, -120), (26, -172)], t, 5, fill=PAPER, seed=12, closed=True)
        ink(c, [(0, -150), (-11, -90), (0, -72), (11, -90)], t, 4, fill=RUST, seed=13, closed=True)
        c.save(); c.translate(0, b); c.rotate(2.2 * look[0], 0, -180)
        line(c, 0, -352, 0, -392, INK, 1, 6); circle(c, 0, -402, 12, fill=RUST, stroke=INK, sw=4)
        box(c, -112, -352, 224, 172, t, r=34, w=7, fill='#f3dfae', seed=14)
        ink(c, [(-112, -282), (-134, -282), (-134, -244), (-112, -244)], t, 5, fill='#d9b978', seed=15); ink(c, [(112, -282), (134, -282), (134, -244), (112, -244)], t, 5, fill='#d9b978', seed=16)
        if not back:
            blink = 1 if (t * .29) % 1 > .035 else .12
            for d in (-1, 1):
                ring(c, 48 * d, -276, 30, t, ry=30 * blink, w=5, fill='#ffffff', seed=17 + d)
                if blink == 1:
                    circle(c, 48 * d + 13 * look[0], -276 + 13 * look[1], 12, fill=INK); circle(c, 48 * d + 13 * look[0] + 4, -280 + 13 * look[1], 3.5, fill='#ffffff')
            u = np.linspace(-1, 1, 9)
            ink(c, np.stack([30 * u, -216 + 12 * mood * (1 - u ** 2) - 4 * mood], 1), t, 5, seed=20, amp=.8)
            for d in (-1, 1):
                circle(c, 86 * d, -232, 11, fill='#e59a72', a=.55)
        c.restore()
        if desk:
            box(c, -330, -4, 660, 34, t, w=6, fill='#b98a5a', seed=21); box(c, -300, 30, 600, 150, t, w=6, fill='#a3764a', seed=22)
            hatch(c, -300, 30, 600, 150, INK, .13, 26, 2.5, 4)
            box(c, -150, -20, 170, 20, t, w=4, fill=PAPER, seed=23)
            wx = 14 * math.sin(7 * t) * write
            arm = [(90, -128), (122, -62), (34 + wx, -28)]
            ink(c, arm, t, 38, INK, seed=24, amp=.6); ink(c, arm, t, 27, '#7fa3b8', seed=24, amp=.6); circle(c, 26 + wx, -26, 15, fill='#f3dfae', stroke=INK, sw=4)
            line(c, 20 + wx, -22, 46 + wx, -78, RUST, 1, 8)
            ink(c, [(190, -4), (190, -52), (236, -52), (236, -4)], t, 5, fill=PAPER, seed=25); ink(c, [(236, -44), (256, -40), (256, -18), (236, -14)], t, 5, seed=26)


def note(c, x, y, title, body, t=0, s=1.0, rot=-2.0, a=1.0, erased=0.0, colour='sticky', seed=3, w=420, h=230, pin=True, dust=0.0, head_size=27):
    """A pinned note, top-left at (x, y). erased 0..1 rubs the writing out from left to right."""
    if a <= .003:
        return
    with layer(c, a), xform(c, x, y, s):
        c.save(); c.rotate(rot, w / 2, 0)
        rrect(c, 8, 12, w, h, 4, fill='#6b5a3a', fa=.22)
        box(c, 0, 0, w, h, t, w=5, fill=colour, seed=seed)
        text(c, title, 26, 62 + .3 * (head_size - 27), head_size, 600, 'muted' if head_size < 34 else 'ink', 1, kind='mono')          # the heading stays, so a blank note still says which one it is
        c.save()
        if erased > 0:
            c.clipRect(skia.Rect.MakeLTRB(w * erased, -20, w + 60, h + 20))
        scrawl(c, body, 26, 158, 84, 'sticky_ink', 1, w=700)
        c.restore()
        if erased > 0:                                              # what the rubber leaves behind
            r = np.random.default_rng(seed + 40)
            c.save(); c.clipRect(skia.Rect.MakeLTRB(4, 4, min(w - 4, w * erased), h - 4))
            for k in range(34):
                xx, yy = r.uniform(0, w), r.uniform(98, h - 24)
                line(c, xx - 60, yy, xx + 60, yy - 14, '#8a7a4a', .13, 13)
            c.restore()
        if dust > 0:
            r = np.random.default_rng(5)
            for k in range(26):
                circle(c, r.uniform(0, w), r.uniform(0, h) ** 1.0, r.uniform(2, 5), fill='#8a7f6a', a=.5 * dust)
            for k in range(5):
                an = .18 + .3 * k
                line(c, w, 0, w - 120 * math.cos(an), 120 * math.sin(an), '#8a7f6a', .8 * dust, 2)
            for q in (45, 80, 112):
                draw_poly(c, np.array([[w - q * math.cos(an), q * math.sin(an)] for an in np.linspace(.18, 1.38, 9)]), '#8a7f6a', .8 * dust, 2)
        if pin:
            circle(c, w / 2, 14, 13, fill=RUST, stroke=INK, sw=4)
        c.restore()


def rubber(c, x, y, t=0, a=1.0, s=1.0):
    with layer(c, a), xform(c, x, y, s):
        c.save(); c.rotate(-24)
        box(c, -58, -34, 70, 68, t, r=12, w=5, fill='#e8a3a0', seed=31); box(c, 12, -34, 62, 68, t, r=6, w=5, fill='#5f88a8', seed=32)
        c.restore()


def erasing(c, x, y, s, t, u, a=1.0, w=420, h=230):
    """The rubber, sweeping across a note at (x, y) while it is u rubbed out."""
    if 0 < u < 1:
        rubber(c, x + s * w * u, y + s * (h * .5 + 72 * math.sin(26 * u + 1)), t, a, 1.15 * s)


def reader(c, x, y, s=1.0, t=0.0, a=1.0, glad=1.0):
    """The small program that reads the numbers: a tin with one big lens."""
    if a <= .003:
        return
    with layer(c, a), xform(c, x, y + 4 * math.sin(2.3 * t), s):
        for d in (-30, 30):
            line(c, d, 62, d, 96, INK, 1, 6); line(c, d - 6, 97, d + 16, 97, INK, 1, 7)
        box(c, -66, -60, 132, 124, t, r=22, w=6, fill='#a9c7b0', seed=41)
        ring(c, -8, -8, 42, t, w=6, fill='#ffffff', seed=42)
        circle(c, -14 + 4 * math.sin(1.9 * t), -8, 17, fill=INK); circle(c, -8 + 4 * math.sin(1.9 * t), -15, 5, fill='#ffffff')
        line(c, 66, -20, 104, -44 + 8 * math.sin(3 * t), INK, 1, 6)
        line(c, -20, -60, -30, -92, INK, 1, 5); circle(c, -30, -98, 8, fill=RUST, stroke=INK, sw=3)


def numbers(c, x, y, w, h, t, a=1.0, seed=0, size=27, cols=4, roll=True):
    """A sheet of numbers, slowly rolling: what a note looks like from inside (made-up digits)."""
    if a <= .003:
        return
    with layer(c, a):
        rrect(c, x + 8, y + 12, w, h, 4, fill='#6b5a3a', fa=.2); box(c, x, y, w, h, t, w=5, fill=PAPER, seed=51 + seed)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x + 8, y + 8, w - 16, h - 16))
        lh = size * 1.5; off = (t * 14) % lh if roll else 0; base = int(t * 14 // lh) if roll else 0
        for i in range(int(h / lh) + 2):
            r = np.random.default_rng(seed * 991 + base + i)
            yy = y + 34 + i * lh - off
            for k in range(cols):
                v = r.normal(0, 1)
                text(c, f'{v:+.2f}', x + 24 + k * (w - 34) / cols, yy, size, 400, 'ink', .8 if abs(v) > .8 else .45, kind='mono')
        c.restore()


def inkbar(c, x, y, w, h, v, colour, a=1.0, t=0, label=None, num=None, luck=None, lucklab=None, seed=60, size=34):
    """A level out of 100, drawn as hatched ink. v in 0..1 is a measured number; luck marks what guessing gets."""
    if a <= .003:
        return
    box(c, x, y, w, h, t, w=3.5, fill='#fffaf0', a=a, seed=seed, amp=1)
    if v > .005:
        rrect(c, x + 3, y + 3, (w - 6) * v, h - 6, 3, fill=colour, fa=.32 * a, a=a); hatch(c, x + 3, y + 3, (w - 6) * v, h - 6, colour, .9 * a, 13, 4, seed)
        ink(c, [(x + w * v, y + 1), (x + w * v, y + h - 1)], t, 5, colour, a, seed + 1, .8)
    if luck is not None:
        line(c, x + w * luck, y - 10, x + w * luck, y + h + 10, INK, .85 * a, 3.5, dash=[7, 7])
        if lucklab:
            text(c, lucklab, x + w * luck, y + h + 38, 24, 500, 'muted', a, 'center')
    if label:
        text(c, label, x, y - 16, size * .88, 500, 'ink', a)
    if num:
        text(c, num, x + w + 22, y + h / 2 + size * .42, size * 1.25, 700, colour, a)


def dog(c, x, y, s, t, run=0.0, a=1.0):
    """A small ink dog facing right, feet on y."""
    with layer(c, a), xform(c, x, y - abs(math.sin(9 * t)) * 12 * run, s):
        for k, lx in enumerate((-62, -40, 44, 64)):
            sw = 30 * run * math.sin(9 * t + (0, 2.4, 3.4, .9)[k])
            ink(c, [(lx, -58), (lx + sw * .5, -28), (lx + sw, 0)], t, 11, seed=71 + k, amp=.8)
        ink(c, [(-92, -78), (-128, -112 + 14 * math.sin(11 * t)), (-140, -138 + 16 * math.sin(11 * t))], t, 11, seed=75)
        ink(c, [(-94, -98), (-60, -116), (40, -114), (78, -100), (74, -58), (30, -46), (-60, -46), (-96, -62)], t, 6, fill='#d79a5c', seed=76, closed=True)
        ink(c, [(58, -106), (72, -168), (120, -176), (134, -148), (164, -138), (160, -116), (112, -104), (84, -84)], t, 6, fill='#d79a5c', seed=77, closed=True)
        ink(c, [(76, -166), (58, -146), (62, -112), (84, -128)], t, 5, fill='#8a5a34', seed=78, closed=True)
        circle(c, 112, -148, 6, fill=INK); circle(c, 162, -133, 8, fill=INK)


def brain(c, x, y, s, t, a=1.0):
    with layer(c, a), xform(c, x, y, s):
        ink(c, smooth([(-210, 40), (-236, -50), (-190, -150), (-80, -206), (60, -204), (176, -146), (226, -40), (196, 50), (110, 84), (0, 78), (-110, 90)]), t, 7, fill='#efc7b3', seed=81, closed=True)
        ink(c, smooth([(96, 84), (150, 78), (196, 96), (170, 136), (110, 140), (76, 116)]), t, 6, fill='#e2ac94', seed=82, closed=True)
        ink(c, [(40, 80), (64, 130), (72, 190), (30, 190), (10, 84)], t, 6, fill='#efc7b3', seed=83)
        for k, p in enumerate(([(-150, -120), (-100, -90), (-120, -40), (-60, -20)], [(-40, -190), (-20, -130), (-70, -100), (-30, -60)], [(60, -196), (40, -140), (100, -110), (70, -60), (120, -30)],
                               [(170, -130), (140, -80), (190, -40)], [(-200, 0), (-140, 10), (-100, 50)], [(-30, 60), (10, 10), (80, 20), (150, 10)])):
            ink(c, smooth(p, False), t, 4.5, INK, .55, 84 + k, 2)


def head(c, t, num, kick, title):
    header(c, t, num, kick, title)
