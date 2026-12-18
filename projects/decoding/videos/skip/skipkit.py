"""skipkit: the cut-away glass machine, the web of points, the lone observer and the draining glasses, for `skip` and its shorts. Ours (label ILLUS).

iso(x, y, z, o)                 3D to canvas: x runs along the machine (right, up), y to the right and toward us, z up; o = (ox, oy, scale)
machine(c, t, o, a, out=0..16, pulse=None, inp=, res=, ghost=, gap=, glow=, inner=)
                                the reader, sixteen slabs, the drawer; out: slabs slid up and away (a float, or a list of 16)
web(c, t, x, y, r, lon, lat, a, talk)   points and links on a globe; talk 0..1: news moving along the links
observer(c, t, x, y, w, h, a, ...)      the night hill with one person;  photo(...) a print of the sky;  clock(...)
glass(c, x, y, w, h, level, colour, a, t)   a tumbler filled to `level`"""
import os, sys
from decokit import *
import look as _look_mod
look(**_look_mod.MAPS)

VX, VY = (.87, -.29), (.46, .30)                 # screen directions of x and y
GLASS, GLOW = '#e9cfe6', '#ffd9a0'
NS, STEP, SW, SH = 16, 47, 330, 330             # slabs, spacing, width (y), height (z)
IN_X, OUT_X = -330, NS * STEP + 250             # where the maps stand


def iso(x, y, z, o):
    ox, oy, s = o
    return ox + s * (x * VX[0] + y * VY[0]), oy + s * (x * VX[1] + y * VY[1] - z)


def _quad(x, w, h, z0, o, dx=0.0):
    """tl, tr, br, bl of an upright plate at x, centred on y = 0."""
    return [iso(x + dx, -w / 2, z0 + h, o), iso(x + dx, w / 2, z0 + h, o), iso(x + dx, w / 2, z0, o), iso(x + dx, -w / 2, z0, o)]


def poly(c, pts, fill=None, a=1.0, stroke=None, sw=2, sa=None):
    b = skia.PathBuilder(); b.moveTo(*pts[0])
    for p in pts[1:]:
        b.lineTo(*p)
    b.close(); p = b.detach()
    if fill:
        c.drawPath(p, paint(fill, a))
    if stroke:
        c.drawPath(p, paint(stroke, a if sa is None else sa, stroke=sw))


@functools.lru_cache(maxsize=1)
def ico(n=2):
    """Icosphere: (points N x 3, edges M x 2, longer edges of the coarser mesh)."""
    g = (1 + 5 ** .5) / 2
    V = [(-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1)]
    T = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6),
         (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    V = [np.array(v) / np.linalg.norm(v) for v in V]; coarse = set()
    for k in range(n):
        mid, T2 = {}, []
        def m(a, b):
            key = (min(a, b), max(a, b))
            if key not in mid:
                q = V[a] + V[b]; V.append(q / np.linalg.norm(q)); mid[key] = len(V) - 1
            return mid[key]
        if k == n - 1:
            coarse = {(min(a, b), max(a, b)) for t in T for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))}
        for a, b, d in T:
            x, y, z = m(a, b), m(b, d), m(d, a)
            T2 += [(a, x, z), (b, y, x), (d, z, y), (x, y, z)]
        T = T2
    E = {(min(a, b), max(a, b)) for t in T for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))}
    return np.array(V), np.array(sorted(E)), np.array(sorted(coarse))


def _rot(P, lon, lat):
    """Unit vectors -> view coordinates (x right, y up, z toward us)."""
    lo, la = math.radians(lon), math.radians(lat)
    x, y, z = P[:, 0], P[:, 1], P[:, 2]
    X = x * math.cos(lo) - z * math.sin(lo); Z = x * math.sin(lo) + z * math.cos(lo)
    return np.stack([X, y * math.cos(la) - Z * math.sin(la), y * math.sin(la) + Z * math.cos(la)], 1)


@functools.lru_cache(maxsize=2)
def _slab_img(lit):
    n = 420; s = skia.Surface(n, n); c = s.getCanvas(); c.clear(skia.Color(0, 0, 0, 0))
    g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(n, n)], [col(GLASS, .34 if not lit else .30), col(GLASS, .07), col('#b58ad0', .22)], [0, .5, 1])
    c.drawRect(skia.Rect.MakeWH(n, n), skia.Paint(Shader=g))
    hc = GLOW if lit else '#c99be0'
    g = skia.GradientShader.MakeRadial(skia.Point(n / 2, n / 2), n * .52, [col(hc, .75 if lit else .30), col(hc, .22 if lit else .08), col(hc, 0)], [0, .55, 1])
    c.drawRect(skia.Rect.MakeWH(n, n), skia.Paint(Shader=g))
    V, E, _ = ico()
    Q = _rot(V, 18, 24); r = n * .40
    for a, b in E:
        z = (Q[a, 2] + Q[b, 2]) / 2
        if z > -.15:
            line(c, n / 2 + r * Q[a, 0], n / 2 - r * Q[a, 1], n / 2 + r * Q[b, 0], n / 2 - r * Q[b, 1], '#fff2df' if lit else GLASS, clamp(.25 + .6 * z), 2.0)
    for q in Q:
        if q[2] > 0:
            circle(c, n / 2 + r * q[0], n / 2 - r * q[1], 4.0, fill='#fff7ea' if lit else GLASS, a=.4 + .6 * q[2])
    return s.makeImageSnapshot()


def plate(c, x, o, a=1.0, lit=0.0, dz=0.0, thick=16):
    """One slab: a thin glass box with the web etched in it."""
    if a <= .01:
        return
    w, h, z0 = SW, SH, -SH / 2 + dz
    q, b = _quad(x, w, h, z0, o), _quad(x, w, h, z0, o, thick)
    poly(c, [b[0], b[1], q[1], q[0]], mix(GLASS, GLOW, lit), .42 * a)                   # top
    poly(c, [q[1], b[1], b[2], q[2]], mix('#9a72b4', GLOW, lit * .7), .50 * a)          # right side
    poly(c, q, '#2b1636', .50 * a)
    pane(c, _slab_img(False), q, a * (1 - .6 * lit))
    if lit > .02:
        pane(c, _slab_img(True), q, a * lit)
    poly(c, q, None, a, mix(GLASS, GLOW, lit), 2 + lit, .85 * a)


def funnel(c, x0, w0, h0, x1, w1, h1, o, a, colour, inner=0.0):
    """A glass hopper between two upright rectangles: the reader or the drawer."""
    A, B = _quad(x0, w0, h0, -h0 / 2, o), _quad(x1, w1, h1, -h1 / 2, o)
    poly(c, [A[0], A[3], B[3], B[0]], colour, .10 * a)
    poly(c, [A[3], A[2], B[2], B[3]], colour, .16 * a)
    if inner > 0:
        m0, m1 = iso((x0 * .8 + x1 * .2), 0, 0, o), iso((x0 * .2 + x1 * .8), 0, 0, o)
        line(c, *m0, *m1, GLOW, inner * a * .5, 46 * o[2], glow=40)
    poly(c, [A[0], A[1], B[1], B[0]], mix(colour, '#ffffff', .25), .26 * a)
    poly(c, [A[1], A[2], B[2], B[1]], colour, .24 * a)
    for p, q in zip(A, B):
        line(c, *p, *q, mix(colour, '#ffffff', .4), .75 * a, 2.2)
    poly(c, A, None, a, mix(colour, '#ffffff', .4), 2.2, .75 * a); poly(c, B, None, a, mix(colour, '#ffffff', .4), 2.2, .75 * a)


READ, DRAW = '#e79a6b', '#d678a8'


def mapcard(c, im, x, o, a, w=460, glow=None):
    h = w * im.height() / im.width()
    q = _quad(x, w, h, -h / 2, o)
    if glow:
        poly(c, _quad(x, w + 60, h + 60, -h / 2 - 30, o), glow, .22 * a)
    pane(c, im, q, a, edge='ink', sw=2.5, glass=.35)
    return q


def machine(c, t, o, a=1.0, out=0.0, pulse=None, inp=None, res=None, inp_a=1.0, res_a=1.0, glow=0.0, gone=0.0, gapfill=None, ends=1.0):
    """out: how many slabs have slid up (float; from the near side) or a list of 16 fractions. pulse: position (x) of light on its way through, or None.
    inp, res: map images. gone: 0..1 fades slabs that are fully out. gapfill(c, o): drawn in the gap (between drawer and reader)."""
    if a <= 0:
        return
    k = out if isinstance(out, (list, tuple, np.ndarray)) else [clamp(out - i) for i in range(NS)]
    with layer(c, a):
        base = [iso(IN_X - 60, 190, -262, o), iso(OUT_X + 70, 190, -262, o), iso(OUT_X + 70, -190, -262, o), iso(IN_X - 60, -190, -262, o)]
        poly(c, base, '#0c0611', .55); poly(c, base, None, 1, GLASS, 1.6, .22)
        for y in (-110, 110):
            line(c, *iso(IN_X - 40, y, -262, o), *iso(OUT_X + 50, y, -262, o), GLASS, .18, 3)
        if res is not None and res_a > 0:
            mapcard(c, res, OUT_X, o, res_a, glow=GLOW)
        x1 = NS * STEP
        lum = lambda x, w=80: 0 if pulse is None else math.exp(-((pulse - x) / w) ** 2)
        funnel(c, x1 + 20, SW * .9, SH * .9, OUT_X - 30, 430, 230, o, ends, DRAW, max(glow, lum(x1 + 130, 130)))
        if pulse is not None and pulse > x1:
            p = iso(min(pulse, OUT_X), 0, 0, o); circle(c, *p, 16 * o[2], fill='#fff6e2', glow=50)
        if gapfill:
            gapfill(c, o)
        drew = pulse is None
        for i in reversed(range(NS)):
            x = i * STEP
            if not drew and pulse is not None and -20 <= pulse <= x1 and pulse >= x:
                p = iso(pulse, 0, 0, o); circle(c, *p, 26 * o[2], fill=GLOW, a=.5, glow=70); circle(c, *p, 13 * o[2], fill='#fffaf0', glow=30); drew = True
            e = e_io(k[i])
            plate(c, x, o, (1 - gone * e) * (1 - .25 * e), max(glow * .5, lum(x)) * (1 - e), dz=e * (322 + 22 * math.sin(t * .9 + i * .5)))
        if not drew and pulse is not None and 0 > pulse:
            p = iso(max(pulse, IN_X), 0, 0, o); circle(c, *p, 16 * o[2], fill='#fff6e2', glow=50)
        funnel(c, IN_X + 30, 430, 230, -26, SW * .9, SH * .9, o, ends, READ, max(glow, lum(-150, 130)))
        if inp is not None and inp_a > 0:
            mapcard(c, inp, IN_X, o, inp_a)


# ---------------------------------------------------------------- the web of points
def web(c, t, x, y, r, lon=0.0, lat=20.0, a=1.0, talk=1.0, dead=0.0, me=None):
    """Points and links on a globe. talk: news along the links; dead: links fade to dashes of nothing. me: index of one lit point. Returns me's (x, y)."""
    if a <= 0:
        return (x, y)
    V, E, C = ico()
    Q = _rot(V, lon, lat); R = r * 1.012
    P = np.stack([x + R * Q[:, 0], y - R * Q[:, 1]], 1)
    la = a * (1 - dead)
    for lv in range(3):
        b = skia.PathBuilder(); any_ = False
        for i, j in E:
            z = min(Q[i, 2], Q[j, 2])
            if z > 0 and int(min(2, z * 3)) == lv:
                b.moveTo(*P[i]); b.lineTo(*P[j]); any_ = True
        if any_:
            c.drawPath(b.detach(), paint(GLASS, la * (.22 + .2 * lv), stroke=1.8))
    if talk > 0 and la > 0:
        for n, (i, j) in enumerate(E):
            if min(Q[i, 2], Q[j, 2]) < .08:
                continue
            u = (t * .55 + n * .381966) % 1
            if n % 2:
                i, j = j, i
            p = P[i] + (P[j] - P[i]) * e_smooth(u)
            circle(c, p[0], p[1], 3.6, fill=GLOW, a=la * talk * math.sin(math.pi * u))
    for n, q in enumerate(Q):
        if q[2] > .03:
            circle(c, P[n, 0], P[n, 1], 4.2 + 1.6 * q[2], fill='#fff1dc', a=a * (.35 + .6 * q[2]) * (1 - .45 * dead))
    if me is not None:
        circle(c, *P[me], 11, fill='y', a=a, glow=40)
        return tuple(P[me])
    return (x, y)


# ---------------------------------------------------------------- the lone observer
def sky(c, x, y, w, h, t, a=1.0, hour=0.0, shift=0.0, stars=70, seed=2, glowx=.78):
    """A dusk-to-dawn sky; hour 0 (night) .. 1 (sunrise); shift moves its clouds."""
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h), True)
    top, mid, low = mix('#120a2a', '#3f4c96', hour), mix('#35215a', '#c77fa0', hour), mix('#7a3d62', '#ffc078', hour)
    g = skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x, y + h)], [col(top, a), col(mid, a), col(low, a)], [0, .62, 1])
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), skia.Paint(Shader=g))
    rng = np.random.default_rng(seed)
    for k in range(stars):
        u, v, s = rng.random(3)
        circle(c, x + u * w, y + v * h * .65, (.8 + 1.6 * s) * max(.5, w / 1400), fill='#fff6e6', a=a * (1 - hour) * (.45 + .45 * math.sin(t * (1 + s) + 9 * u)))
    if hour > .02:
        sx, sy = x + glowx * w, y + h * (1.04 - .16 * hour)
        g = skia.GradientShader.MakeRadial(skia.Point(sx, sy), w * .42, [col('#fff1c8', .95 * a * hour), col('#ffb45e', .4 * a * hour), col('#ffb45e', 0)], [0, .25, 1])
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), skia.Paint(Shader=g))
    for k in range(6):                              # long soft clouds in a tilted front
        u, v, s = rng.random(3)
        cx = x + ((u * 1.3 - .15 + shift) % 1.3 - .15) * w; cy = y + (.18 + .5 * v) * h
        for d in range(4):
            c.drawOval(skia.Rect.MakeXYWH(cx - w * (.13 - .02 * d) + d * w * .035, cy - h * .02 + d * h * .015, w * (.26 - .03 * d), h * .045),
                       paint(mix('#8a6a9e', '#ffe0c8', hour), a * .23, blur=max(1.5, w * .006)))
    c.restore()


def person(c, x, y, s=1.0, a=1.0, look_up=1.0):
    """A small figure seen from behind, with a lantern."""
    k = '#0d0612'
    circle(c, x + 52 * s, y - 34 * s, 46 * s, fill='#ffb75e', a=.22 * a, glow=60 * s)
    b = skia.PathBuilder(); b.moveTo(x - 26 * s, y); b.quadTo(x - 30 * s, y - 92 * s, x, y - 104 * s); b.quadTo(x + 30 * s, y - 92 * s, x + 26 * s, y); b.close()
    c.drawPath(b.detach(), paint(k, a))
    circle(c, x + 2 * s * look_up, y - 122 * s, 20 * s, fill=k, a=a)
    line(c, x + 18 * s, y - 80 * s, x + 50 * s, y - 56 * s, k, a, 10 * s)
    rrect(c, x + 42 * s, y - 54 * s, 19 * s, 28 * s, 5 * s, fill='#ffe2a6', a=a, fa=a, glow=24 * s)


def hill(c, x, y, w, h, a=1.0, top=.8):
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h), True)
    for d, (colr, off) in enumerate((('#2a1636', -.05), ('#0d0612', 0))):
        b = skia.PathBuilder(); b.moveTo(x, y + h); b.lineTo(x, y + h * (top + .10 + off))
        b.quadTo(x + w * (.42 if d else .7), y + h * (top - .10 + off), x + w, y + h * (top + .12 + off)); b.lineTo(x + w, y + h); b.close()
        c.drawPath(b.detach(), paint(colr, a))
    c.restore()


def photo(c, x, y, w, label, t, a=1.0, rot=0.0, shift=0.0, hour=0.0, size=30):
    """An instant-camera print, centre (x, y)."""
    if a <= 0:
        return
    h = w * .80
    with layer(c, a):
        with xform(c, x, y, 1, rot):
            rrect(c, -w / 2 - 16 + 8, -h / 2 - 16 + 12, w + 32, h + 84, 6, fill='#000000', fa=.35)
            rrect(c, -w / 2 - 16, -h / 2 - 16, w + 32, h + 84, 6, fill='#fbf2e4')
            sky(c, -w / 2, -h / 2, w, h, t, 1, hour, shift, stars=26, seed=2)
            b = skia.PathBuilder(); b.moveTo(-w / 2, h / 2); b.lineTo(-w / 2, h * .36); b.quadTo(0, h * .26, w / 2, h * .38); b.lineTo(w / 2, h / 2); b.close()
            c.drawPath(b.detach(), paint('#120a18', 1))
            text(c, label, 0, h / 2 + 46, size, 600, '#3a2440', 1, 'center', kind='hand')


def clock(c, x, y, r, hours, a=1.0):
    if a <= 0:
        return
    with layer(c, a):
        circle(c, x + 4, y + 8, r, fill='#000000', a=.35)
        circle(c, x, y, r, fill='#fbf2e4'); circle(c, x, y, r, stroke='y', sw=r * .07)
        for k in range(12):
            th = k * math.pi / 6
            line(c, x + r * .78 * math.sin(th), y - r * .78 * math.cos(th), x + r * .88 * math.sin(th), y - r * .88 * math.cos(th), '#3a2440', .8, r * (.05 if k % 3 == 0 else .025))
        for ang, ln, sw in ((hours / 12 * 2 * math.pi, .48, .075), ((hours % 1) * 2 * math.pi, .72, .045)):
            line(c, x, y, x + r * ln * math.sin(ang), y - r * ln * math.cos(ang), '#3a2440', 1, r * sw)
        circle(c, x, y, r * .06, fill='#3a2440')


def calendar(c, x, y, s, a=1.0, month='MAR', day='10'):
    if a <= 0:
        return
    with layer(c, a):
        rrect(c, x - s / 2 + 4, y - s / 2 + 8, s, s, 10, fill='#000000', fa=.35)
        rrect(c, x - s / 2, y - s / 2, s, s, 10, fill='#fbf2e4'); rrect(c, x - s / 2, y - s / 2, s, s * .3, 10, fill='#d9603f')
        text(c, month, x, y - s * .28, s * .2, 700, '#ffffff', 1, 'center'); text(c, day, x, y + s * .34, s * .5, 700, '#3a2440', 1, 'center')


def pin(c, x, y, s, a=1.0):
    if a <= 0:
        return
    b = skia.PathBuilder(); b.moveTo(x, y + s * .62); b.cubicTo(x - s * .18, y + s * .2, x - s * .46, y, x - s * .46, y - s * .18)
    b.cubicTo(x - s * .46, y - s * .78, x + s * .46, y - s * .78, x + s * .46, y - s * .18); b.cubicTo(x + s * .46, y, x + s * .18, y + s * .2, x, y + s * .62); b.close()
    c.drawPath(b.detach(), paint('c', a)); circle(c, x, y - s * .2, s * .17, fill='#fbf2e4', a=a)


# ---------------------------------------------------------------- glasses
def glass(c, x, y, w, h, level, colour, a=1.0, t=0.0, taper=.12):
    """A tumbler: (x, y) is the middle of its base; level 0..1 of its height h."""
    if a <= 0:
        return
    ry = w * .13; half = lambda v: w / 2 * (1 - taper * (1 - v))
    oval = lambda v, k=1.0: skia.Rect.MakeXYWH(x - half(v) * k, y - h * v - ry * k * half(v) / (w / 2), 2 * half(v) * k, 2 * ry * k * half(v) / (w / 2))
    with layer(c, a):
        c.drawOval(skia.Rect.MakeXYWH(x - w * .6, y - ry * .2, w * 1.2, ry * 2.2), paint('#000000', .4, blur=18))
        c.drawOval(oval(0), paint(colour, .55)); c.drawOval(oval(0), paint(GLASS, .6, stroke=2.5))
        if level > .002:
            lv = level + .004 * math.sin(2.3 * t) * (level > .03)
            b = skia.PathBuilder(); b.moveTo(x - half(0), y); b.lineTo(x - half(lv), y - h * lv); b.lineTo(x + half(lv), y - h * lv); b.lineTo(x + half(0), y)
            b.arcTo(oval(0), 0, 180, False); b.close()
            g = skia.GradientShader.MakeLinear([skia.Point(x - w / 2, 0), skia.Point(x + w / 2, 0)], [col(mix(colour, '#000000', .35), .92), col(colour, .95), col(mix(colour, '#ffffff', .35), .95), col(mix(colour, '#000000', .25), .92)], [0, .35, .6, 1])
            c.drawPath(b.detach(), skia.Paint(AntiAlias=True, Shader=g))
            c.drawOval(oval(lv), paint(mix(colour, '#ffffff', .42), 1)); c.drawOval(oval(lv), paint(mix(colour, '#ffffff', .7), .8, stroke=2))
        for sgn in (-1, 1):
            line(c, x + sgn * half(0), y, x + sgn * half(1), y - h, GLASS, .7, 3)
        line(c, x - half(.5) * .72, y - h * .12, x - half(1) * .74, y - h * .92, '#ffffff', .16, w * .06)
        c.drawOval(oval(1), paint(GLASS, .85, stroke=3.5))
