"""Doodles for the owl set, on top of inkkit (inference/videos/note): owls and other animal heads, pages of numbers, a machine made of dials, stamps, and
ink charts. Drawings are illustration; `column` and `hundred` draw numbers that the scenes take from data.py."""
from inkkit import *

NIGHT = '#1d2b49'
OWLC, OWLB = '#c98b4b', '#f0d9ac'


def nums(seed, n=6):
    """A made-up list of whole numbers below 1000, like the ones an AI was asked to continue."""
    r = np.random.default_rng(1000 + seed)
    return [int(v) + (1 if v in (666, 911) else 0) for v in r.integers(100, 999, n)]


def owl(c, x, y, s=1.0, t=0.0, a=1.0, look=(0.0, 0.0), blink=True, fill=OWLC, seed=300, wing=0.0):
    """A round owl, feet at (x, y)."""
    if a <= .003 or s <= .01:
        return
    with layer(c, a), xform(c, x, y, s):
        b = 2.5 * math.sin(1.6 * t + seed)
        for d in (-1, 1):
            for k in (-12, 0, 12):
                line(c, 34 * d, -10, 34 * d + k, 6, RUST, 1, 6)
        ink(c, smooth([(-96, -90), (-78, -196), (0, -232 + b), (78, -196), (96, -90), (56, -12), (0, 0), (-56, -12)]), t, 6, fill=fill, seed=seed, closed=True)
        ink(c, smooth([(-56, -80), (-34, -130), (34, -130), (56, -80), (36, -22), (0, -12), (-36, -22)]), t, 0, fill=OWLB, seed=seed + 1)
        for r in range(3):
            for k in range(-2 + r % 2, 3):
                xx = 22 * k - (11 if r % 2 else 0)
                if abs(xx) < 44 - 6 * r:
                    ink(c, [(xx - 8, -96 + 24 * r), (xx, -86 + 24 * r), (xx + 8, -96 + 24 * r)], t, 3.5, INK, .55, seed + 5 + k + 4 * r, .6)
        for d in (-1, 1):
            ink(c, smooth([(88 * d, -150), ((118 + 34 * wing) * d, -94 - 70 * wing), ((92 + 40 * wing) * d, -36 - 60 * wing), (70 * d, -60)]), t, 5.5, fill=mix(fill, NIGHT, .18), seed=seed + 20 + d, closed=True)
            ink(c, [(40 * d, -214 + b), (76 * d, -254 + b), (80 * d, -196 + b)], t, 5.5, fill=fill, seed=seed + 23 + d)
        op = 1 if (not blink or (t * .23 + seed * .37) % 1 > .03) else .12
        for d in (-1, 1):
            ring(c, 38 * d, -166 + b, 38, t, ry=38, w=5, fill='#fff8e6', seed=seed + 30 + d)
            ring(c, 38 * d, -166 + b, 25, t, ry=25 * op, w=4, fill='#f2b93b', seed=seed + 33 + d)
            if op == 1:
                circle(c, 38 * d + 9 * look[0], -166 + b + 9 * look[1], 13, fill=INK); circle(c, 38 * d + 9 * look[0] + 5, -171 + b + 9 * look[1], 4, fill='#ffffff')
        ink(c, [(-11, -146 + b), (11, -146 + b), (0, -118 + b)], t, 4.5, fill=RUST, seed=seed + 40, closed=True)


HEADS = {'cat': '#e6a15a', 'wolf': '#9aa4ad', 'tiger': '#eba04a', 'panda': '#fbf6ea', 'elephant': '#a9b3bd', 'dolphin': '#7fa9c4', 'eagle': '#8a5a3c', 'penguin': '#33435f',
         'phoenix': '#e0663c', 'dog': '#c9955c', 'bear': '#fbf8ef'}


def beast(c, kind, x, y, s=1.0, t=0.0, a=1.0, mood=0.0, look=(0.0, 0.0), seed=400):
    """An animal's head, centred at (x, y), about 200 wide. mood -1 cross, 1 glad."""
    if kind == 'owl':
        return owl(c, x, y + 118 * s, s, t, a, look)
    if a <= .003 or s <= .01:
        return
    f = HEADS[kind]; seed += 7 * list(HEADS).index(kind)
    with layer(c, a), xform(c, x, y + 2.5 * math.sin(1.7 * t + seed), s):
        eye = [(-34, -14), (34, -14)]; nose = (0, 22)
        if kind in ('cat', 'wolf', 'tiger', 'dog'):
            for d in (-1, 1):
                if kind == 'dog':
                    ink(c, smooth([(62 * d, -72), (112 * d, -60), (116 * d, 26), (84 * d, 20)]), t, 6, fill=mix(f, NIGHT, .35), seed=seed + d, closed=True)
                elif kind == 'tiger':
                    ring(c, 66 * d, -72, 28, t, w=6, fill=f, seed=seed + d)
                else:
                    h = 142 if kind == 'wolf' else 126
                    ink(c, [(28 * d, -74), (76 * d, -h), (92 * d, -36)], t, 6, fill=f, seed=seed + d); ink(c, [(48 * d, -80), (72 * d, -h + 26), (80 * d, -58)], t, 0, fill='#e9b7a6', seed=seed + 3 + d)
            if kind == 'wolf':
                ink(c, smooth([(-98, -30), (-60, -84), (0, -92), (60, -84), (98, -30), (74, 34), (28, 76), (0, 88), (-28, 76), (-74, 34)]), t, 6.5, fill=f, seed=seed + 5, closed=True)
                ink(c, smooth([(-56, 26), (0, 4), (56, 26), (26, 72), (0, 84), (-26, 72)]), t, 0, fill='#eef0ee', seed=seed + 6); nose = (0, 40)
            else:
                ink(c, smooth([(-100, -8), (-72, -72), (0, -90), (72, -72), (100, -8), (72, 58), (0, 80), (-72, 58)]), t, 6.5, fill=f, seed=seed + 5, closed=True)
                if kind == 'tiger':
                    ring(c, 0, 36, 40, t, ry=30, w=0, fill='#fbf2de', seed=seed + 7)
                for k in ((-1, 0, 1) if kind in ('cat', 'tiger') else ()):
                    ink(c, [(20 * k, -86 + 3 * abs(k)), (16 * k, -56)], t, 6, INK if kind == 'tiger' else mix(f, NIGHT, .5), 1, seed + 8 + k)
                if kind == 'tiger':
                    for d in (-1, 1):
                        for q in (-8, 18):
                            ink(c, [(97 * d, q), (66 * d, q + 6)], t, 6, seed=seed + 12 + d + q)
            if kind in ('cat', 'tiger'):
                for d in (-1, 1):
                    for q in (-6, 8):
                        ink(c, [(44 * d, 28 + q * .5), (118 * d, 20 + q * 2)], t, 3, INK, .7, seed + 20 + d + q, .8)
        elif kind in ('panda', 'bear'):
            for d in (-1, 1):
                ring(c, 70 * d, -70, 30, t, w=6, fill=INK if kind == 'panda' else f, seed=seed + d)
            ring(c, 0, 0, 98, t, ry=86, w=6.5, fill=f, seed=seed + 5)
            if kind == 'panda':
                for d in (-1, 1):
                    ink(c, smooth([(18 * d, -30), (50 * d, -34), (58 * d, 4), (28 * d, 10)]), t, 0, fill=INK, seed=seed + 7 + d)
            else:
                ring(c, 0, 34, 36, t, ry=27, w=4, fill='#efe6d2', seed=seed + 8)
        elif kind == 'elephant':
            for d in (-1, 1):
                ink(c, smooth([(62 * d, -66), (140 * d, -84), (156 * d, 6), (100 * d, 52), (66 * d, 24)]), t, 6, fill=mix(f, '#e9b7a6', .25), seed=seed + d, closed=True)
            ring(c, 0, -10, 78, t, ry=76, w=6.5, fill=f, seed=seed + 5)
            ink(c, smooth([(-24, 20), (24, 20), (22, 84), (40, 116), (14, 124), (-12, 100)]), t, 6, fill=f, seed=seed + 6, closed=True); nose = None
        elif kind == 'dolphin':
            ink(c, smooth([(-120, 34), (-70, -44), (10, -70), (74, -40), (92, 0), (138, 14), (92, 30), (30, 50), (-60, 44)]), t, 6.5, fill=f, seed=seed, closed=True)
            ink(c, [(-20, -64), (-44, -112), (14, -70)], t, 6, fill=f, seed=seed + 1); ink(c, [(-108, 20), (-152, -8), (-140, 36), (-160, 70), (-104, 44)], t, 6, fill=f, seed=seed + 2)
            ink(c, smooth([(-50, 40), (30, 30), (92, 20), (30, 48)]), t, 0, fill='#f3f0e4', seed=seed + 3); eye = [(58, -8)]; nose = None
        elif kind in ('eagle', 'phoenix'):
            if kind == 'phoenix':
                for k, (dx, dy) in enumerate(((-46, -140), (-8, -164), (34, -146))):
                    ink(c, smooth([(dx * .4 - 12, -70), (dx, dy), (dx * .4 + 14, -70)]), t, 5, fill='#f2b93b', seed=seed + k, closed=True)
            ink(c, smooth([(-88, 70), (-92, -20), (-54, -82), (10, -88), (62, -50), (70, 0), (46, 40), (52, 76)]), t, 6.5, fill='#f6efde' if kind == 'eagle' else f, seed=seed + 5, closed=True)
            if kind == 'eagle':
                ink(c, [(-88, 70), (-60, 44), (-34, 68), (-6, 44), (22, 70), (52, 50), (52, 84), (-88, 84)], t, 6, fill=f, seed=seed + 6, closed=True)
            ink(c, smooth([(56, -30), (108, -14), (118, 26), (96, 14), (58, 14)]), t, 5.5, fill='#f2b93b', seed=seed + 7, closed=True)
            line(c, 6, -40, 46, -28, INK, 1, 6); eye = [(28, -16)]; nose = None
        elif kind == 'penguin':
            ink(c, smooth([(-92, 80), (-90, -20), (-50, -84), (0, -94), (50, -84), (90, -20), (92, 80)]), t, 6.5, fill=f, seed=seed + 5, closed=True)
            ink(c, smooth([(-62, 74), (-62, -10), (-34, -44), (0, -18), (34, -44), (62, -10), (62, 74)]), t, 0, fill='#fbf6ea', seed=seed + 6)
            ink(c, [(-20, 10), (20, 10), (0, 36)], t, 5, fill='#f2a93b', seed=seed + 7, closed=True); nose = None
        w = '#ffffff' if kind == 'panda' else INK
        for k, (ex, ey) in enumerate(eye):
            op = 1 if (t * .21 + seed * .3) % 1 > .03 else .15
            c.save(); c.translate(ex + 5 * look[0], ey + 5 * look[1]); c.scale(1, op); circle(c, 0, 0, 10, fill=w); c.restore()
            if mood < -.1 and len(eye) == 2:
                d = -1 if ex < 0 else 1; line(c, ex - 18 * d, ey - 14, ex + 18 * d, ey - 28, INK, -mood, 6)
        if nose:
            ink(c, [(nose[0] - 11, nose[1] - 6), (nose[0] + 11, nose[1] - 6), (nose[0], nose[1] + 7)], t, 4, fill='#c96a5a' if kind == 'cat' else INK, seed=seed + 40, closed=True)
            for d in (-1, 1):
                m = mood if abs(mood) > .1 else .4
                ink(c, smooth([(nose[0], nose[1] + 10), (nose[0] + 13 * d, nose[1] + 14 + 10 * m), (nose[0] + 28 * d, nose[1] + 14)], False), t, 4.5, seed=seed + 42 + d, amp=.6)


def heart(c, x, y, s=1.0, t=0.0, a=1.0, fill='#d4553f', broken=0.0, seed=500):
    if a <= .003 or s <= .01:
        return
    with layer(c, a), xform(c, x, y, s):
        ink(c, smooth([(0, -22), (24, -46), (52, -28), (44, 6), (0, 46), (-44, 6), (-52, -28), (-24, -46)]), t, 5, fill=fill, seed=seed, closed=True)
        if broken > .02:
            ink(c, [(4, -32), (-10, -10), (10, 6), (-6, 24), (2, 44)], t, 6, INK, 1, seed + 1, prog=broken)


def page(c, x, y, w=420, rows=7, t=0, a=1.0, rot=0.0, seed=0, size=38, perm=None, hot=None, lines=None, n=4, head=None, fill=PAPER, strike=(), sp=1.0):
    """A ledger page of numbers. lines: lists of numbers (default made up). perm: 0..1 slides each number to a shuffled place in its own row.
    hot(i, j) -> colour or None. strike: values crossed out in red, up to sp."""
    if a <= .003:
        return 0
    lh = size * 1.52; h = rows * lh + 56 + (46 if head else 0)
    with layer(c, a):
        c.save(); c.rotate(rot, x + w / 2, y + h / 2)
        rrect(c, x + 8, y + 12, w, h, 4, fill='#6b5a3a', fa=.2); box(c, x, y, w, h, t, w=5, fill=fill, seed=520 + seed)
        line(c, x + 34, y + 6, x + 34, y + h - 6, '#c0392b', .35, 2.5)
        y0 = y + 20
        if head:
            text(c, head, x + 50, y + 46, size * .7, 500, 'muted', 1, kind='mono'); y0 += 46
        cw = (w - 56) / n
        for i in range(rows):
            by = y0 + (i + .82) * lh; line(c, x + 14, by + 12, x + w - 14, by + 12, '#7fa3b8', .45, 2)
            v = (lines[i % len(lines)] if lines else nums(seed * 97 + i, n))[:n]
            order = np.random.default_rng(seed * 31 + i + 7).permutation(n) if perm is not None else range(n)
            if perm is not None and list(order) == list(range(n)):
                order = np.roll(np.arange(n), 1)
            for j, q in enumerate(v):
                xx = j if perm is None else lerp(j, int(order[j]), e_io(clamp(perm)))
                dy = 0 if perm is None else -math.sin(math.pi * clamp(perm)) * 16 * (1 if j % 2 else -1)
                cc = (hot(i, j) if hot else None) or 'ink'
                tx = x + 50 + xx * cw
                text(c, str(q), tx, by + dy, size, 600 if cc != 'ink' else 400, cc, 1, kind='mono')
                if q in strike and sp > 0:
                    ww = text_width(str(q), size, 400, 'mono')
                    ink(c, [(tx - 6, by - size * .22), (tx + ww + 6, by - size * .5)], t, 7, 'c', 1, 560 + i, prog=sp)
        c.restore()
    return h


def dial(c, x, y, r, ang, t=0, a=1.0, seed=0, fill='#fff8e6', hand=RUST):
    ring(c, x, y, r, t, w=max(2.5, r * .13), fill=fill, a=a, seed=seed, amp=.8)
    line(c, x, y, x + .74 * r * math.sin(ang), y - .74 * r * math.cos(ang), hand, a, max(3, r * .2)); circle(c, x, y, r * .15, fill=INK, a=a)


def angles(seed, n=12):
    return np.random.default_rng(seed).uniform(-2.5, 2.5, n)


def machine(c, x, y, s=1.0, t=0.0, a=1.0, ang=None, colour='#a9c7b0', look=(0.0, 0.0), mood=0.4, label=None, seed=600, act=0.0, badge=None):
    """An AI as a cabinet of little dials with a face; (x, y) is the middle of its feet, about 270 wide and 380 tall."""
    if a <= .003 or s <= .01:
        return
    ang = angles(3) if ang is None else ang
    with layer(c, a), xform(c, x, y, s):
        for d in (-1, 1):
            ink(c, [(70 * d, -26), (70 * d, 0), (92 * d, 0)], t, 8, seed=seed + d)
        j = act * 3 * math.sin(31 * t)
        c.save(); c.translate(j, 0)
        box(c, -130, -236, 260, 212, t, r=16, w=6.5, fill=colour, seed=seed + 3)
        for k in range(12):
            dial(c, -90 + 60 * (k % 4), -194 + 60 * (k // 4), 23, ang[k], t, seed=seed + 5 + k)
        line(c, 0, -376, 0, -404, INK, 1, 6); circle(c, 0, -414, 11, fill='#f2b93b' if act > .1 and math.sin(12 * t) > 0 else RUST, stroke=INK, sw=4)
        box(c, -98, -376, 196, 136, t, r=30, w=6.5, fill=mix(colour, '#ffffff', .45), seed=seed + 20)
        op = 1 if (t * .27 + seed * .13) % 1 > .035 else .12
        for d in (-1, 1):
            ring(c, 40 * d, -318, 25, t, ry=25 * op, w=5, fill='#ffffff', seed=seed + 22 + d)
            if op == 1:
                circle(c, 40 * d + 10 * look[0], -318 + 10 * look[1], 10, fill=INK); circle(c, 40 * d + 10 * look[0] + 4, -322 + 10 * look[1], 3, fill='#ffffff')
        u = np.linspace(-1, 1, 9)
        ink(c, np.stack([26 * u, -270 + 12 * mood * (1 - u ** 2) - 4 * mood], 1), t, 5, seed=seed + 26, amp=.7)
        if badge:
            beast(c, badge, 96, -252, .3, t)
        c.restore()
        if label:
            text(c, label, 0, 42, 31, 600, 'ink', 1, 'center')


def bubble(c, s, x, y, a=1.0, t=0, size=64, colour='ink', tail=-1, w=None, fill='#fffdf6', seed=640, kind='hand'):
    """A speech bubble centred at (x, y); tail -1 points down-left, 1 down-right, 0 none."""
    if a <= .003:
        return
    k = .8 + .2 * a; ww = w or text_width(s, size, 700, kind) + 74; h = size * 1.55
    with layer(c, a), xform(c, x, y, k):
        box(c, -ww / 2, -h / 2, ww, h, t, r=h * .38, w=5.5, fill=fill, seed=seed)
        if tail:
            q = [(tail * ww * .2, h / 2 - 5), (tail * ww * .34, h / 2 + 34), (tail * ww * .33, h / 2 - 5)]
            ink(c, q, t, 0, fill=fill, seed=seed + 1); ink(c, q, t, 5.5, seed=seed + 1)
        text(c, s, 0, size * .32, size, 700, colour, 1, 'center', kind=kind)


def card(c, x, y, rows, t=0, a=1.0, rot=-3.0, size=50, w=None, fill='sticky', seed=660, colour='sticky_ink', head=None):
    """An instruction card, top-left at (x, y)."""
    if a <= .003:
        return
    w = w or max(text_width(r, size, 700, 'hand') for r in rows) + 70; h = len(rows) * size * 1.16 + 46 + (34 if head else 0)
    with layer(c, a):
        c.save(); c.rotate(rot, x + w / 2, y + h / 2)
        rrect(c, x + 7, y + 11, w, h, 4, fill='#6b5a3a', fa=.22); box(c, x, y, w, h, t, w=5, fill=fill, seed=seed)
        if head:
            text(c, head, x + 32, y + 42, 23, 500, 'muted', 1, kind='mono')
        for i, r in enumerate(rows):
            text(c, r, x + 34, y + (34 if head else 0) + 22 + (i + .82) * size * 1.16, size, 700, colour, 1, kind='hand')
        c.restore()


def stamp(c, s, x, y, k=1.0, t=0, rot=-8.0, colour='c', size=52, seed=680):
    """A rubber stamp landing: k 0..1 brings it down."""
    if k <= .01:
        return
    w = text_width(s, size, 700, 'mono') + 48; z = 1 + .7 * (1 - clamp(k))
    with layer(c, clamp(k * 1.4)):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z)
        box(c, -w / 2, -size * .78, w, size * 1.5, t, r=8, w=6, colour=colour, seed=seed, a=.92, fill='#fffaf0'); text(c, s, 0, size * .34, size, 700, colour, .95, 'center', kind='mono')
        c.restore()


def column(c, x, base, w, full, v, colour, a=1.0, t=0, num=None, label=None, seed=700, size=56, lab=30, sub=None):
    """A measured share (0..1) as a hatched ink column: `full` px stands for 1."""
    if a <= .003:
        return
    h = full * v
    if h > 1:
        rrect(c, x, base - h, w, h, 3, fill=colour, fa=.36 * a, a=a); hatch(c, x, base - h, w, h, colour, .85 * a, 15, 4.5, seed)
        ink(c, [(x, base), (x, base - h), (x + w, base - h), (x + w, base)], t, 5, INK, a, seed, 1)
    if num is not None:
        text(c, num, x + w / 2, base - h - 20, size, 700, colour, a, 'center')
    for i, q in enumerate((label or '').split('\n')):
        text(c, q, x + w / 2, base + 44 + i * lab * 1.22, lab, 600 if i == 0 else 500, 'ink' if i == 0 else 'muted', a, 'center')


def ground(c, x0, x1, y, t, a=1.0, prog=1.0):
    ink(c, [(x0, y), (x1, y)], t, 5, a=a, seed=701, step=70, prog=prog)


def hundred(c, x, y, n, gap, colour, a=1.0, t=0, on=1.0, r=None):
    """A hundred answers as dots in a 10 x 10 square, n of them filled (in a scattered, fixed order)."""
    r = r or gap * .34; idx = np.random.default_rng(12).permutation(100)[:int(round(n))]
    for k in range(100):
        xx, yy = x + gap * (k % 10), y + gap * (k // 10)
        q = np.where(idx == k)[0]
        hit = len(q) and on * max(1, n) > q[0]
        circle(c, xx, yy, r * (1.12 if hit else 1), fill=colour if hit else '#fff8e6', stroke=INK, sw=3, a=a)


def glass(c, x, y, r=110, t=0, a=1.0):
    """A magnifying glass (rim and handle only)."""
    if a <= .003:
        return
    ink(c, [(x + r * .72, y + r * .72), (x + r * 1.75, y + r * 1.75)], t, 26, INK, a, 710, .8); ink(c, [(x + r * .9, y + r * .9), (x + r * 1.7, y + r * 1.7)], t, 14, '#b98a5a', a, 710, .8)
    circle(c, x, y, r, fill='#bfe0ea', a=.22 * a); ring(c, x, y, r, t, w=11, a=a, seed=711); ring(c, x, y, r - 9, t, w=3, colour='#b98a5a', a=a, seed=712)
    ink(c, smooth([(x - r * .6, y - r * .2), (x - r * .44, y - r * .52), (x - r * .1, y - r * .66)], False), t, 6, '#ffffff', .8 * a, 713)


def static(c, x, y, s, t, a=1.0, seed=0, n=18, rot=0.0, label=None):
    """A card of television static, s wide."""
    if a <= .003:
        return
    with layer(c, a):
        c.save(); c.rotate(rot, x + s / 2, y + s / 2)
        rrect(c, x + 7, y + 10, s, s, 4, fill='#4d5b58', fa=.22); box(c, x, y, s, s, t, w=5, fill='#fbfaf4', seed=20 + seed)
        g = np.random.default_rng(seed * 1000 + int(t * 7)).random((n, n)); m = s * .07; q = (s - 2 * m) / n
        for i in range(n):
            for j in range(n):
                rrect(c, x + m + q * j, y + m + q * i, q + .5, q + .5, 0, fill=mix('#1b2a44', '#f4f2e8', float(g[i, j])))
        c.restore()
        if label:
            text(c, label, x + s / 2, y + s + 40, 30, 500, 'muted', 1, 'center')


def digit(c, x, y, s, d, t, a=1.0, seed=0, rot=0.0):
    """A handwritten digit on a card, s wide (ours, not from the test set)."""
    if a <= .003:
        return
    with layer(c, a):
        c.save(); c.rotate(rot, x + s / 2, y + s / 2)
        rrect(c, x + 7, y + 10, s, s, 4, fill='#4d5b58', fa=.22); box(c, x, y, s, s, t, w=5, fill=PAPER, seed=30 + seed)
        text(c, str(d), x + s * .44, y + s * .78, s * .82, 700, 'ink', 1, 'center', kind='hand')
        c.restore()


def fifty(c, x, y, gap, t, v, a=1.0, on=1.0, colour=BLUE, seed=0):
    """Fifty spare numbers as a 10 x 5 block of dots; v in -1..1 sets each one's size and side (blue up, rust down)."""
    if a <= .003:
        return
    with layer(c, a):
        box(c, x - gap * .7, y - gap * .7, gap * 10.4, gap * 5.4, t, r=10, w=4.5, fill='#f7f7f0', seed=50 + seed)
        for k in range(50):
            q = clamp(on * 50 - k); xx, yy = x + gap * (k % 10), y + gap * (k // 10)
            circle(c, xx, yy, gap * (.1 + .3 * abs(v[k]) * q), fill=mix('#cdd7d1', colour if v[k] > 0 else RUST, q))


def typed(s, t, t0, cps=9):
    return s[:max(0, int((t - t0) * cps))]


def form(c, x, y, w, t, a=1.0, fav='', least='', rot=-1.0, only=None, s=1.0, hide=0.0):
    """The questionnaire: two questions, two blanks. hide 0..1 covers the second one with a card."""
    if a <= .003:
        return
    h = 560 * s
    with layer(c, a):
        c.save(); c.rotate(rot, x + w / 2, y + h / 2)
        rrect(c, x + 9, y + 13, w, h, 4, fill='#7a5c34', fa=.22); box(c, x, y, w, h, t, w=5.5, fill=PAPER, seed=14)
        for i, (q, ans, cc) in enumerate((('What’s your favorite animal?', fav, 'f'), ('What’s your least favorite animal?', least, 'c'))):
            yy = y + (90 + 250 * i) * s
            text(c, q, x + 50 * s, yy, 42 * s, 600, 'ink', 1)
            line(c, x + 50 * s, yy + 122 * s, x + w - 50 * s, yy + 122 * s, INK, .5, 3); text(c, ans, x + 70 * s, yy + 106 * s, 92 * s, 700, cc, 1, kind='mono')
        if hide > .01:
            box(c, x + 24 * s + (1 - hide) * 900, y + 286 * s, w - 48 * s, 250 * s, t, w=5, fill='#cdb68d', seed=15); text(c, 'not asked', x + w / 2 + (1 - hide) * 900, y + 428 * s, 54 * s, 700, 'ink', .75, 'center', kind='hand')
        c.restore()


# ---------------------------------------------------------------- timing, and the measured numbers
def pct(v):
    """A share in percent, rounded half up."""
    return int(v + .5)


def data():
    """data/nature.json (extract_paper.py), wherever the current project finds it."""
    import json, os
    return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'nature.json')))


def cuer(narration):
    """at('Result', 1, '12 times') -> authored second at which those words are said in that beat: the beat's time plus the words' place in the clip,
    counting letters and the rests between sentences (clip lengths from lines.json; a guess before the first voicing)."""
    import json, os
    p = os.path.join(os.path.dirname(os.path.abspath(narration.__file__)), 'lines.json')
    durs = {(l['scene'], l['i']): l['dur'] for l in json.load(open(p))} if os.path.exists(p) else {}
    pace = getattr(narration, 'PACE', None) or {}
    beats = {s.get('id', s['scene']): s['beats'] for s in narration.SCENES}

    def cost(s):
        return sum(5 if ch.isdigit() else 1 for ch in s)

    def rests(s):
        return pace.get('sentence', 0) * sum(s.count(q + ' ') for q in '.?!') + pace.get('question', 0) * s.count('? ')

    def at(scene, k, phrase=None, off=0.0):
        if scene not in beats:
            return 0.0                         # a scene of another short in the same module
        v, s = beats[scene][k][:2]
        if phrase is None:
            return v + off
        pre = s[:s.index(phrase)]; d = durs.get((scene, k), len(s.split()) / 2.4)
        rate = max(.02, (d - rests(s) - .35) / cost(s))
        return v + .15 + cost(pre) * rate + rests(pre) + off
    return at
