"""Scenes for `build`. Maps: redrawn from the paper's Figs. 3, 6, 7; curves: data/curves.json. Iterate with
`make preview P=decoding/videos/build SCENE=X T="2 8 14"`."""
from buildkit import *

GCK = ('graphcast', 'z500')


class ColdOpen(Scene):
    """Today's globe goes in, the later one comes out, and the middle is numbers; then it opens."""
    dur = 31.0
    fade_in = .9
    cues = [(0.4, 'whoosh_soft'), (5.2, 'pop'), (20.2, 'whoosh'), (24.0, 'draw')]

    def draw(self, c, t):
        z = ramp(t, 9.0, 3.5, e_io); op = ramp(t, 20.0, 3.0, e_io)
        sp = 1 + .16 * z
        with xform(c, 0, 0, sp, 0, 960, 540):
            g1 = ramp(t, .2, 1.4) * (1 - .55 * z)
            globe(c, F('graphcast', 'z500', 'input'), 350 - 60 * z, 540, 235, -60 + 2.2 * t, 25, g1, res=.8)
            text(c, 'the weather now', 350 - 60 * z, 838, 34, 500, 'ink', g1 * (1 - z), 'center')
            k2 = ramp(t, 5.0, 1.4)
            globe(c, F(), 1570 + 60 * z, 540, 235, -60 + 2.2 * t, 25, k2 * (1 - .55 * z) * (1 - .7 * op), res=.8)
            text(c, 'six hours from now', 1570 + 60 * z, 838, 34, 500, 'ink', k2 * (1 - z), 'center')
            kb = ramp(t, 2.2, 1.2)
            gap = 250 * op
            for s in (-1, 1):
                cx = 960 + s * (85 + gap)
                c.save(); c.clipRect(skia.Rect.MakeXYWH(cx - 85, 220, 170, 640))
                rrect(c, (960 - 170 if s < 0 else 960) + s * gap, 220, 340 if s < 0 else 170, 640, 0 if s > 0 else 26, fill='#0a1226', fa=.96 * kb)
                digits(c, t, cx - 85, 230, 170, 620, kb * (.25 + .75 * z), 170 if s < 0 else 190, size=17)
                c.restore()
                rrect(c, cx - 85, 220, 170, 640, 18, stroke=LOOK['cold'], sw=3, a=kb * .8)
            for i, (xa, xb, tt) in enumerate(((600, 770, 2.6), (1150, 1320, 4.2))):
                ka = ramp(t, tt, .8) * (1 - z)
                arrow(c, xa, 540, xb - 10, 540, 'y', ka, 6, head=22, prog=ka)
        if op > 0:
            globe(c, soft(F('graphcast', 'z500', 'skip'), 1), 960, 540, 225 * e_back(clamp(op)) + .1, -60 + 2.2 * t, 25, op, night=.16)
            kq = ramp(t, 24.0, .9)
            big(c, 'What’s your forecast so far?', 960, 982, 60, 'y', kq, 'center')
        tag(c, 'maps redrawn from the paper (Fig. 6): how pressure is changing  ·  the machine is our picture', 120, 1046, ramp(t, 2, 1), size=16)


class Title(TitleCard):
    LINE1, LINE2, SIZE = 'Watch this AI', 'build a forecast', 100

    def art(self, c, t):
        globe(c, grow(ramp(t, .8, 5.5, e_io)), 1440, 540, 400, -40 + 5 * t, 30, ramp(t, 0, 1.0))
        tag(c, 'maps: the paper’s Fig. 6; our blend between them', 1440, 1000, ramp(t, 1.5, .8), 'center')


class Stages(Scene):
    """Sixteen panes; a light goes through and each adds something. Then a pinned clock."""
    dur = 30.5
    chapter = 0
    cues = [(0.2, 'whoosh'), (10.2, 'draw'), (20.0, 'pop')]

    def draw(self, c, t):
        header(c, t, '01', 'the stages', 'Sixteen *stages*')
        Y = 620
        kg = ramp(t, 1.0, 1.2)
        globe(c, F('graphcast', 'z500', 'input'), 260, Y, 150, -50 + 4 * t, 28, kg, res=.9)
        pos = None
        if t > 12.0:
            pos = ((t - 12.0) / 6.0 * 17.4) % 19.5 - .4
        panes(c, 520, 1400, Y, 430, ramp(t, 2.6, 5.0, e_lin) * 18, pos, 1, w=62)
        done = ramp(t, 17.3, 1.0)
        globe(c, F(), 1660, Y, 150, -50 + 4 * t, 28, .12 * kg + .88 * done, res=.9)
        big(c, 'GraphCast', 960, 340, 46, 'ink', window(t, 1.6, 11.0), 'center')
        if t > 12.4 and t < 19.6:
            n = int(clamp(pos, 0, 16))
            text(c, f'stage {n}' if n else 'in', 960, 345, 44, 600, 'y', window(t, 12.4, 19.2), 'center', kind='mono')
        k = ramp(t, 20.0, .9)
        if k > 0:
            rrect(c, 520 - 40, 300, 960, 72, 36, fill='#0e1730', fa=.95 * k, stroke='y', sw=2.5, a=k)
            x = 530; circle(c, x, 336, 20, stroke='y', sw=3.5, a=k); line(c, x, 336, x, 323, 'y', k, 3.5); line(c, x, 336, x + 9, 340, 'y', k, 3.5)
            text(c, 'every stage: the weather six hours from now', 980, 348, 34, 600, 'ink', k, 'center')
            for i in range(16):
                xx = 520 + i * 880 / 15
                line(c, xx, 376, xx, 400, 'y', ramp(t, 20.8 + i * .06, .4) * .8, 2)
        kd = ramp(t, 22.5, .9)
        arrow(c, 520, 900, 1400, 900, LOOK['cold'], kd, 5, head=20, prog=kd)
        text(c, 'deeper, not later', 960, 952, 36, 400, LOOK['cold2'], kd, 'center', kind='italic')
        tag(c, 'the panes are our picture', MX, 1012, kg)


GARB = None


def garbled():
    """Our picture of a failed map: marks and spikes over a faint pattern."""
    global GARB
    if GARB is None:
        r = np.random.default_rng(5); v = .5 * soft(F('graphcast', 'z500', 'skip'), 3)
        j, i = np.indices(v.shape)
        v = v + .45 * np.sign(np.sin(i / 5.5) * np.sin(j / 5.5)) * nd.gaussian_filter(r.random(v.shape) > .5, 14) * 1.2
        sp = nd.gaussian_filter((r.random(v.shape) > .9988).astype(float), 4); v = v + 2.2 * sp / sp.max() * np.sign(soft(r.normal(size=v.shape), 12))
        GARB = v.astype(np.float32)
    return GARB


class Shorthand(Scene):
    dur = 36.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (10.2, 'blip'), (18.4, 'whoosh_soft'), (31.0, 'pop')]

    def draw(self, c, t):
        header(c, t, '02', 'the translator', 'Can’t we just *look?*', out=17.6)
        a1 = window(t, .8, 17.7, .8, .6)
        if a1 > 0:
            put(c, tile('raw', 4), 200, 420, 400, a1 * ramp(t, 4, .8))
            text(c, 'half-finished numbers', 400, 870, 30, 500, 'ink', a1 * ramp(t, 4, .8), 'center')
            kk = a1 * ramp(t, 1.0, .8)
            for i, cc in enumerate((.9, .6)):
                stagepane(c, 800 + 30 * i, 620, 90, 380, .5 * (1 - i) + .3 * math.sin(2 * t), kk)
            text(c, 'the map maker', 815, 870, 30, 500, 'y', kk, 'center')
            arrow(c, 620, 620, 730, 620, 'y', a1 * ramp(t, 5.5, .6), 5, head=18); arrow(c, 895, 620, 985, 620, 'y', a1 * ramp(t, 9.6, .6), 5, head=18)
            kr = a1 * ramp(t, 10.0, .7)
            flat(c, garbled(), 1020, 395, 780, kr, gain=1 + .25 * math.sin(3 * t), coast=.5)
            text(c, 'strange marks, values far too big', 1410, 870, 30, 500, LOOK['hot'], kr * ramp(t, 12, .7), 'center')
            tag(c, 'left: the paper’s Fig. 3  ·  right: illustration (our picture of a failed map)', MX, 1000, a1)
        a2 = ramp(t, 18.2, .9)
        if a2 > 0:
            d = 16 * ramp(t, 22.0, 9.5, e_lin)
            zoom = ramp(t, 18.2, 2, e_io)
            morph_tile(c, 'raw', d, 150, 170, 790, a2, LOOK['cold'], 3)
            text(c, 'one inner number, everywhere on the globe', 545, 1004, 27, 500, 'muted', a2, 'center')
            for k in range(9):
                kk = a2 * ramp(t, 22.0 + k * 1.19 - (.5 if k else 0), .5)
                x, y = 1040 + (k % 3) * 250, 190 + (k // 3) * 262
                put(c, tile('raw', k), x, y, 222, kk, 'y' if abs(d / 2 - k) < .5 else 'line', 10, 3)
                text(c, 'before stage 1' if k == 0 else f'after {2 * k}', x + 111, y + 246, 19, 500, 'muted', kk, 'center', kind='mono')
            ks = ramp(t, 31.0, .8)
            if ks > 0:
                rrect(c, 330, 520, 1260, 130, 20, fill='#0a1020', fa=.95 * ks, stroke='y', sw=2.5, a=ks)
                big(c, 'every stage, its own private shorthand', 960, 602, 58, 'y', ks, 'center')


class Translator(Scene):
    dur = 24.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (9.5, 'draw'), (17.2, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '02', 'the translator', 'One *translator* per stage', out=16.6)
        d = 16 * ramp(t, 10.5, 6.2, e_lin) if t < 17.2 else 8
        m = ramp(t, 17.0, 1.6, e_io)
        a = ramp(t, .6, .8)
        S, Y = 560, 330
        al = a * (1 - ramp(t, 16.9, .6))
        morph_tile(c, 'raw', d, 180, Y, S, al)
        text(c, 'as the stage wrote it', 180 + S / 2, Y + S + 50, 32, 500, 'muted', al, 'center')
        kt = ramp(t, 2.6, 1.0)
        cx = 960
        for i in range(3):
            stagepane(c, cx - 34 + 34 * i, Y + S / 2, 70, 330, (.5 + .5 * math.sin(3 * t - i)) * .8, al * kt, colour='#ffc46b')
        text(c, 'translator', cx, Y + S / 2 + 230, 32, 600, 'y', al * kt, 'center')
        for j in range(5):
            u = (t * .35 + j / 5) % 1
            glow(c, lerp(760, 1160, u), Y + S / 2 + 60 * math.sin(j * 2.4), 18, LOOK['hot2'], al * kt * math.sin(math.pi * u))
        k2 = ramp(t, 6.0, 1.0)
        xr = lerp(1180, 150, m); sr = lerp(S, 430, m); yr = lerp(Y, 330, m)
        morph_tile(c, 'fixed', d, xr, yr, sr, a * k2, 'y', 3)
        text(c, 'in the last stage’s shorthand', xr + sr / 2, yr + sr + 50, 32, 500, 'ink', al * k2, 'center')
        ks = al * ramp(t, 10.3, .6)
        s = stage_of(d)
        text(c, 'before stage 1' if s == 0 else f'after stage {s}', 960, 1000, 30, 600, 'y', ks, 'center', kind='mono')
        if m > 0:
            text(c, 'translated numbers', 365, 830, 32, 500, 'ink', ramp(t, 18.2, .6), 'center')
            kp = ramp(t, 18.4, .8)
            for i in range(2):
                stagepane(c, 770 + 30 * i, 545, 90, 360, .5, kp)
            text(c, 'the map maker', 785, 830, 32, 500, 'y', kp, 'center')
            arrow(c, 600, 545, 700, 545, 'y', kp, 5, head=18); arrow(c, 860, 545, 950, 545, 'y', ramp(t, 18.8, .6), 5, head=18)
            globe(c, F('graphcast', 'z500', 'skip'), 1380, 545, 370 * e_out(clamp(ramp(t, 19.0, 1.4))) + .1, -40 + 3 * t, 28, ramp(t, 19.0, 1.0))
        tag(c, 'numbers: the paper’s Fig. 3, GraphCast' if t < 17.4 else 'number map: Fig. 3  ·  globe: Fig. 6, before the first stage', MX, 1012 if m > .5 else 290, a)


class Hero(Scene):
    """The globe fills the frame. Real at both ends (Fig. 6); blended in between."""
    dur = 42.0
    chapter = 2
    fade_in = .9
    cues = [(0.2, 'whoosh_soft'), (20.4, 'draw'), (31.0, 'impact_soft')]

    def draw(self, c, t):
        u = ramp(t, 20.8, 9.6, e_lin)
        sp = ramp(t, 0, 20, e_io)
        lat = lerp(30, -50, ramp(t, 10.5, 5.5, e_io)); lat = lerp(lat, 40, ramp(t, 32.5, 6.0, e_io))
        lon = -80 + 60 * ramp(t, 0, 17, e_smooth) + .7 * t
        r = lerp(400, 455, ramp(t, 9, 8, e_io))
        globe(c, grow(u), 960, 545, r, lon, lat, ramp(t, .1, 1.2), gain=1.08)
        kl = ramp(t, 1.6, .9)
        if kl > 0:
            text(c, 'pressure, high up', 120, 900, 30, 600, 'ink', kl)
            legend(c, 120, 950, kl, 'falls', 'rises', 200, 28)
        ka = ramp(t, 9.0, .8)
        n = int(round(16 * u))
        lab = 'before the first stage' if u <= 0 else 'finished' if u >= 1 else 'down through the stages'
        big(c, lab, 120, 200, 46, 'y', ka)
        for i in range(16):
            on = clamp(16 * u - i)
            y = 200 + i * 42
            rrect(c, 1640, y, 160, 26, 6, fill=mix('#13203f', 'y', on), fa=ka * (.75 + .25 * on), stroke=mix('faint', 'y', on), sw=1.5, a=ka)
        text(c, 'stage 1', 1620, 221, 20, 500, 'muted', ka, 'right', kind='mono'); text(c, 'stage 16', 1620, 851, 20, 500, 'muted', ka, 'right', kind='mono')
        s = 'the paper’s map (Fig. 6)' if u <= 0 or u >= 1 else 'our blend between two real maps'
        tag(c, s, 1800, 1000, ka, 'right', 20)


class Score(Scene):
    """Fig. 5d: share of the do-nothing error left, per stage."""
    dur = 32.5
    chapter = 2
    cues = [(0.2, 'whoosh'), (11.2, 'draw'), (22.2, 'draw')]

    def draw(self, c, t):
        header(c, t, '03', 'the forecast', 'How much *error* is left?')
        z, q = CURVES['mse']['GraphCast']['z500'], CURVES['mse']['GraphCast']['q500']
        X0, X1, YB, YT = 250, 1780, 900, 340
        yy = lambda v: YB - (YB - YT) * v
        dx = (X1 - X0) / 18
        k0 = ramp(t, 1.2, .9)
        line(c, X0 - 20, YB, X1, YB, 'faint', k0, 2)
        kt = ramp(t, 3.0, 1.0)
        line(c, X0 - 20, YT, X1, YT, 'y', kt, 3, dash=[12, 10])
        text(c, 'saying “nothing will change”', X1, YT - 18, 30, 500, 'y', kt, 'right', kind='italic')
        text(c, '100%', X0 - 34, YT + 10, 26, 500, 'y', kt, 'right', kind='mono'); text(c, '0', X0 - 34, YB + 8, 26, 500, 'muted', k0, 'right', kind='mono')
        foc = ramp(t, 22.0, 1.0)
        GR = '#55d6a8'
        for i in range(17):
            x = X0 + (i + .5) * dx
            kz = ramp(t, 11.0 + i * .33, .8, e_out); kq = ramp(t, 22.2 + i * .26, .8, e_out)
            hz, hq = (YB - yy(z[i])) * kz, (YB - yy(q[i])) * kq
            bw = dx * .74
            kh = ramp(t, 3.2 + i * .12, .7)
            rrect(c, x - bw / 2, YB - (YB - YT) * kh, bw, (YB - YT) * kh, 6, fill='y', fa=.10 * kh, stroke='y', sw=1.2, a=.28 * kh)
            if hq > 1:
                g = skia.GradientShader.MakeLinear([skia.Point(0, YB - hq), skia.Point(0, YB)], [col(GR, .95), col(GR, .12)])
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - bw / 2, YB - hq, bw, hq), 6, 6), skia.Paint(AntiAlias=True, Shader=g))
            if hz > 1:
                hz = max(hz, 5 * kz)
                g = skia.GradientShader.MakeLinear([skia.Point(0, YB - hz), skia.Point(0, YB)], [col('#bfe3ff'), col(GC, .55)])
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - bw / 2 + 6, YB - hz, bw - 12, hz), 5, 5), skia.Paint(AntiAlias=True, Shader=g))
            if i in (0, 4, 8, 12, 16):
                text(c, 'before' if i == 0 else f'{i}', x, YB + 36, 24, 500, 'muted', k0, 'center', kind='mono')
        text(c, 'stage', X1 - 4, YB + 36, 24, 500, 'muted', k0, 'right', kind='mono')
        x8 = X0 + 8.5 * dx
        kp = window(t, 16.0, 21.8, .7, .5)
        line(c, x8, yy(z[8]) - 14, x8, yy(.36), '#bfe3ff', kp, 3)
        text(c, 'pressure: 6% left', x8, yy(.39), 44, 600, '#bfe3ff', kp, 'center')
        km_ = ramp(t, 25.5, .7)
        line(c, x8, yy(q[8]) - 12, x8, yy(.60), GR, km_, 3)
        text(c, 'moisture: about 40% left', x8 + 10, yy(.63), 44, 600, GR, km_, 'center')
        tag(c, 'squared error, mean of 48 forecasts; read from the paper’s Fig. 5d', MX, 1005, k0)


LIM = (500, 350, 75, 64)
STG = (1, 2, 14, 15)


class Strokes(Scene):
    """Fig. 7 (top row). At the end all four share stage 1's colour scale."""
    dur = 31.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (12.2, 'whoosh_soft'), (16.0, 'pop'), (23.0, 'draw')]

    def draw(self, c, t):
        m = ramp(t, 12.0, 1.4, e_io); same = ramp(t, 23.0, 2.6, e_io)
        x0, y0, w0 = 700, 140, 1090
        w1 = 535; st = 1.2; h1 = map_h(w1, EURO, st)
        for i in range(4):
            a = ramp(t, (.5, 13.0, 16.2, 17.6)[i], .9)
            if a <= 0:
                continue
            x, y = x0 + (i % 2) * (w1 + 20), y0 + (i // 2) * (h1 + 30)
            w = lerp(w0, w1, m) if i == 0 else w1
            g = lerp(1, LIM[i] / LIM[0], same)
            key = ('reg', 'z500', i)
            moving = (i == 0 and 0 < m < 1) or 0 < same < 1
            h = flat(c, REG['z500'][i] if moving else key, x, y, w, a, box=EURO, stretch=st, gain=1.1 * g)
            rrect(c, x + 14, y + 14, 150, 46, 10, fill='#070b16', fa=.8 * a)
            text(c, f'stage {STG[i]}', x + 89, y + 46, 27, 600, 'y', a, 'center', kind='mono')
        header(c, t, '04', 'big, then fine', 'What each')
        with xform(c, 0, 74):
            k = ramp(t, .5, .9, e_expo); text(c, 'stage ', MX, 244, 64, 700, 'ink', k); wd = text(c, 'changes', MX + text_width('stage ', 64, 700), 244, 64, 400, 'y', k, kind='italic')
        # how strong, drawn as discs whose area follows the colour limits named in the text
        kk = ramp(t, 23.0, .9)
        if kk > 0:
            for (lab, v, cx) in (('early', 300, 250), ('late', 40, 500)):
                r = 118 * math.sqrt(v / 300)
                glow(c, cx, 610, r * 1.5, LOOK['cold'], .5 * kk); circle(c, cx, 610, r * e_out(kk), fill=LOOK['cold'], a=.9 * kk)
                text(c, lab, cx, 780, 34, 600, 'ink', kk, 'center'); text(c, f'up to {v}' if v == 300 else 'about 40', cx, 818, 24, 500, 'muted', kk, 'center', kind='mono')
            big(c, 'all on one colour scale now', MX, 900, 34, 'y', ramp(t, 25.0, .8))
        else:
            legend(c, MX, 470, ramp(t, 2.5, .8), 'lowers', 'raises', 150, 25)
            text(c, 'the forecast pressure, high up', MX, 525, 25, 500, 'muted', ramp(t, 2.5, .8))
            text(c, 'each map has its own colour scale', MX, 565, 22, 500, 'muted', ramp(t, 13, .8))
        tag(c, 'redrawn from the paper (Fig. 7); sizes in m²/s²', MX, 1005, ramp(t, 1, .8))


class Painter(Scene):
    """Fig. 8 centroids as brush dabs; Fig. 7 wind for the early fronts."""
    dur = 28.5
    chapter = 3
    cues = [(0.2, 'whoosh'), (7.6, 'draw'), (18.6, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '04', 'big, then fine', 'Like a *painter*', out=18.0)
        a1 = 1 - ramp(t, 18.0, .7)
        if a1 > 0:
            u = ramp(t, 1.0, 14.0, e_lin)
            s = 14 * (1 - u) ** 2
            R = 330
            X, Y = 1150, 480
            globe(c, soft(F(), s), X, Y, R, -50 + 2 * t, 30, a1 * ramp(t, .2, 1))
            br = lerp(km(13.2), km(71.6), e_io(u)) / 6371 * R / 2
            an = t * 1.5
            bx, by = X + R * .62 * math.cos(an), Y + R * .62 * math.sin(1.37 * an)
            circle(c, bx, by, br, stroke='y', sw=4, a=a1); circle(c, bx, by, br, fill='y', a=.18 * a1)
            line(c, bx + br * .7, by - br * .7, bx + br * .7 + 110, by - br * .7 - 150, '#d9a45a', a1, 12)
            cen = CURVES['centroid']['GraphCast']['z500']
            x = MX + 70
            for i, v in enumerate(cen):
                d = km(v) / 1500 * 150
                k = ramp(t, 7.6 + i * .35, .7, e_back)
                if k <= 0:
                    continue
                cy = 905
                glow(c, x, cy, d * .8 * k, LOOK['cold'], .35 * a1); circle(c, x, cy, d / 2 * k, fill=mix(LOOK['cold'], 'y', i / 16), a=.95 * a1)
                nx = km(cen[i + 1]) / 1500 * 150 if i < 16 else 0
                if i == 0:
                    text(c, 'about 1,500 km', MX, 790, 34, 600, LOOK['cold2'], a1 * k)
                if i == 16:
                    text(c, 'under 300 km', x + 22, 850, 34, 600, 'y', a1 * ramp(t, 14.0, .7), 'right')
                x += max(64, (d + nx) / 2 + 26)
            tag(c, 'the brush is our picture  ·  pattern sizes: Fig. 8; km are our arithmetic (half a wave)', MX, 1012, a1)
        a2 = ramp(t, 18.4, .9)
        if a2 > 0:
            w = 820; h = map_h(w, EURO, 1.2)
            for i, x in enumerate((130, 970)):
                ka = a2 * ramp(t, 18.4 + i * 3.4, .9)
                flat(c, ('reg', 'u10', i), x, 250, w, ka, box=EURO, stretch=1.2, gain=1.25)
                rrect(c, x + 14, 264, 150, 46, 10, fill='#070b16', fa=.8 * ka); text(c, f'stage {i + 1}', x + 89, 296, 27, 600, 'y', ka, 'center', kind='mono')
                kr = ka * ramp(t, 20.0 + i * 3, .8)
                c.save(); c.rotate(12 if i == 0 else 16, x + w * .29, 250 + h * .34)
                c.drawOval(skia.Rect.MakeXYWH(x + w * .06, 250 + h * .23, w * .42, h * .2), paint('y', kr, stroke=4)); c.restore()
            big(c, 'Wind near the ground: sharp edges, from the very start', MX + 10, 200, 46, 'ink', a2)
            tag(c, 'redrawn from the paper (Fig. 7); each map has its own colour scale', MX + 10, 1005, a2)


class Caution(Scene):
    dur = 17.5
    chapter = 3
    cues = [(0.2, 'whoosh_soft'), (12.0, 'pop')]

    def draw(self, c, t):
        a = ramp(t, .2, 1.0)
        cx, cy, r = 960 + 190 * math.sin(.32 * t), 540 + 50 * math.cos(.4 * t), 285
        digits(c, t, 60, 110, 1800, 900, a * lerp(.9, 1.8, ramp(t, 12, 1.2)), 420, size=25, hole=(cx, cy, r + 46))
        globe(c, F('graphcast', 'z500', 'skip'), cx, cy, r, -50 + 3 * t, 28, a)
        circle(c, cx, cy, r + 22, stroke='y', sw=7, a=a)
        line(c, cx + (r + 24) * .71, cy + (r + 24) * .71, cx + (r + 24) * .71 + 130, cy + (r + 24) * .71 + 130, 'y', a, 18)
        k = ramp(t, 2.6, .8)
        rrect(c, 110, 128, 560, 76, 14, fill='#070b16', fa=.88 * k); big(c, 'What the translator can read', 136, 182, 40, 'ink', k)
        k = ramp(t, 12.2, .8)
        rrect(c, 1180, 880, 620, 76, 14, fill='#070b16', fa=.9 * k); big(c, 'still unread', 1500, 934, 46, 'y', k, 'center')
        tag(c, ILLUS + '; the map is from Fig. 6', MX, 1012, a)


class Payoff(Scene):
    dur = 16.5
    chapter = 3
    cues = [(0.2, 'whoosh_soft'), (8.0, 'whoosh')]

    def draw(self, c, t):
        a = 1 - ramp(t, 7.4, .8)
        if a > 0:
            w, x, y = 1240, 340, 220
            h = map_h(w); nx, ny = 10, 5
            im = flat_img(('graphcast', 'z500', 'full'), w)
            r = np.random.default_rng(3); miss = r.permutation(nx * ny) < 25
            for j in range(ny):
                for i in range(nx):
                    n = j * nx + i
                    k = a * ramp(t, .3 + .03 * ((i * 7 + j * 3) % 17), .6)
                    rc = skia.Rect.MakeXYWH(x + i * w / nx + 2, y + j * h / ny + 2, w / nx - 4, h / ny - 4)
                    if miss[n]:
                        c.drawRect(rc, paint('faint', k * .5, stroke=1.5)); continue
                    c.save(); c.clipRect(rc, True); draw_image(c, im, x, y, w, h, k); c.restore()
            kx = a * ramp(t, 4.2, .6)
            line(c, x - 30, y + h + 30, x + w + 30, y - 30, LOOK['hot'], kx, 10); big(c, 'not this', 960, 945, 54, LOOK['hot'], kx, 'center')
        b = ramp(t, 7.8, 1.0)
        if b > 0:
            globe(c, grow(ramp(t, 11.2, 4.0, e_io)), 960, 530, 420, -70 + 4 * t, 24, b)
            big(c, 'the broad shapes, already in place', 960, 1000, 52, 'y', ramp(t, 8.4, .8) * (1 - ramp(t, 11.4, .5)), 'center')
            big(c, 'better at nearly every stage', 960, 1000, 52, 'y', ramp(t, 12.0, .8), 'center')
        tag(c, 'maps: Fig. 6; our blend between them', MX, 150, ramp(t, 1, .8))


class End(Scene):
    dur = 17.5
    fade_out = 1.6
    cues = [(0.3, 'whoosh_soft'), (12.5, 'pop')]

    def draw(self, c, t):
        kicker(c, 'a question to think about', MX, 170, ramp(t, .2, .7), 'y', 22)
        rich(c, 'One forecast goes {c:badly wrong.}', MX, 260, 60, 1500, t, 1.6, .05, .5)
        rich(c, 'Which stage would you {y:open first?}', MX, 345, 60, 1500, t, 5.0, .05, .5)
        pos = 8.5 + 7.5 * math.sin(.62 * t - .6)
        a = ramp(t, .6, 1)
        panes(c, 190, 1110, 660, 380, ramp(t, .4, 2.6, e_lin) * 18, pos, a, w=62)
        globe(c, grow(clamp((pos - 1) / 15)), 1500, 620, 270, -40 + 3 * t, 28, a)
        k = ramp(t, 12.5, .8)
        text(c, 'Beylich et al., October 2026 (preprint)', MX, 945, 28, 600, 'ink', k)
        text(c, 'arxiv.org/abs/2610.24110', MX, 988, 28, 500, 'g', k, kind='mono')
        text(c, 'an unofficial explainer, not made by the authors', 1800, 988, 21, 500, 'muted', k, 'right', kind='mono')
        tag(c, 'maps: Fig. 6; our blend between them', 1500, 930, a, 'center')
