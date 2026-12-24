"""A choir in the dark for `choir`: robed singers who light up as they sing, notes that drift, churches with trees, monkeys, cards.
Illustration throughout; nothing here is data."""
import functools, math
import numpy as np
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.notes import swash
from aiglainer.timeline import Scene

ILLUS = 'illustration'
_rrect = rrect
NIGHT, DARK, CREAM = '#0e1428', '#1b2547', '#f7ecd6'
ROBES = ('#b5574a', '#4c7fa8', '#d59a45', '#6d9a72', '#8d6aa6', '#c97f5a', '#527a8f')
SKINS = ('#f0cfa8', '#d9a87c', '#a9744f', '#7d5238', '#f4d9bd')
HAIRS = ('#2b2233', '#5b3a29', '#a85f32', '#d8b06a', '#8a8fa3')


def rrect(c, x, y, w, h, r, a=1.0, fa=None, **k):
    """The engine's, with fa (the fill's own strength) fading along with a."""
    _rrect(c, x, y, w, h, r, a=a, fa=None if fa is None else fa * a, **k)


def tag(c, s, x=MX, y=1005, a=1.0, align='left', size=23):
    text(c, s, x, y, size, 400, 'muted', a, align, kind='mono', tracking=.03)


def big(c, s, x, y, size=52, colour='ink', a=1.0, align='left'):
    text(c, s, x, y, size, 400, colour, a, align, kind='italic')


def poly(c, pts, fill, a=1.0, stroke=None, sw=3):
    if a <= .003:
        return
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    if fill:
        c.drawPath(p, paint(fill, a))
    if stroke:
        c.drawPath(p, paint(stroke, a, stroke=sw))


def bez(c, start, segs, fill=None, a=1.0, stroke=None, sw=3):
    p = skia.Path(); p.moveTo(*start)
    for s in segs:
        p.lineTo(*s) if len(s) == 2 else p.quadTo(*s) if len(s) == 4 else p.cubicTo(*s)
    if fill:
        c.drawPath(p, paint(fill, a))
    if stroke:
        c.drawPath(p, paint(stroke, a, stroke=sw))


@functools.lru_cache(maxsize=64)
def _soft(colour):
    r, g, b = hexrgb(colour); n = 128
    yy, xx = np.mgrid[0:n, 0:n]; d = np.hypot(xx - 63.5, yy - 63.5) / 64
    k = np.clip(1 - d, 0, 1) ** 2.2
    im = np.zeros((n, n, 4), np.uint8); s = 255 if max(r, g, b) <= 1 else 1
    for i, v in enumerate((r, g, b)):
        im[..., i] = v * s * k
    im[..., 3] = 255 * k
    return skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType)


def halo(c, x, y, r, colour='#f4bd62', a=1.0):
    colour = PAL.get(colour, colour)
    if a > .004:
        c.drawImageRect(_soft(colour), skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=min(1, a)))


def look_of(seed):
    r = np.random.default_rng(900 + seed)
    return dict(robe=ROBES[seed % len(ROBES)], skin=SKINS[r.integers(5)], hair=HAIRS[r.integers(5)], cut=int(r.integers(4)), tall=r.uniform(-.06, .08), ph=r.uniform(0, 6))


def singer(c, x, y, s=1.0, t=0.0, lit=1.0, sing=0.0, seed=0, a=1.0, robe=None, asleep=0.0, sheet=True, badge=None):
    """Feet at (x, y), about 250 px tall at s=1. lit 0 is a shape in the dark; sing 0..1 opens the mouth."""
    if a <= .003:
        return
    L = look_of(seed); D = lambda h: mix(DARK, h, clamp(lit))
    sway = 2.4 * math.sin(1.3 * t + L['ph']) * (.4 + .6 * sing)
    if lit > .02:
        halo(c, x, y - 150 * s, 210 * s, '#f4bd62', .34 * lit * (.6 + .4 * sing) * a)
    with layer(c, a) if a < 1 else _null(), xform(c, x, y, s):
        c.save(); c.rotate(sway); c.scale(1, 1 + L['tall'])
        rb = D(robe or L['robe']); edge = mix('#2b3763', '#2a1c2c', clamp(lit))
        bez(c, (-34, -152), [(-62, -90, -70, 0), (70, 0), (62, -90, 34, -152), (0, -170, -34, -152)], rb, 1, edge, 4)
        for k in (-26, 0, 26):
            line(c, k * .5, -120, k * 1.35, -6, edge, .45, 3)
        poly(c, [(-34, -152), (0, -112), (34, -152), (0, -164)], D(CREAM), 1, edge, 3)
        c.save(); c.translate(0, -3 * sing * abs(math.sin(5 * t + L['ph']))); c.rotate(9 * asleep, 0, -160)
        sk = D(L['skin']); hr = D(L['hair'])
        if L['cut'] == 0:                                            # long hair
            bez(c, (-44, -196), [(-52, -130, -34, -134), (34, -134), (52, -130, 44, -196)], hr)
        circle(c, 0, -192, 41, fill=sk, stroke=edge, sw=4)
        if L['cut'] == 1:
            for k in range(7):
                circle(c, 40 * math.cos(math.pi * (1 + k / 6)), -200 + 34 * math.sin(math.pi * (1 + k / 6)), 15, fill=hr)
        elif L['cut'] == 2:
            circle(c, 0, -244, 16, fill=hr); bez(c, (-41, -196), [(-40, -238, 0, -236), (40, -238, 41, -196), (20, -222, 0, -220), (-20, -222, -41, -196)], hr)
        else:
            bez(c, (-42, -192), [(-44, -240, 4, -237), (44, -236, 42, -192), (30, -216, 6, -214), (-24, -210, -42, -192)], hr)
        fa = clamp(.25 + lit)
        eye = mix('#46548a', '#2a1c2c', clamp(lit))
        for d in (-1, 1):
            if sing > .35 or asleep > .5 or (t * .27 + L['ph']) % 1 < .035:
                bez(c, (15 * d - 8, -196), [(15 * d, -203 + 14 * asleep, 15 * d + 8, -196)], None, fa, eye, 4)
            else:
                circle(c, 15 * d, -197, 4.6, fill=eye, a=fa)
            circle(c, 25 * d, -180, 7, fill='#e5735f', a=.4 * lit)
        m = sing * (.65 + .35 * math.sin(9 * t + L['ph']))
        if m > .08:
            c.drawOval(skia.Rect.MakeLTRB(-6 - 4 * m, -180 - 2 * m, 6 + 4 * m, -176 + 17 * m), paint('#5a1f28', 1))
        else:
            bez(c, (-9, -174), [(0, -168 - 3 * asleep, 9, -174)], None, fa, eye, 3.5)
        c.restore()
        if sheet:
            poly(c, [(-34, -104), (0, -96), (34, -104), (34, -62), (0, -54), (-34, -62)], D('#fbf3df'), 1, edge, 3); line(c, 0, -96, 0, -54, edge, 1, 2.5)
            circle(c, -36, -80, 9, fill=sk, stroke=edge, sw=3); circle(c, 36, -80, 9, fill=sk, stroke=edge, sw=3)
        if badge:
            badge(c)
        c.restore()
    if asleep > .3:
        for k in range(3):
            u = (t * .35 + k / 3) % 1
            text(c, 'z', x + (46 + 40 * u) * s, y - (236 + 80 * u) * s, 40 * s * (.6 + .5 * u), 600, 'g', a * asleep * (1 - u))


class _null:
    def __enter__(self): return self
    def __exit__(self, *k): return False


def quaver(c, x, y, s=1.0, colour='y', a=1.0, rot=0):
    if a <= .004:
        return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.save(); c.rotate(-20); c.drawOval(skia.Rect.MakeLTRB(-13, -9, 13, 9), paint(colour, a)); c.restore()
    line(c, 11, -4, 11, -54, colour, a, 4.5); bez(c, (11, -54), [(16, -36, 32, -34, 28, -14), (26, -30, 14, -32, 11, -38)], colour, a)
    c.restore()


def song(c, x, y, t, amp=1.0, s=1.0, colour='y', seed=0, n=3, rise=230, drift=60):
    """Notes rising from a mouth at (x, y)."""
    if amp <= .01:
        return
    for k in range(n):
        u = (t * .3 + k / n + seed * .137) % 1
        quaver(c, x + s * (30 + drift * u + 14 * math.sin(5 * u + seed)), y - s * rise * u, s * (.7 + .3 * u), colour, amp * math.sin(math.pi * u) ** .7, 12 * math.sin(4 * u + seed))


def places(rows, n, x0, x1, y0, dy, s0, ds):
    """Singers' feet, back row first: (x, y, scale, index)."""
    out = []; i = 0
    for r in range(rows):
        s = s0 + ds * r; m = n - (rows - 1 - r) % 2
        w = (x1 - x0) / (n - 1)
        for k in range(m):
            out.append((x0 + w * (k + .5 * (n - m)), y0 + dy * r, s, i)); i += 1
    return out


def choir(c, P, t, lit, sing, a=1.0, gone=(), show=1.0):
    """lit, sing: functions of the index. gone: {index: how far gone 0..1}."""
    g = dict(gone)
    for x, y, s, i in P:
        k = g.get(i, 0)
        if k < 1:
            singer(c, x + 260 * k, y, s, t, lit(i), sing(i), i, a * (1 - k) * clamp(show * 1.6 - .6 * i / len(P)))


def mic(c, x, y, s=1.0, a=1.0):
    with layer(c, a), xform(c, x, y, s):
        line(c, 0, 0, 170, 120, '#8b93b5', 1, 13); circle(c, 0, 0, 27, fill='#c7cde0', stroke='#5a648c', sw=4)
        for k in (-12, 0, 12):
            line(c, k, -22, k, 22, '#5a648c', .7, 2.5); line(c, -22, k, 22, k, '#5a648c', .7, 2.5)


def plane(c, x, y, s=1.0, a=1.0, colour='#dfe7f5'):
    with layer(c, a), xform(c, x, y, s):
        poly(c, [(-20, -6), (-58, -78), (-34, -78), (34, -6)], '#8fb7e8', 1, '#2a3560', 4)
        bez(c, (-110, -4), [(-100, -26, -60, -24), (70, -24), (112, -20, 116, 2), (100, 20, 60, 20), (-70, 20), (-104, 18, -110, -4)], colour, 1, '#2a3560', 4)
        poly(c, [(-108, -8), (-132, -56), (-104, -56), (-74, -20)], '#f08a66', 1, '#2a3560', 4)
        poly(c, [(-16, 6), (-66, 72), (-38, 72), (44, 6)], '#8fb7e8', 1, '#2a3560', 4)
        for k in range(5):
            circle(c, -44 + 24 * k, -6, 5.5, fill='#2a3560')


def cat(c, x, y, s=1.0, a=1.0):
    with layer(c, a), xform(c, x, y, s):
        poly(c, [(-56, -34), (-50, -86), (-16, -56)], '#d9924f', 1, '#2a1c2c', 4); poly(c, [(56, -34), (50, -86), (16, -56)], '#d9924f', 1, '#2a1c2c', 4)
        c.drawOval(skia.Rect.MakeLTRB(-66, -62, 66, 52), paint('#e5a662', 1)); c.drawOval(skia.Rect.MakeLTRB(-66, -62, 66, 52), paint('#2a1c2c', 1, stroke=4))
        for d in (-1, 1):
            circle(c, 25 * d, -10, 8, fill='#2a1c2c')
            for k in (-1, 1): line(c, 26 * d, 16 + 5 * k, 72 * d, 14 + 12 * k, '#2a1c2c', .8, 3)
        poly(c, [(-8, 8), (8, 8), (0, 17)], '#b5574a'); bez(c, (-14, 26), [(-6, 32, 0, 18), (6, 32, 14, 26)], None, 1, '#2a1c2c', 3.5)


def flower(c, x, y, s=1.0, a=1.0):
    with layer(c, a), xform(c, x, y, s):
        line(c, 0, 0, 0, 84, '#6d9a72', 1, 8)
        for k in range(6):
            circle(c, 34 * math.cos(k * math.pi / 3), -14 + 34 * math.sin(k * math.pi / 3), 22, fill='#c7a6dc', stroke='#3a2a4a', sw=3.5)
        circle(c, 0, -14, 19, fill='#f4bd62', stroke='#3a2a4a', sw=3.5)


def picture(c, k, x, y, t, a=1.0, w=300, h=250):
    """A framed picture: 0 aeroplane, 1 cat, 2 flower."""
    if a <= .003:
        return
    with layer(c, a):
        rrect(c, x - 10, y - 10, w + 20, h + 20, 8, fill='#8a6238', stroke='#4a3320', sw=4); rrect(c, x, y, w, h, 3, fill=('#33508a', '#3c5a58', '#4a4270')[k])
        (plane if k == 0 else cat if k == 1 else flower)(c, x + w / 2, y + h / 2 + (0, 8, -12)[k], w / 330)


def monkey(c, x, y, s=1.0, t=0.0, a=1.0, look=0.0):
    with layer(c, a), xform(c, x, y, s):
        o = '#2a1c2c'; f = '#8f5f3f'; m = '#e9c49a'
        bez(c, (70, -40), [(170, -30, 176, -130, 122, -140), (106, -142, 104, -120, 120, -118)], None, 1, f, 16)
        bez(c, (-74, 0), [(-86, -120, 0, -130), (86, -120, 74, 0)], f, 1, o, 4); c.drawOval(skia.Rect.MakeLTRB(-40, -96, 40, -4), paint(m, 1))
        for d in (-1, 1):
            circle(c, 74 * d, -196, 25, fill=f, stroke=o, sw=4); circle(c, 74 * d, -196, 13, fill=m)
        circle(c, 0, -190, 68, fill=f, stroke=o, sw=4)
        circle(c, -23, -205, 30, fill=m); circle(c, 23, -205, 30, fill=m); c.drawOval(skia.Rect.MakeLTRB(-44, -200, 44, -134), paint(m, 1))
        blink = (t * .31) % 1 < .04
        for d in (-1, 1):
            if blink: line(c, 23 * d - 8, -203, 23 * d + 8, -203, o, 1, 4)
            else: circle(c, 23 * d + 6 * look, -204, 9, fill=o); circle(c, 23 * d + 3 + 6 * look, -207, 3, fill='#ffffff')
        circle(c, -6, -178, 3, fill=o); circle(c, 6, -178, 3, fill=o); bez(c, (-20, -160), [(0, -146, 20, -160)], None, 1, o, 4)


def tree(c, x, y, s=1.0, a=1.0, t=0.0, seed=0):
    if a <= .003:
        return
    with layer(c, a), xform(c, x, y, s):
        c.save(); c.rotate(1.2 * math.sin(1.1 * t + seed))
        poly(c, [(-13, 0), (-9, -110), (9, -110), (13, 0)], '#6b4630', 1, '#22301f', 3)
        for dx, dy, r, cc in ((-46, -130, 50, '#4f7d55'), (46, -134, 52, '#5a8a5e'), (0, -190, 62, '#6d9a72'), (0, -128, 46, '#5a8a5e')):
            circle(c, dx, dy, r, fill=cc)
        for k in range(8):
            r = np.random.default_rng(seed * 9 + k); circle(c, r.uniform(-60, 60), r.uniform(-210, -110), 6, fill='#8fbf8c', a=.6)
        c.restore()


def church(c, x, y, s=1.0, a=1.0, bricks=1.0, wall=1.0):
    """bricks 0..1: how many bricks are drawn on the lower wall; wall 0..1: how much of that wall is there at all (before that, blank)."""
    with layer(c, a), xform(c, x, y, s):
        o = '#2a1c2c'; w = '#e6d3ae'
        poly(c, [(-60, 0), (-60, -330), (60, -330), (60, 0)], w, 1, o, 5); poly(c, [(-74, -326), (0, -500), (74, -326)], '#7a4a58', 1, o, 5)
        line(c, 0, -500, 0, -552, o, 1, 7); line(c, -18, -534, 18, -534, o, 1, 7)
        poly(c, [(60, 0), (60, -200), (380, -200), (380, 0)], '#c9d3d6', 1)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(56, -210, 56 + 332 * wall, 8)); poly(c, [(60, 0), (60, -200), (380, -200), (380, 0)], w, 1, o, 5); c.restore(); poly(c, [(52, -196), (92, -300), (350, -300), (392, -196)], '#7a4a58', 1, o, 5)
        circle(c, 0, -262, 27, fill='#f4bd62', stroke=o, sw=5)
        for k in range(8): line(c, 0, -262, 27 * math.cos(k * math.pi / 4), -262 + 27 * math.sin(k * math.pi / 4), o, 1, 2.5)
        bez(c, (-28, 0), [(-28, -86), (-28, -122, 0, -124), (28, -122, 28, -86), (28, 0)], '#6b4630', 1, o, 5)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(56, -210, 56 + 332 * wall, 8))
        for k in range(3):
            q = 120 + 95 * k
            bez(c, (q - 20, -60), [(q - 20, -124), (q - 20, -154, q, -156), (q + 20, -154, q + 20, -124), (q + 20, -60), (q - 20, -60)], '#f4bd62', 1, o, 5); line(c, q, -156, q, -60, o, 1, 3)
        if bricks > 0:
            r = np.random.default_rng(3)
            for k in range(34):
                bx, by = r.uniform(66, 350), -r.uniform(4, 190)
                kk = clamp(bricks * 1.8 - .8 * k / 34)
                if not any(abs(bx + 14 - (120 + 95 * j)) < 42 and by < -50 for j in range(3)):
                    rrect(c, bx, by - 10, 26, 11, 2, stroke='#a98d62', sw=2.5, a=kk)
        c.restore()


def card(c, x, y, wide, high, a=1.0, fill='#fbf3df', r=10, stroke='#2a1c2c', sw=4):
    if a > .003:
        rrect(c, x + 7, y + 10, wide, high, r, fill='#000000', fa=.35, a=a); rrect(c, x, y, wide, high, r, fill=fill, stroke=stroke, sw=sw, a=a, fa=1)


def beam(c, x, y, r, a=1.0, top=-40):
    """A spotlight from above onto (x, y)."""
    if a <= .003:
        return
    poly(c, [(x - 24, top), (x + 24, top), (x + r, y), (x - r, y)], '#f4bd62', .10 * a)
    c.drawOval(skia.Rect.MakeLTRB(x - r, y - r * .16, x + r, y + r * .16), paint('#f4bd62', .22 * a))


def floor(c, y, a=1.0):
    c.drawRect(skia.Rect.MakeLTRB(0, y, W, H), paint('#090e1f', .55 * a))


def stars(c, t, a=1.0, n=46, ymax=420):
    r = np.random.default_rng(12)
    for k in range(n):
        x, y, q = r.uniform(0, W), r.uniform(0, ymax), r.uniform(1, 2.6)
        circle(c, x, y, q, fill=CREAM, a=a * (.25 + .25 * math.sin(1.7 * t + 9 * q + k)))


def head(c, t, num, kick, title):
    header(c, t, num, kick, title)
