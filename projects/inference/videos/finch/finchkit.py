"""Drawings for `finch`: a zebra finch, a ribbon of its song, a network of parts, a switch. All of it is illustration, not data."""
import functools, math
import numpy as np
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.notes import swash
from aiglainer.timeline import Scene

ILLUS = 'illustration'
SONG, HOT = 'g', 'c'


def tag(c, s, x=MX, y=1005, a=1.0, align='left', size=23):
    text(c, s, x, y, size, 400, 'muted', a, align, kind='mono', tracking=.04)


def big(c, s, x, y, size=52, colour='ink', a=1.0, align='left'):
    text(c, s, x, y, size, 400, colour, a, align, kind='italic')


def glow(c, x, y, r, colour='y', a=1.0):
    if a <= .003 or r <= 0:
        return
    sh = skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col('#ffffff', .9 * a), col(colour, .55 * a), col(colour, 0)], [0, .24, 1])
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=sh))


def blob(c, pts, colour, a=1.0, stroke=None):
    """A closed smooth shape through pts."""
    n = len(pts)
    p = skia.Path()
    mid = lambda i: ((pts[i % n][0] + pts[(i + 1) % n][0]) / 2, (pts[i % n][1] + pts[(i + 1) % n][1]) / 2)
    p.moveTo(*mid(-1))
    for i in range(n):
        p.quadTo(*pts[i], *mid(i))
    p.close()
    c.drawPath(p, paint(colour, a, stroke=stroke))
    return p


def poly(c, pts, colour, a=1.0):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close(); c.drawPath(p, paint(colour, a))


# ---------------------------------------------------------------- the song
# Six notes, repeated. (length, harmonics, contour of the lowest line, spacing between lines); 'n' is a rasp.
NOTES6 = [(.20, 5, lambda u: .10 + 0 * u, .15), (.34, 4, lambda u: .42 - .34 * u, .19), (.30, 4, lambda u: .08 + .30 * np.sin(np.pi * u), .18),
          (.16, 0, None, 0), (.26, 3, lambda u: .06 + .44 * u ** 1.6, .21), (.46, 6, lambda u: .09 + .025 * np.sin(9 * u), .14)]
STEP = [.30, .44, .40, .26, .36, .64]
MOTIF = sum(STEP)


def note_at(te):
    """(index since the start, note, seconds into it) for emission time te."""
    m = math.floor(te / MOTIF); r = te - m * MOTIF
    for i, s in enumerate(STEP):
        if r < s:
            return m * 6 + i, i, r
        r -= s
    return m * 6 + 5, 5, STEP[5]


def loud(t, order=lambda te: 1.0):
    n, i, r = note_at(t)
    k = clamp(1 - abs(r / NOTES6[i][0] - .5) * 2) ** .5 if r < NOTES6[i][0] else 0
    return k * (.45 + .55 * order(t))


def ribbon(c, x0, x1, y, h, t, order=lambda te: 1.0, a=1.0, speed=250, start=-1e9, colour=SONG):
    """The song leaving the beak at x0 and drifting right. order(te) in 0..1: 1 is the learned song, 0 is a mess. y is the bottom."""
    if a <= .003:
        return
    te = max(t - (x1 - x0) / speed, start)
    n, i, r = note_at(te); te -= r
    while te < t:
        n, i, _ = note_at(te + 1e-4)
        L, H, f, sp = NOTES6[i]
        o = clamp(order(te + L / 2)); d = 1 - o
        rng = np.random.default_rng(n + 977)
        L = L * (1 - d * rng.uniform(0, .6))
        off, lift, skip = d * rng.normal(0, .16), d * rng.normal(0, .5), rng.random() < .22 * d
        if te >= start and not skip:
            us = np.linspace(0, 1, 14)
            tt = te + us * L
            keep = tt <= t
            xs = x0 + (t - tt) * speed
            edge = np.clip((x1 - xs) / 220, 0, 1).min() * a
            cc = mix(HOT, colour, o)
            if H:
                jig = np.cumsum(rng.normal(0, .055, 14)) * d
                for k in range(H + (1 if d > .5 else 0)):
                    v = f(us) + k * sp * (1 + lift * .3) + off + jig * (1 + .4 * k) + d * rng.normal(0, .05)
                    pts = np.stack([xs, y - np.clip(v, 0, 1.05) * h], 1)[keep]
                    if len(pts) > 1:
                        aa = edge * (1 - .13 * k)
                        draw_poly(c, pts, cc, .20 * aa, 17)
                        draw_poly(c, pts, cc, aa, 6.5)
            else:
                for q in range(16):
                    u, v = rng.random(), rng.random()
                    if te + u * L <= t:
                        xx = x0 + (t - te - u * L) * speed; yy = y - (.08 + .8 * v) * h
                        line(c, xx, yy, xx, yy - .07 * h, cc, edge * (.4 + .5 * rng.random()), 5)
        te += STEP[i]


# ---------------------------------------------------------------- the bird
GREY, DARK, CREAM, RUST, BEAK = '#8f9aa0', '#1a2327', '#f3e9d6', '#c9672f', '#ff6a3d'
SPOT1, SPOT2 = (38, -372), (78, -352)       # in the bird's own coordinates


def bird(c, x, y, s=1.0, t=0.0, sing=0.0, a=1.0):
    """A male zebra finch facing right, feet at (x, y), about 420 tall at s=1. sing in 0..1 opens the beak."""
    if a <= .003:
        return
    bob = 3 * math.sin(2.1 * t) + 5 * sing
    with layer(c, a), xform(c, x, y, s):
        for lx in (-14, 26):                                                   # legs
            line(c, lx, -62, lx + 6, 0, '#e08a4e', 1, 7); line(c, lx - 12, 2, lx + 28, 2, '#e08a4e', 1, 7)
        c.save(); c.translate(0, -bob)
        c.save(); c.rotate(3 * math.sin(1.3 * t), -90, -130)                   # tail
        poly(c, [(-92, -150), (-250, -38), (-226, -12), (-62, -100)], DARK)
        for k in range(4):
            u = .28 + .19 * k
            line(c, -92 - 158 * u, -150 + 112 * u + 6, -62 - 164 * u, -100 + 88 * u - 4, CREAM, .92, 8)
        c.restore()
        body = blob(c, [(-118, -150), (-96, -232), (-30, -300), (64, -316), (122, -250), (122, -160), (70, -84), (-24, -66), (-92, -96)], CREAM)
        blob(c, [(-120, -148), (-104, -236), (-34, -316), (34, -330), (30, -240), (-10, -170), (-70, -118)], GREY)
        c.save()                                                               # barred breast
        p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(30, -318, 100, 96)); c.clipPath(p, True); c.clipPath(body, True)
        for k in range(8):
            line(c, 20, -312 + 13 * k, 140, -318 + 13 * k, DARK, .85, 5)
        c.restore()
        blob(c, [(-44, -190), (20, -196), (38, -150), (6, -104), (-50, -98), (-78, -130)], RUST)
        for (px, py) in ((-40, -160), (-14, -170), (12, -164), (-46, -130), (-18, -138), (10, -134), (-26, -112), (0, -112)):
            circle(c, px, py, 5.5, fill=CREAM)
        blob(c, [(-112, -164), (-88, -246), (-24, -272), (6, -226), (-34, -164), (-150, -96)], '#6f7b82')     # wing
        for k in range(3):
            line(c, -46 - 14 * k, -190 + 16 * k, -126 - 4 * k, -124 + 8 * k, DARK, .35, 3)
        c.save(); c.rotate(-9 * sing, 40, -340)
        blob(c, [(-26, -338), (-14, -408), (40, -436), (102, -418), (124, -366), (100, -306), (36, -290), (-14, -302)], GREY)
        blob(c, [(22, -356), (58, -372), (78, -340), (62, -300), (24, -300), (8, -328)], RUST)
        o = 15 * sing
        poly(c, [(112, -392), (178, -362 - .5 * o), (116, -356)], BEAK)
        c.save(); c.rotate(o * 1.3, 112, -356); poly(c, [(112, -360), (166, -354), (110, -334)], '#e2532a'); c.restore()
        line(c, 103, -392, 100, -330, CREAM, 1, 9); line(c, 92, -372, 88, -322, DARK, 1, 6)
        circle(c, 76, -388, 12, fill='#7a1f12'); circle(c, 76, -388, 8, fill='#0b0f11'); circle(c, 80, -392, 3, fill='#ffffff')
        c.restore(); c.restore()


def beak(x, y, s):
    return x + 182 * s, y - 366 * s


def branch(c, x0, x1, y, a=1.0):
    pts = np.stack([np.linspace(x0, x1, 30), y + 12 + 7 * np.sin(np.linspace(0, 5, 30))], 1)
    draw_poly(c, pts, '#5b4636', a, 22); draw_poly(c, pts - [0, 5], '#7d624b', a * .8, 6)
    for u, d in ((.18, -1), (.86, -1), (.62, 1)):
        p = pts[int(u * 29)]
        line(c, p[0], p[1], p[0] + 60, p[1] + d * 34, '#5b4636', a, 9)
        blob(c, [(p[0] + 58, p[1] + d * 34), (p[0] + 78, p[1] + d * 62), (p[0] + 118, p[1] + d * 58), (p[0] + 96, p[1] + d * 30)], '#5f8f6b', a * .9)


# ---------------------------------------------------------------- switches, parts, bars
def switch(c, x, y, on, a=1.0, s=1.0, label=True):
    """A toggle centred at (x, y); on in 0..1."""
    if a <= .003:
        return
    w, h = 124 * s, 62 * s
    k = mix(HOT, 'f', on)
    rrect(c, x - w / 2, y - h / 2, w, h, h / 2, fill='#0c1518', stroke=k, sw=3.5, a=a)
    rrect(c, x - w / 2, y - h / 2, w, h, h / 2, fill=k, fa=.28 * a, a=a)
    circle(c, x + (w / 2 - h / 2) * (2 * on - 1), y, h / 2 - 9 * s, fill=k, a=a)
    if label:
        text(c, 'on' if on > .5 else 'off', x, y + h / 2 + 34 * s, 26 * s, 600, k, a, 'center', kind='mono')


@functools.lru_cache(maxsize=8)
def net_layout(cols, rows, seed=3):
    r = np.random.default_rng(seed)
    return r.uniform(-.16, .16, (cols, rows, 2)), r.random((cols, rows)), r.random((cols, rows, rows))


def net_xy(i, j, x, y, w, h, cols, rows, seed=3):
    jit = net_layout(cols, rows, seed)[0][i, j]
    return x + w * (i + .5 + jit[0]) / cols, y + h * (j + .5 + jit[1]) / rows


def net(c, x, y, w, h, t, cols=6, rows=5, a=1.0, grown=1.0, off=None, dim=0.0, boost=0.0, r=17, edges=.34, seed=3):
    """Parts in columns, passing signals to the right. off: (col, row) of the part switched off by `dim`; boost: how hard later parts work."""
    if a <= .003:
        return
    _, ph, ew = net_layout(cols, rows, seed)
    P = lambda i, j: net_xy(i, j, x, y, w, h, cols, rows, seed)
    G = lambda i, j: ramp(grown * (cols * rows + 6), (i * rows + j) * .92, 6)
    for i in range(cols - 1):
        for j in range(rows):
            for k in range(rows):
                if ew[i, j, k] > .52:
                    continue
                g = min(G(i, j), G(i + 1, k)) * a * (1 - (.9 * dim if off == (i, j) else 0))
                if g <= .02:
                    continue
                (xa, ya), (xb, yb) = P(i, j), P(i + 1, k)
                line(c, xa, ya, xb, yb, 'g', edges * g, 1.6)
                if ew[i, j, k] < .2:
                    u = (t * .55 + ph[i, j] + ew[i, j, k] * 7) % 1
                    circle(c, lerp(xa, xb, u), lerp(ya, yb, u), 4.2, fill='#d8fbf6', a=g * math.sin(math.pi * u))
    for i in range(cols):
        for j in range(rows):
            g = G(i, j) * a
            if g <= .02:
                continue
            px, py = P(i, j)
            b = .5 + .28 * math.sin(2.2 * t + 7 * ph[i, j])
            later = off is not None and i > off[0] and ph[i, j] > .35
            bb = boost if later else 0
            if off == (i, j):
                circle(c, px, py, r, fill=mix(mix('g', '#d8fbf6', b), '#10191c', dim), a=g)
                circle(c, px, py, r + 3, stroke=mix('g', HOT, dim), sw=3.5, a=g)
                if dim > .3:
                    q = r * .5
                    line(c, px - q, py - q, px + q, py + q, HOT, g * dim, 4); line(c, px - q, py + q, px + q, py - q, HOT, g * dim, 4)
            else:
                if bb > 0:
                    glow(c, px, py, r * 3.2, 'y', .8 * bb * g)
                circle(c, px, py, r * (1 + .28 * bb), fill=mix(mix('#2b6f70', 'g', b), 'y', bb), a=g)


def bar(c, x, y, w, h, v, colour='g', a=1.0, ghost=None):
    """A horizontal level from 0 to 1; ghost marks where it started."""
    rrect(c, x, y, w, h, h / 2, fill='panel2', fa=a, a=a)
    if v > .01:
        rrect(c, x, y, max(h, w * v), h, h / 2, fill=colour, a=a)
    if ghost is not None:
        line(c, x + w * ghost, y - 9, x + w * ghost, y + h + 9, 'ink', a * .8, 3)


def chip(c, s, x, y, a=1.0, colour='ink', size=44, w=None, fill='panel2', sw=2.2, stroke='faint'):
    if a <= .003:
        return
    w = w or text_width(s, size, 500) + 44
    rrect(c, x - w / 2, y - size * .82, w, size * 1.62, 14, fill=fill, stroke=stroke, sw=sw, a=a)
    text(c, s, x, y + size * .34, size, 500, colour, a, 'center')


def tick(c, x, y, good=True, a=1.0, s=1.0):
    if good:
        draw_poly(c, np.array([[x - 15 * s, y], [x - 4 * s, y + 12 * s], [x + 18 * s, y - 15 * s]]), 'f', 1, 7 * s, prog=a)
    else:
        for d in (-1, 1):
            line(c, x - 14 * s, y - 14 * s * d, x + 14 * s, y + 14 * s * d, HOT, a, 7 * s)


def person(c, x, y, s=1.0, colour='g', a=1.0):
    circle(c, x, y - 58 * s, 30 * s, fill=colour, a=a)
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x - 70 * s, y - 24 * s, 140 * s, 62 * s))
    rrect(c, x - 54 * s, y - 20 * s, 108 * s, 130 * s, 50 * s, fill=colour, a=a); c.restore()
