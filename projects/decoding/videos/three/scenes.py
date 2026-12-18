"""Scenes for `three`. Globes carry the paper's maps (Fig. 6); curves come from data/curves.json (Figs. 5, 8, 10); the net, the funnel, the
wind, the patterns and the glasses are our pictures, tagged. Iterate: make preview P=decoding/videos/three SCENE=X T="2 8 14"."""
from threekit import *

AX = (200, 730, 1260)                      # window lefts
AW, AH, AY = 460, 690, 150


def windows(c, t, a=1.0, lit=(1, 1, 1), y=AY, spin=5.0, var='z500', cols=('full',) * 3, names=True, r=205, vs=None, lon0=-40, lat=28):
    for i, m in enumerate(ORDER):
        x = AX[i]; l = lit[i]
        arch(c, x, y, AW, AH, MODEL_COL[m], a, l)
        if l > 0:
            with in_arch(c, x, y, AW, AH):
                v = (vs[i] if vs is not None else F(m, var, cols[i]))
                globe(c, v, x + AW / 2, y + 315, r, lon0 + spin * t, lat, a * l, res=.85, halo=.5)
        if names:
            text(c, NAME[m], x + AW / 2, y + AH - 62, 40, 600, MODEL_COL[m], a * l, 'center')


class ColdOpen(Scene):
    dur = 30.0
    fade_in = 1.0
    cues = [(0.4, 'whoosh_soft'), (9.0, 'draw'), (12.0, 'draw'), (17.0, 'draw'), (20.5, 'whoosh_soft')]

    def draw(self, c, t):
        k = [ramp(t, .3 + .9 * i, 1.4) for i in range(3)]
        inside = [ramp(t, 9.8, 1.2), ramp(t, 12.6, 1.2), ramp(t, 17.6, 1.2)]
        back = ramp(t, 20.6, 1.5, e_io)
        for i, m in enumerate(ORDER):
            x = AX[i]; ins = inside[i] * (1 - back)
            arch(c, x, AY, AW, AH, MODEL_COL[m], min(1, k[i] * 1.4), k[i])
            with in_arch(c, x, AY, AW, AH):
                cx, cy = x + AW / 2, AY + 330
                lon = -40 + 5 * t
                if i == 0:
                    globe(c, F(m, 'z500', 'input'), cx, cy, 195, lon, 28, k[i] * (1 - .6 * ins), res=.8, halo=.5)
                    mesh(c, cx, cy, 195, lon, 28, t, ins, level=2)
                else:
                    globe(c, F(m, 'z500', 'input'), cx, cy, 195, lon, 28, k[i] * (1 - ins), res=.8, halo=.5)
                    if i == 1 and ins > 0:
                        funnel(c, cx - 170, cy, .46, t, ins, shown=6 * ramp(t, 12.6, 2.6, e_lin), head=(t * 1.8) % 6, dx=150, full=560)
                    if i == 2 and ins > 0:
                        globe(c, blocky(F(m, 'z500', 'input'), 12), cx, cy, 120, lon, 28, ins, res=1, halo=.5, relief=0)
            text(c, ('a net', 'a funnel', 'small and cheap')[i], x + AW / 2, AY + AH - 60, 42, 400, MODEL_COL[m], ins, 'center', kind='italic')
        text(c, 'how the weather just changed', W / 2, 945, 40, 400, 'muted', window(t, 2.0, 8.8, .7, .5), 'center', kind='italic')
        kq = ramp(t, 21.0, .8)
        for i in range(2):
            text(c, '?', AX[i] + AW + 35, 560, 110, 400, 'y', kq * ramp(t, 21.0 + i * .3, .6), 'center', kind='italic')
        text(c, 'Three ways of working, or one?', W / 2, 950, 50, 400, 'y', kq, 'center', kind='italic')
        note(c, REAL + ' (Fig. 6)', W / 2, 1000, ramp(t, 1.5, .8) * .9, 15, 'muted', 'center')


class Title(TitleCard):
    LINE1, LINE2, SIZE = 'Three AIs,', 'one way to forecast', 88

    def art(self, c, t):
        for i, m in enumerate(ORDER):
            x, w, h = 1105 + i * 250, 215, 470
            k = ramp(t, .1 + .25 * i, 1.0)
            arch(c, x, 300, w, h, MODEL_COL[m], k)
            with in_arch(c, x, 300, w, h):
                globe(c, F(m), x + w / 2, 300 + 245, 260, -30 + 5 * t + 0 * i, 25, k, halo=.4, res=.8)


class Net(Scene):
    """GraphCast: 40,962 mesh points (Sec. 2a); drawn with 642."""
    dur = 15.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (4.0, 'draw')]

    def draw(self, c, t):
        z = e_io(clamp(t / 15))
        x, y, r = lerp(1290, 1210, z), lerp(570, 590, z), lerp(340, 415, z)
        lon = -60 + 4 * t
        globe(c, F(), x, y, r, lon, 24, 1, gain=.55, night=.3)
        mesh(c, x, y, r, lon, 24, t, 1, level=3, grow_=ramp(t, 3.0, 4.5, e_io))
        header(c, t, '01', 'how they’re built', 'A *net*')
        text(c, 'GraphCast', MX, 400, 46, 600, GC, ramp(t, 1.0, .7))
        text(c, 'about 40,000 points', MX, 470, 34, 400, 'ink', ramp(t, 5.4, .7))
        n = int(clamp((t - 9.5) / 4.2) * 16)
        k = ramp(t, 9.0, .7)
        for i in range(16):
            circle(c, MX + 14 + 34 * (i % 8), 560 + 36 * (i // 8), 11, fill=GC if i < n else 'faint', a=k)
        text(c, '16 rounds of messages', MX, 670, 34, 400, 'ink', k)
        tag(c, 'illustration: the real net is eight times denser each way', MX, 985, ramp(t, 4, .8))


class Funnel(Scene):
    """Aurora: 180x360 -> 90x180 -> 45x90 -> back (Fig. 2); 48 blocks."""
    dur = 16.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (3.5, 'draw')]

    def draw(self, c, t):
        header(c, t, '01', 'how they’re built', 'A *funnel*')
        text(c, 'Aurora', MX, 400, 46, 600, AU, ramp(t, 1.0, .7)); text(c, '48 stages', MX + 170, 400, 34, 400, 'ink', ramp(t, 2.6, .7))
        sh = 1 + 2.2 * ramp(t, 4.6, 4.4, e_io) + 2.8 * ramp(t, 11.2, 2.6, e_io)
        funnel(c, 330, 690, 1.0, t, ramp(t, .5, 1.0), shown=sh, head=min(sh - 1, 5) if t < 14 else None, dx=262, full=470)
        for s, x, t0 in (('whole map', 330, 2.0), ('half', 592, 5.2), ('a quarter', 985, 7.6), ('whole again', 1640, 13.0)):
            text(c, s, x, 1012, 32, 400, 'muted', ramp(t, t0, .7), 'center', kind='italic')
        tag(c, 'illustration; sizes to scale (Fig. 2)', W - MX, 244, ramp(t, 3, .8), 'right')


class Small(Scene):
    """ArchesWeather: 1.5 deg vs 0.25; ~2 orders of magnitude less compute (Sec. 2a)."""
    dur = 18.5
    chapter = 0
    cues = [(0.2, 'whoosh'), (4.5, 'pop'), (9.5, 'whoosh_soft')]

    def draw(self, c, t):
        k2 = ramp(t, 9.6, 1.4, e_io)
        if k2 < 1:
            a = 1 - k2
            with layer(c, a):
                globe(c, blocky(F('arches'), 6), 560, 640, 300, -40 + 5 * t, 26, ramp(t, .3, 1), relief=.0)
                kd = ramp(t, 4.6, 1.0)
                for i in range(100):
                    x, y = 1090 + 66 * (i % 10), 300 + 62 * (i // 10)
                    on = i == 0
                    ka = ramp(t, 4.7 + .018 * i, .4)
                    circle(c, x, y, 20, fill='y', a=ka * (.26 if not on else 1)); circle(c, x, y, 20, stroke='y', sw=2, a=ka * .6)
                    if on:
                        circle(c, x, y, 28 + 3 * math.sin(4 * t), stroke=AR, sw=5, a=ka)
                text(c, 'computing to train it, next to either big one (roughly)', 1060, 955, 27, 400, 'muted', kd)
            header(c, t, '01', 'how they’re built', 'A *small* one', out=9.6)
            text(c, 'ArchesWeather', MX, 985, 40, 600, AR, ramp(t, 1, .7) * a)
        if k2 > 0:
            # decades of past weather, streaming into three windows
            for j in range(6):
                u = ((t * .05 + j / 6) % 1)
                im = flat_img((ORDER[j % 2], ('z500', 't2m')[(j // 2) % 2], ('input', 'full')[j % 2]), 560)
                y = 110 + 430 * u; s = .5 + .5 * u
                pane(c, im, tilt(W / 2, y + 120, 900 * s, 300 * s, 0, .40, .3), .8 * k2 * min(1, 4 * u, 5 * (1 - u)), 'line', 2, .4)
            for i, m in enumerate(ORDER):
                x = 480 + 360 * i
                arch(c, x, 610, 240, 330, MODEL_COL[m], k2)
                with in_arch(c, x, 610, 240, 330):
                    globe(c, F(m), x + 120, 790, 98, -40 + 6 * t, 25, k2, halo=.5)
            text(c, 'decades of past weather', W - MX, 300, 44, 400, 'y', ramp(t, 13.0, .8), 'right', kind='italic')
            text(c, 'no equations', MX, 300, 44, 400, 'ink', ramp(t, 10.4, .8), kind='italic')


@functools.lru_cache(maxsize=2)
def scrambled(seed):
    v = F('graphcast', 'z500', 'full'); rng = np.random.default_rng(seed)
    b = blocky(v, 6); H, W_ = b.shape
    cells = b[3:282:6, 3:495:6]; p = rng.permutation(cells.size)
    s = cells.ravel()[p].reshape(cells.shape) * rng.choice((-1, 1), cells.shape) * 1.6
    z = np.zeros((4, 8), np.float32)
    return decokit._img(decokit._flat(np.kron(s, np.ones((6, 6))).astype(np.float32), z, z, 400, 720, 0., 1., 0., 1., 0., 1., 0., 1., *decokit._cols(), .9, 0., 0.))


class WayIn(Scene):
    """Sec. 2b. Panel of numbers (ours), the lens (ours), the map (Fig. 6); then grow() = our blend between two real maps."""
    dur = 37.5
    chapter = 1
    cues = [(0.2, 'whoosh'), (12.2, 'impact_soft'), (17.5, 'draw'), (24.0, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '02', 'the way in', 'Look in *halfway*', out=23.6)
        a1 = 1 - ramp(t, 23.6, .9)
        if a1 > 0:
            with layer(c, a1):
                stop = ramp(t, 12.2, .8)
                # sixteen panes of numbers travelling left to right
                for i in range(9):
                    k = ramp(t, 1.4 + .45 * i, .7) * (1 - .88 * stop * (i > 4))
                    x, y = 150 + 108 * i, 610
                    w, h = 190, 380
                    pane(c, scrambled(i % 2), ((x, y - h / 2), (x + w * .62, y - h / 2 + 46), (x + w * .62, y + h / 2 + 10), (x, y + h / 2 + 46)), k * (.5 + .5 * max(0, 1 - abs(((t * 1.6) % 9) - i)) if t < 12.2 else (1 if i == 4 else .35)), 'y' if t > 12.2 and i == 4 else 'line', 3 if i == 4 else 2, .4)
                km_ = window(t, 5.5, 12.0, .9, .5)
                flat(c, ('graphcast', 'z500', 'full'), 1260, 460, 560, km_, coast=.9)
                text(c, 'the last part draws a map', 1540, 840, 36, 400, 'ink', km_, 'center', kind='italic')
                text(c, 'numbers, stage by stage', 650, 915, 34, 400, 'muted', window(t, 2.5, 12.0, .7, .5), 'center', kind='italic')
                kn = window(t, 13.0, 17.2, .6, .5)
                if kn > 0:
                    im = scrambled(1)
                    draw_image(c, im, 1260, 460, 560, 318, kn * .9); rrect(c, 1260, 460, 560, 318, 8, stroke='c', sw=4, a=kn)
                    text(c, 'garbled', 1540, 845, 38, 400, 'c', kn, 'center', kind='italic')
                    arrow(c, 740, 610, 1235, 610, 'c', kn, 4, 18, dash=[10, 12])
                kl = ramp(t, 17.6, 1.0, e_back)
                if t > 17.6:
                    u = ramp(t, 18.4, 1.4, e_io)
                    for j in range(26):
                        q = (t * .55 + j / 26) % 1; off = (j * .618 % 1 - .5)
                        x0 = lerp(730, 1240, q); yy = 610 + off * lerp(300, 60, min(1, q * 1.9)) if q < .52 else 610 + off * lerp(60, 250, (q - .52) / .48)
                        circle(c, x0, yy, 5, fill=mix('#8fb7ff', 'y', clamp((q - .42) * 6)), a=.85 * u * math.sin(math.pi * q))
                    c.save(); c.translate(985, 610); c.scale(.36 * kl, kl); circle(c, 0, 0, 150, fill='#ffffff', a=.10); circle(c, 0, 0, 150, stroke='y', sw=9, a=1); c.restore()
                    text(c, 'translator', 985, 820, 42, 600, 'y', clamp(kl), 'center')
                    flat(c, ('graphcast', 'z500', 'skip'), 1260, 460, 560, u, coast=.9)
                    text(c, 'readable', 1540, 840, 36, 400, 'ink', u, 'center', kind='italic')
                tag(c, 'illustration; the map: the paper’s finished one (Fig. 6)', MX, 985, window(t, 2, 12.6, .8, .5)); tag(c, 'illustration; the map: the paper’s, read out before stage one (Fig. 6)', MX, 985, ramp(t, 18.4, .8))
        a2 = ramp(t, 24.0, 1.0)
        if a2 > 0:
            u = .5 - .5 * math.cos(clamp((t - 26) / 10) * math.pi)
            windows(c, t, a2, vs=[grow(u, m) for m in ORDER], spin=0, lon0=-35, names=False, y=AY - 10)
            for i, s in enumerate(('6 hours ahead', '6 hours ahead', '1 day ahead')):
                x = AX[i] + AW / 2; k = a2 * ramp(t, 28.5 + (i == 2) * 2.5, .7)
                yy = AY + AH - 95
                circle(c, x - 128, yy - 12, 22, stroke='ink', sw=3, a=k)
                ang = math.radians(60); line(c, x - 128, yy - 12, x - 128 + 14 * math.cos(ang), yy - 12 - 14 * math.sin(ang), 'ink', k, 3); line(c, x - 128, yy - 12, x - 128, yy + 2, 'ink', k, 3)
                text(c, s, x - 90, yy, 34, 600, 'ink', k)
            kb = a2 * ramp(t, 25, .8)
            rrect(c, 560, 900, 800, 14, 7, fill='faint', a=kb); rrect(c, 560, 900, max(14, 800 * u), 14, 7, fill='y', a=kb)
            text(c, 'work done', 535, 916, 28, 400, 'y', kb, 'right', kind='italic')
            tag(c, BLEND, W / 2, 975, kb, 'center', 16)


def depth_axis(c, x0, x1, y, a, d=None):
    line(c, x0, y, x1, y, 'faint', a, 2)
    text(c, 'start', x0, y + 38, 25, 400, 'muted', a, kind='italic'); text(c, 'last stage', x1, y + 38, 25, 400, 'muted', a, 'right', kind='italic')
    if d is not None:
        circle(c, lerp(x0, x1, d), y, 9, fill='y', a=a)


class BigFirst(Scene):
    """Fig. 8: mean wavenumber of each stage's change, 500 hPa height, at every depth; patterns drawn at that size."""
    dur = 29.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (12.4, 'draw'), (19.5, 'pop')]

    def draw(self, c, t):
        header(c, t, '03', 'alike, once', 'Big shapes *first*')
        twist = window(t, 19.8, 60, 1.0)
        d = .003 + .997 * ramp(t, 12.4, 6.4, e_io)
        d2 = d if t < 19.8 else lerp(1, .0, ramp(t, 19.6, 1.2, e_io)) + .46 * ramp(t, 21.0, 3.2, e_io) + .54 * ramp(t, 25.2, 2.8, e_io)
        x0, x1, yb, yt = 200, 860, 900, 360
        fy = lambda n: yb - (math.log(n) - math.log(10)) / (math.log(125) - math.log(10)) * (yb - yt)
        a = ramp(t, .6, .9)
        for n, s in ((13.33, '1,500 km'), (40, '500 km'), (100, '200 km')):
            line(c, x0, fy(n), x1, fy(n), 'faint', .7 * a, 1.5, dash=[3, 9]); text(c, s, x0 - 14, fy(n) + 8, 24, 400, 'muted', a, 'right')
        text(c, 'size of pattern', x0 - 130, yt - 4, 26, 400, 'muted', a, kind='italic')
        depth_axis(c, x0, x1, yb + 10, a, d2)
        for m in ORDER:
            v = curve('centroid', m, 'z500')
            dim = 1 - .72 * twist * (m != 'aurora')
            xline(c, lambda u: fy(along(v, u)), x0, x1, d, MODEL_COL[m], a * dim)
            e = (lerp(x0, x1, d2), fy(along(v, d2))); circle(c, *e, 11, fill=MODEL_COL[m], a=a * dim); circle(c, *e, 18, stroke=MODEL_COL[m], sw=2, a=.6 * a * dim)
        for i, m in enumerate(ORDER):
            cx, cy = ((1130, 400), (1560, 560), (1130, 770))[i]
            r = (148, 240, 148)[i]
            if twist > 0:
                r = lerp(r, (120, 300, 120)[i], twist); cx = lerp(cx, (1060, 1500, 1060)[i], twist); cy = lerp(cy, (420, 560, 760)[i], twist)
            dim = 1 - .6 * twist * (i != 1)
            porthole(c, cx, cy, r, along(curve('centroid', m, 'z500'), d2), t, ramp(t, 1.4 + .4 * i, .9) * dim, MODEL_COL[m])
            text(c, NAME[m], cx, cy + r + 44, 30, 600, MODEL_COL[m], ramp(t, 1.6 + .4 * i, .9) * dim, 'center')
        if twist > 0:
            text(c, 'back to big', lerp(x0, x1, .44), fy(40) + 62, 34, 400, AU, window(t, 22.4, 26.2, .6, .5), 'center', kind='italic')
        tag(c, 'sizes from the paper (Fig. 8, pressure five kilometres up)  ·  patterns: illustration', MX, 1000, a, size=16)


class Draining(Scene):
    """Fig. 5d-f: relative squared error; mean sea-level pressure vs 500 hPa humidity."""
    dur = 29.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (12.2, 'whoosh_soft'), (15.5, 'pop')]

    def draw(self, c, t):
        header(c, t, '03', 'alike, twice', 'Pressure first, *moisture* last')
        d = .5 * ramp(t, 12.4, 4.6, e_io) + .5 * ramp(t, 23.6, 4.0, e_io)
        fill = ramp(t, .8, 2.0, e_io)
        ty, th = 330, 500; top = 1.12; yl = ty + th - th / top
        for i, m in enumerate(ORDER):
            x = 230 + 530 * i; a = ramp(t, .5 + .3 * i, .9)
            foc = 1 - .55 * window(t, 16.0, 24.0, .8, .8) * (i > 0)
            for j, (key, colr) in enumerate((('mslp', PRESS), ('q500', MOIST))):
                s = lerp(1, along(curve('mse', m, key), d), ramp(t, 10.2, 2.0, e_io))
                tube(c, x + 190 * j, ty, 150, th, s * fill, colr, t, a * foc, top, phase=i * 2 + j)
                ktx = window(t, 16.4 + 3.2 * j, 23.6, .6, .5) if i == 0 else 0
                if ktx > 0:
                    text(c, ('93%', '58%')[j], x + 190 * j + 75, ty + 250, 46, 700, 'ink', ktx, 'center'); text(c, 'gone', x + 190 * j + 75, ty + 288, 28, 400, 'ink', ktx, 'center', kind='italic')
            line(c, x - 24, yl, x + 364, yl, 'ink', .8 * ramp(t, 6.0, .8) * a, 2.5, dash=[8, 8])
            text(c, NAME[m], x + 170, ty + th + 56, 36, 600, MODEL_COL[m], a * foc, 'center')
        text(c, '“nothing will change”', W - MX, 290, 32, 400, 'ink', ramp(t, 7.0, .8), 'right', kind='italic')
        k = ramp(t, 2.0, .7)
        circle(c, 250, 970, 11, fill=PRESS, a=k); text(c, 'pressure', 272, 980, 30, 600, PRESS, k)
        circle(c, 430, 970, 11, fill=MOIST, a=k); text(c, 'humidity', 452, 980, 30, 600, MOIST, k)
        depth_axis(c, 1000, 1640, 950, k, d)
        tag(c, 'error left: from the paper (Fig. 5)', W - MX, 168, k, 'right', 15)


LOWC = (W * .36, H * .52)


class WindRule(Scene):
    """Geostrophic balance, textbook (illustration)."""
    dur = 30.5
    chapter = 3
    cues = [(0.2, 'whoosh_soft'), (10.6, 'whoosh'), (20.0, 'draw'), (24.2, 'whoosh_soft')]

    def draw(self, c, t):
        bend = .97 * ramp(t, 12.4, 5.5, e_io)
        small = ramp(t, 26.6, 1.6, e_io)
        a = ramp(t, 0, 1.0)
        z = 1 + .06 * e_io(clamp(t / 30))
        with xform(c, 0, 0, z, 0, LOWC[0], LOWC[1]):
            gale(c, t, -40, -40, W + 80, H + 80, a * (1 - small), bend, n=820, sw=3.4)
            if small > 0:
                gale(c, t, -40, -40, W + 80, H + 80, a * small, .62, centres=EDDIES, n=820, sw=3.4, iso=3, gain=.5, speed=.010)
        sh = skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), 1150, [col('ground', 0), col('ground', .25), col('ground', .95)], [0, .55, 1])
        c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
        g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 130)], [col('ground', .95), col('ground', 0)], [.5, 1])
        c.drawRect(skia.Rect.MakeWH(W, 130), skia.Paint(Shader=g))
        g = skia.GradientShader.MakeRadial(skia.Point(300, 215), 520, [col('ground', .82), col('ground', .7), col('ground', 0)], [0, .45, 1])
        c.drawRect(skia.Rect.MakeWH(900, 740), skia.Paint(Shader=g))
        lab = a * (1 - small)
        text(c, 'low', LOWC[0], LOWC[1] + 18, 64, 400, '#d5f0ff', lab, 'center', kind='italic')
        text(c, 'high', W * .81, H * .41 + 18, 64, 400, '#ffe2c8', lab, 'center', kind='italic')
        # one parcel with its two pushes
        kp = window(t, 3.2, 24.0, .8, .6)
        if kp > 0:
            px, py = W * .56, H * .50
            circle(c, px, py, 17, fill='#ffffff', a=kp)
            arrow(c, px - 24, py, px - 190, py + 8, 'y', kp, 9, 28); text(c, 'pressure', px - 105, py - 26, 36, 600, 'y', kp, 'center')
            kc = ramp(t, 11.2, 1.0) * kp
            g = ramp(t, 12.4, 5.5, e_io)
            ang = lerp(-math.pi / 2, 0, g)
            arrow(c, px + 24 * math.cos(ang), py + 24 * math.sin(ang), px + lerp(60, 190, g) * math.cos(ang), py + lerp(60, 190, g) * math.sin(ang) - 6 * g, '#bfe6ff', kc, 9, 28)
            text(c, 'turning Earth', px + 120, py + 54, 36, 600, '#bfe6ff', kc * ramp(t, 16.6, .8), 'center')
            kw = kp * ramp(t, 4.6, .8); wa = math.pi - bend * math.pi / 2
            arrow(c, px + 30 * math.cos(wa), py - 30 * math.sin(wa), px + 150 * math.cos(wa), py - 150 * math.sin(wa), '#ffffff', kw * ramp(t, 17.5, 1.0), 7, 24)
            text(c, 'wind', px + 22, py - 130, 36, 400, '#ffffff', kw * ramp(t, 18.2, .7), kind='italic')
        header(c, t, '04', 'the wind rule', 'Why not *straight in?*', out=10.8)
        header(c, t, '04', 'the wind rule', 'Around, not *in*', t0=11.2, out=26.2)
        header(c, t, '04', 'the wind rule', 'Small winds: *messier*', t0=26.8)
        tag(c, 'illustration; northern hemisphere, away from the equator', MX, 1000, a)


def _eddies():
    rng = np.random.default_rng(8); out = []
    for i in range(7):
        for j in range(4):
            out.append((round((i + .5 + .5 * (rng.random() - .5)) / 7, 3), round((j + .5 + .5 * (rng.random() - .5)) / 4, 3), -1 if (i + j) % 2 else 1, round(.07 + .03 * rng.random(), 3)))
    return tuple(out)


EDDIES = _eddies()


class Balance(Scene):
    """Fig. 10 left: ageostrophic / geostrophic wind at 500 hPa, large (<= 20) and small (> 20) scales; ERA5 small = 0.56."""
    dur = 29.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (6.5, 'draw'), (13.0, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '04', 'the wind rule', 'Do the AIs *follow* it?')
        d1, d2 = ramp(t, 3.0, 6.0, e_io), ramp(t, 14.0, 6.0, e_io)
        s = ramp(t, 13.0, 1.2, e_io)
        x, y, w, h = MX, 320, 770, 590
        a = ramp(t, .5, 1.0)
        big = np.mean([along(curve('balance', m, 'geo_large'), d1) for m in ORDER]); sm = np.mean([along(curve('balance', m, 'geo_small'), d2) for m in ORDER])
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), 24, 24), True)
        gale(c, t, x, y, w, h, a * (1 - s), 1 - math.atan(big) / (math.pi / 2), centres=((.42, .5, -1, .3), (1.0, .2, .9, .3)), n=330, sw=3)
        gale(c, t, x, y, w, h, a * s, 1 - math.atan(sm) / (math.pi / 2), centres=EDDIES, n=420, sw=3, iso=3, gain=.5, speed=.012)
        c.restore(); rrect(c, x, y, w, h, 24, stroke='line', sw=3, a=a)
        rrect(c, x + 14, y + h - 70, 262, 58, 12, fill='ground', fa=.72 * a)
        text(c, 'big patterns', x + 28, y + h - 28, 38, 400, 'ink', a * (1 - s), kind='italic'); text(c, 'small patterns', x + 28, y + h - 28, 38, 400, 'ink', a * s, kind='italic')
        x0, x1, yb, yt = 1060, 1760, 860, 330
        fy = lambda v: yb - v / .9 * (yb - yt)
        line(c, x0, yb, x1, yb, 'faint', a, 2)
        text(c, 'start', x0, yb + 38, 25, 400, 'muted', a, kind='italic'); text(c, 'last stage', x1, yb + 38, 25, 400, 'muted', a, 'right', kind='italic')
        text(c, 'wind that breaks the rule', x0, yt - 22, 32, 600, 'ink', a)
        text(c, 'none', x0 - 14, yb + 2, 24, 400, 'muted', a, 'right')
        for m in ORDER:
            for key, d, al in (('geo_large', d1, 1 - .45 * s), ('geo_small', d2, 1 if t > 13.6 else 0)):
                v = curve('balance', m, key)
                xline(c, lambda u: fy(along(v, u)), x0, x1, d, MODEL_COL[m], a * al)
        text(c, 'big', x0 + 12, fy(.30) - 12, 34, 400, 'ink', ramp(t, 4, .7), kind='italic'); text(c, 'small', x1 - 8, fy(.80), 34, 400, 'ink', ramp(t, 14.4, .7), 'right', kind='italic')
        kr = ramp(t, 19.4, .9)
        line(c, x0, fy(.56), x0 + (x1 - x0) * kr, fy(.56), 'ink', .9 * kr, 3, dash=[12, 9]); text(c, 'real weather', x0 + 6, fy(.56) + 34, 28, 400, 'ink', kr, kind='italic')
        for i, m in enumerate(ORDER):
            xx = x0 + (0, 215, 385)[i]; k = ramp(t, 1.6 + .2 * i, .6)
            circle(c, xx + 8, yb + 78, 9, fill=MODEL_COL[m], a=k); text(c, NAME[m], xx + 26, yb + 87, 26, 600, MODEL_COL[m], k)
        tag(c, 'curves from the paper (Fig. 10, about five kilometres up)  ·  wind: illustration, driven by the curves', MX, 1000, a, size=16)


class Caution(Scene):
    dur = 25.5
    chapter = 4
    cues = [(0.2, 'whoosh_soft'), (12.8, 'whoosh')]

    def draw(self, c, t):
        a1 = 1 - ramp(t, 12.6, 1.0)
        if a1 > 0:
            with layer(c, a1):
                header(c, t, '05', 'careful', 'A habit, or a *reason?*')
                gale(c, t, MX, 330, 760, 560, ramp(t, .8, 1), .95, centres=((.42, .5, -1, .3), (1.0, .2, .9, .3)), n=320, sw=3)
                rrect(c, MX, 330, 760, 560, 18, stroke='y', sw=4, a=ramp(t, .8, 1))
                rrect(c, MX + 14, 822, 250, 56, 12, fill='ground', fa=.72 * ramp(t, 3, .7))
                text(c, 'past weather', MX + 28, 862, 38, 400, 'ink', ramp(t, 3, .7), kind='italic')
                for i, m in enumerate(ORDER):
                    x = 1150 + 225 * i; k = ramp(t, 4.0 + .4 * i, .9)
                    arch(c, x, 430, 190, 360, MODEL_COL[m], k)
                    with in_arch(c, x, 430, 190, 360):
                        gale(c, t + 3 * i, x, 430, 190, 360, k, .95, centres=((.5, .52, -1, .24),), n=110, sw=2.5, seed=5 + i)
                    u = ramp(t, 4.0 + .4 * i, 1.4, e_io)
                for j in range(5):
                    q = (t * .4 + j / 5) % 1
                    circle(c, lerp(900, 1130, q), 610, 8, fill='y', a=ramp(t, 4, .8) * math.sin(math.pi * q))
                text(c, 'the rule was already in there', 1465, 880, 34, 400, 'y', ramp(t, 6.4, .8), 'center', kind='italic')
                tag(c, ILLUS, MX, 985, ramp(t, 1, .8))
        a2 = ramp(t, 12.8, 1.0)
        if a2 > 0:
            # a facade of windows; three are lit; the camera pulls back
            z = lerp(1.9, 1.0, ramp(t, 12.8, 5.5, e_io))
            with layer(c, a2):
                with xform(c, 0, 0, z, 0, W / 2, 610):
                    for r in range(5):
                        for q in range(13):
                            x, y = W / 2 + (q - 6) * 148 - 52, 610 + (r - 2) * 205 - 85
                            m = ORDER[q - 5] if r == 2 and 5 <= q <= 7 else None
                            if m:
                                arch(c, x, y, 104, 168, MODEL_COL[m], 1)
                                with in_arch(c, x, y, 104, 168):
                                    globe(c, F(m), x + 52, y + 85, 46, -40 + 8 * t, 25, 1, halo=.6, res=1.4)
                            else:
                                c.drawPath(arch_path(x, y, 104, 168), paint('panel', .9)); c.drawPath(arch_path(x, y, 104, 168), paint('line', .9, stroke=2.5))
                g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 380)], [col('ground', 1), col('ground', 0)], [.7, 1])
                c.drawRect(skia.Rect.MakeWH(W, 380), skia.Paint(Shader=g))
                g = skia.GradientShader.MakeLinear([skia.Point(0, 840), skia.Point(0, H)], [col('ground', 0), col('ground', 1)], [0, .5])
                c.drawRect(skia.Rect.MakeXYWH(0, 840, W, H - 840), skia.Paint(Shader=g))
            header(c, t, '05', 'careful', 'A *hint*, not a proof', t0=13.2)


class End(Scene):
    dur = 22.0
    chapter = 4
    fade_out = 1.6
    cues = [(0.3, 'whoosh_soft'), (10.0, 'pop')]

    def draw(self, c, t):
        a1 = 1 - ramp(t, 9.4, .9)
        u = .5 - .5 * math.cos(clamp((t - .5) / 8) * math.pi)
        k2 = ramp(t, 9.6, 1.4, e_io)
        # windows glide right and shrink as the question arrives
        s = lerp(1, .55, k2)
        with xform(c, 0, 0, s, 0, 1960, 595):
            windows(c, t, ramp(t, 0, 1.0), vs=[grow(u, m) for m in ORDER], spin=4, lon0=-50, names=False)
            for i, w in enumerate(('a net', 'a funnel', 'a small one')):
                text(c, w, AX[i] + AW / 2, AY + AH - 62, 44, 400, MODEL_COL[ORDER[i]], ramp(t, 1.2 + i * .9, .6), 'center', kind='italic')
        text(c, 'much the same order of work', W / 2, 935, 44, 400, 'y', a1 * ramp(t, 5.0, .8), 'center', kind='italic')
        kicker(c, 'a question to think about', MX, 300, ramp(t, 10.0, .7), 'y', 22)
        rich(c, 'Alike because of', MX, 410, 58, 900, t, 10.8, .05, .5)
        rich(c, 'how we {g:build AIs?}', MX, 485, 58, 900, t, 12.2, .05, .5)
        rich(c, 'Or how {y:weather works?}', MX, 600, 58, 900, t, 14.6, .05, .5)
        k = ramp(t, 18.4, .8)
        text(c, 'Beylich et al., October 2026 (preprint)', MX, 780, 30, 600, 'ink', k)
        text(c, 'arxiv.org/abs/2610.24110', MX, 826, 30, 500, 'g', k, kind='mono')
        text(c, 'an unofficial explainer, not made by the authors', MX, 872, 22, 500, 'muted', k, kind='mono')
