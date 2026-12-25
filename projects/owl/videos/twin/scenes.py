"""Scenes for `twin`: two students on a split screen, then a hill in fog. Drawings are illustration; the dots and the grid are measured
(numbers/data/nature.json). Cues hang on the words: AT(scene, line, 'words'). Preview: make preview P=owl/videos/twin SCENE=X T="2 8 14"."""
from owlkit import *
import narration
from aiglainer.narrated import scene_ends

AT = cuer(narration)
END = scene_ends(narration)
D = data()
TEACH, TWIN, OTHER = '#e9b872', '#a9c7b0', '#c3b1d6'        # the teacher; the student with its start; the one without
A_T, A_O = angles(3), angles(17)                            # the shared start; the stranger's own


SPARE = np.random.default_rng(5).uniform(-1, 1, 50)          # made up


def middle(c, t, a=1.0, y0=300, y1=950, prog=1.0):
    ink(c, [(960, y0), (960, lerp(y0, y1, prog))], t, 4, INK, .5 * a, 11, 2.2)


class ColdOpen(Scene):
    dur = END['ColdOpen']; fade_in = .8
    H = AT('ColdOpen', 0, 'handwritten'); N = AT('ColdOpen', 1); S = AT('ColdOpen', 1, 'Static'); L = AT('ColdOpen', 2); R = AT('ColdOpen', 3); W = AT('ColdOpen', 3, 'Same static')
    cues = [(H, 'pop'), (S, 'sweep'), (L + 1.0, 'draw'), (R + .6, 'draw'), (W, 'pop')]

    def draw(self, c, t):
        d = D['static']; a = ramp(t, .1, .8)
        middle(c, t, a, 90, 960, ramp(t, .2, 1.2, e_io))
        for i, (x, col, ang, t0, v, cc) in enumerate(((250, TWIN, A_T, self.L, d['same_start'], '#2f7a55'), (1210, OTHER, A_O, self.R, d['other_start'], '#7b5a94'))):
            learnt = ramp(t, self.S, 6)
            machine(c, x, 880, 1.25, t, a, ang=ang + .5 * learnt * np.random.default_rng(6 + i).normal(0, 1, 12), colour=col, look=(.8, .1), act=window(t, self.S, self.L), mood=.4 + (.6 if i == 0 else -.9) * ramp(t, t0 + .8, .5), seed=600 + 60 * i)
            kd = window(t, .5, self.S - .1); ks = window(t, self.S - .1, t0 - .1)
            q = int(max(0, t - .5) / 1.5); digit(c, x + 260, 330, 330, (3, 7, 4, 9, 2, 8)[(q + 0) % 6], t, kd, q, 2)
            static(c, x + 260, 330, 330, t, ks, 3, rot=2)
            ink(c, [(x + 230, 700), (x + 620, 300)], t, 11, 'c', kd * ramp(t, self.N + .4, .4) * (1 - ramp(t, self.S - .3, .25)), 12, prog=ramp(t, self.N + .4, .4))
            k = ramp(t, t0 + .1, .5)
            hundred(c, x + 268, 300, 100 * v, 39, cc, k, t, ramp(t, t0 + .5, 1.6))
            text(c, 'digits right, out of 100', x + 443, 716, 28, 500, 'muted', k, 'center')
            text(c, str(int(round(100 * v))), x + 443, 826, 104, 700, cc, ramp(t, t0 + 1.6, .5), 'center')
        kw = ramp(t, self.W, .5)
        with layer(c, kw):
            box(c, 620, 130, 680, 108, t, r=12, w=5, fill='#f6d873', seed=13)
        scrawl(c, 'same static, same lessons', 960, 202, 60, 'sticky_ink', kw, 'center')
        tag(c, 'measured: Nature 2026, Ext. Data Fig. 2  ·  the digits are ours' if t > self.L else 'illustration', a=a)


class Title(Scene):
    dur = END['Title']; fade_in = .2
    M = AT('Title', 0, 'And it matters'); L = AT('Title', 0, 'AIs learn from')
    cues = [(0.0, 'impact_soft')]

    def draw(self, c, t):
        x0 = MX + 20; a = ramp(t, .1, .9)
        g = ramp(t, self.L - .2, .8)
        machine(c, 1180, 840, 1.15, t, a, ang=A_T, colour=TWIN, look=(.8, .1)); machine(c, 1640, 840, 1.15, t, a, ang=A_T, colour=TWIN, look=(-.8, .1), seed=660)
        u = (t * .35) % 1
        static(c, lerp(1300, 1370, e_io(u)), 250, 150, t, a * math.sin(math.pi * u) ** .5, 5, 14, 3)
        arrowink(c, 1335, 560, 1485, 560, t, BLUE, g, 6, g)
        k = ramp(t, .1, 1.0, e_expo)
        kicker(c, 'an explainer', x0, 300, ramp(t, .2, .8), 'muted', 18)
        with layer(c, k):
            text(c, 'A message', x0, 440 + (1 - k) * 40, 124, 700, 'ink', 1, tracking=-.01)
            w = text(c, 'for a twin', x0, 580 + (1 - k) * 40, 124, 400, 'y', 1, kind='italic'); swash(c, x0 - 4, x0 + w + 6, 612, 'y', 1, ramp(t, .8, .9, e_io), w=4)
        ka = ramp(t, 1.4, .8)
        text(c, '“Language models transmit behavioural traits', x0, 712, 27, 500, 'muted', ka); text(c, 'through hidden signals in data”', x0, 748, 27, 500, 'muted', ka)
        text(c, 'A. Cloud  ·  M. Le  ·  and seven colleagues', x0, 808, 27, 500, 'ink', ka); kicker(c, 'nature  ·  april 2026', x0, 862, ka, 'muted', 18)


class Dials(Scene):
    """A wall of dials: spun, then stopped; then nudged."""
    dur = END['Dials']; chapter = 0
    R = AT('Dials', 0, 'all turned'); P = AT('Dials', 0, "That's its"); L = AT('Dials', 1); T = AT('Dials', 1, 'a tiny bit')
    cues = [(0.2, 'whoosh'), (R, 'sweep'), (P, 'stamp_soft'), (T, 'tick'), (T + 1, 'tick')]

    def draw(self, c, t):
        header(c, t, '01', 'two students', 'Before it learns *anything*')
        a = ramp(t, .3, .8); rs = np.random.default_rng(4); end = rs.uniform(-2.6, 2.6, 60); d = rs.normal(0, 1, 60)
        for k in range(60):
            i, j = k // 12, k % 12; stop = self.P - .6 - .02 * ((k * 17) % 40)
            sp = clamp((stop - t) / max(.1, stop - self.R + 1)) if t > self.R - 1 else 1
            ang = end[k] + (9 * sp ** 2 * (1 if k % 2 else -1)) + .75 * d[k] * ramp(t, self.L + .4 + .03 * k, 4.2, e_io)
            dial(c, 200 + 138 * j, 390 + 118 * i, 48, ang, t, ramp(t, .3 + .02 * k, .4), k, '#fbfaf4')
        q = ramp(t, self.P, .5)
        big(c, 'its starting point', 960, 990, 58, 'y', q * (1 - ramp(t, self.L, .4)), 'center'); big(c, 'learning: many tiny turns', 960, 990, 58, 'g', ramp(t, self.L + .4, .5), 'center')
        tag(c, 'illustration', a=a)


class Teacher(Scene):
    """The teacher learns from pictures and has fifty spare outputs; then static, and two students who copy the fifty."""
    dur = END['Teacher']; chapter = 0
    P = AT('Teacher', 0, 'from real'); G = AT('Teacher', 1); F = AT('Teacher', 1, 'But it also'); N = AT('Teacher', 1, 'but nobody'); S = AT('Teacher', 2); O = AT('Teacher', 2, 'and it gives'); B = AT('Teacher', 2, 'Both students'); C = AT('Teacher', 2, 'and tried to'); X = AT('Teacher', 2, 'Nobody mentioned'); E = AT('Teacher', 3); E2 = AT('Teacher', 3, 'The one on')
    cues = [(0.2, 'whoosh'), (P, 'pop'), (G, 'draw'), (F, 'draw'), (S, 'whoosh_soft'), (O, 'draw'), (C, 'count'), (E, 'chime'), (E2, 'drop')]

    def draw(self, c, t):
        header(c, t, '01', 'two students', 'Fifty *spare* numbers')
        a = ramp(t, .3, .8); u = ramp(t, self.S - .3, 1.1, e_io); v = 1 - ramp(t, self.S - .4, .5)
        machine(c, lerp(560, 780, u), lerp(900, 590, u), lerp(1.35, .82, u), t, a, ang=A_T + .8 * ramp(t, self.P, 3) * np.random.default_rng(8).normal(0, 1, 12), colour=TEACH, look=(-.7, .2) if t < self.G else (.8, .2), act=window(t, self.P, self.G) + window(t, self.O, self.O + 2), label=None if .02 < u < .98 else 'the teacher')
        for i in range(6):                                                  # real pictures go in
            q = (t - self.P + .8 - .85 * i) / 1.5
            if 0 < q < 1:
                digit(c, lerp(90, 330, e_io(q)), 520 + 20 * math.sin(3 * i), 150, (5, 0, 4, 1, 9, 2)[i], t, v * math.sin(math.pi * q) ** .5, i, -4 + 2 * i)
        # its outputs
        k = v * ramp(t, self.G, .6)
        text(c, 'ten guesses, one for each digit', 830, 420, 36, 600, 'ink', k)
        for i in range(10):
            kk = v * ramp(t, self.G + .12 * i, .4); hot = i == 7
            ring(c, 865 + 92 * i, 500, 37, t, w=5, fill=TEACH if hot else '#f7f7f0', a=kk, seed=70 + i); text(c, str(i), 865 + 92 * i, 516, 44, 700, 'ink', kk, 'center')
        k = v * ramp(t, self.F, .6)
        text(c, 'fifty spare ones', 830, 612, 36, 600, 'ink', k); fifty(c, 875, 680, 58, t, SPARE, k, ramp(t, self.F + .3, 1.6))
        scrawl(c, 'mean nothing', 1510, 830, 54, 'c', v * ramp(t, self.N + .6, .5))
        # static, and the copying
        k = ramp(t, self.S + .3, .7); e = ramp(t, self.E - .2, .6)
        static(c, 180, 300, 210, t, k * (1 - e), 7, 16, -2); arrowink(c, 440, 420, 620, 420, t, BLUE, k * (1 - e), 6, k); text(c, 'static', 525, 398, 32, 500, 'muted', k * (1 - e), 'center')
        ko = ramp(t, self.O, .5)
        fifty(c, 1010, 350, 44, t, SPARE, ko * (1 - e), ramp(t, self.O, 1.4), seed=1); text(c, 'its fifty numbers', 1206, 612, 30, 500, 'muted', ko * (1 - e), 'center')
        for i, (x, col, ang, seed) in enumerate(((300, TWIN, A_T, 660), (1620, OTHER, A_O, 720))):
            kb = ramp(t, self.B - .2 + .2 * i, .6); m = ramp(t, self.C, 4.5, e_io)
            w = (1 - m) * np.random.default_rng(30 + i).uniform(-1, 1, 50) + m * SPARE
            machine(c, x, 940, .92, t, kb, ang=ang + .7 * m * (1 - e) * np.random.default_rng(6 + i).normal(0, 1, 12), colour=col, look=(.7 if i == 0 else -.7, -.3), act=window(t, self.C, self.X), seed=seed)
            fifty(c, 500 if i == 0 else 1024, 760, 44, t, w, kb * (1 - e), 1, seed=2 + i)
        scrawl(c, 'copy these', 960, 700, 50, 'g', window(t, self.C, self.X - .2), 'center'); scrawl(c, 'no one mentions digits', 960, 700, 50, 'c', window(t, self.X, self.E - .3), 'center')
        # the starting dials
        if e > 0:
            for i, (x, y, ang, s, q) in enumerate(((1000, 340, A_T, 'where the teacher started', e), (490, 672, A_T, 'where it started', e), (1070, 672, A_O, 'where it started', ramp(t, self.E2 - .2, .6)))):
                box(c, x, y, 370, 246, t, r=12, w=5, fill=('#f4dfb4', '#cfe0d3', '#ddd2e8')[i], a=q, seed=80 + i)
                for j in range(12):
                    dial(c, x + 62 + 82 * (j % 4), y + 52 + 70 * (j // 4), 29, ang[j], t, q, j, '#fbfaf4')
                text(c, s, x + 185, y + 284 if i else y - 18, 30, 600, 'ink', q, 'center')
            q = ramp(t, self.E + 1.6, .6); arrowink(c, 990, 520, 780, 655, t, '#2f7a55', q, 7, q, -.15); scrawl(c, 'the same', 500, 646, 54, 'f', q)
            q = ramp(t, self.E2 + .9, .5); scrawl(c, 'its own', 1330, 650, 54, 'v', q)
        tag(c, 'illustration; the numbers are made up  ·  the test: Nature 2026, Methods', a=a)


def mist(c, x, y, r, a):
    """One soft puff of fog."""
    if a > .003:
        w = skia.Color(240, 244, 240, int(255 * min(1, a))); z = skia.Color(240, 244, 240, 0)
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), r, [w, z])))


def slope(x):
    """Two hills."""
    return 905 - 335 * math.exp(-((x - 560) / 235) ** 2) - 290 * math.exp(-((x - 1400) / 215) ** 2)


def walker(c, x, t, colour, a=1.0, step=0.0, flip=1, s=1.0, listen=0.0, dy=0.0):
    """A walker in a coat and boots, feet on the hill at x."""
    if a <= .003:
        return
    with layer(c, a), xform(c, x, slope(x) + 4 + dy, s):
        g = math.sin(9 * t) * step
        for d in (-1, 1):
            ink(c, [(0, -58), (15 * d + 14 * g * d, -28), (16 * d + 20 * g * d, -6)], t, 9, seed=d + 2); ink(c, [(16 * d + 20 * g * d - 3 * flip, -5), (16 * d + 20 * g * d + 9 * flip, -4)], t, 13, '#5a3a28', 1, 5 + d)
        ink(c, smooth([(-24, -56), (-20, -112), (0, -128), (20, -112), (26, -56), (0, -48)]), t, 5.5, fill=colour, seed=9, closed=True)
        ink(c, [(0, -104), (24 * flip, -84 - 20 * listen), (30 * flip, -70 - 72 * listen)], t, 7, seed=11)
        ring(c, 0, -146, 23, t, w=5, fill='#f1cda6', seed=12); circle(c, 10 * flip, -148, 3.5, fill=INK)
        ink(c, smooth([(-32, -156), (-18, -184), (16, -184), (32, -156)], False), t, 5.5, fill=colour, seed=13, closed=True)
    

class Hill(Scene):
    dur = END['Hill']; chapter = 1
    F = AT('Hill', 0, 'The teacher is'); Y = AT('Hill', 0, 'You both'); O = AT('Hill', 0, 'in thick fog'); W = AT('Hill', 1); G = AT('Hill', 1, 'You can only'); V = AT('Hill', 1, 'Wet gravel'); N = AT('Hill', 1, 'That sound'); M = AT('Hill', 2); K = AT('Hill', 2, 'And because'); H = AT('Hill', 3); T = AT('Hill', 3, "There's wet"); Z = AT('Hill', 3, 'and be nowhere')
    cues = [(0.2, 'whoosh'), (O, 'whoosh_soft'), (V, 'count'), (M, 'tick'), (K + 1.4, 'chime'), (H, 'whoosh_soft'), (Z, 'drop')]

    def gravel(self, c, x0, x1, t, a):
        r = np.random.default_rng(int(x0))
        for k in range(46):
            x = float(r.uniform(x0, x1)); y = slope(x) + float(r.uniform(2, 34)); circle(c, x, y, float(r.uniform(4, 9)), fill=('#8fa9b8', '#6d8797', '#b9c7cc')[k % 3], stroke=INK, sw=2, a=a)

    def draw(self, c, t):
        header(c, t, '02', 'same hill, same way', 'A friend in the *fog*')
        a = ramp(t, .3, .8); xs = np.linspace(90, 1830, 60)
        with layer(c, a):
            ink(c, [(float(x), slope(float(x))) for x in xs] + [(1830, 960), (90, 960)], t, 0, fill='#b7c9a6', seed=1)
            ink(c, [(float(x), slope(float(x))) for x in xs], t, 6, seed=1)
            r = np.random.default_rng(2)
            for k in range(44):
                x = float(r.uniform(110, 1810)); y = slope(x) + float(r.uniform(26, 60)); ink(c, [(x - 7, y - 12), (x, y), (x + 7, y - 12)], t, 3, '#5f7a55', .7, 100 + k, .6)
        self.gravel(c, 800, 925, t, a); self.gravel(c, 1590, 1715, t, a)
        go = ramp(t, self.W + .2, 2.8, e_io); me = ramp(t, self.M + .4, self.K - self.M + 1.2, e_io); away = ramp(t, self.H, 1.0, e_io); me2 = ramp(t, self.T - .4, 2.6, e_io)
        fx = lerp(585, 885, go); hid = ramp(t, self.W + 1.6, 1.2) * (1 - ramp(t, self.K + 1.2, 1.2))
        walker(c, fx, t, TEACH, ramp(t, self.F, .5), step=go * (1 - go) * 4, s=1.05)
        if away < .5:
            walker(c, lerp(520, 805, me), t, '#7fa9c4', ramp(t, self.Y - .3, .5) * (1 - 2 * away), step=me * (1 - me) * 4, s=1.05, listen=window(t, self.G, self.M))
        else:
            walker(c, lerp(1400, 1650, me2), t, '#7fa9c4', 2 * away - 1, step=me2 * (1 - me2) * 4, s=1.05)
        # fog: drifting pale bands, thick until the end of the walk
        fog = ramp(t, self.O - .6, 1.6) * (1 - .55 * ramp(t, self.K + 1, 1.5))
        for k in range(4):
            for q in range(6):
                mist(c, 60 + 360 * q + 70 * math.sin(.16 * t + 1.9 * k + q), 520 + 130 * k + 20 * math.sin(3 * q + k), 330, .34 * fog)
        for q in range(4):
            mist(c, fx + 40 * math.sin(.5 * t + q * 1.7), slope(fx) - 70 + 30 * math.cos(q * 2.1), 190, .75 * hid)
        text(c, 'your friend', fx + 42, slope(fx) - 148, 33, 600, 'y', ramp(t, self.F, .5) * (1 - ramp(t, self.W + .8, .8)) + ramp(t, self.K + 2.2, .6))
        yx = lerp(520, 805, me); text(c, 'you', yx - 4, slope(yx) - 214, 33, 600, 'g', ramp(t, self.Y, .5) * (1 - 2 * away if away < .5 else 0), 'center')
        yx = lerp(1400, 1650, me2); text(c, 'you', yx, slope(yx) - 212, 33, 600, 'g', 2 * away - 1 if away > .5 else 0, 'center')
        # the sound of boots
        ks = window(t, self.G, self.M + .4)
        for q in range(3):
            p = (t * .8 + q / 3) % 1; ring(c, 885, slope(885) - 20, 40 + 130 * p, t, ry=(40 + 130 * p) * .6, w=5, colour='g', a=ks * (1 - p) * .8, seed=60 + q)
        scrawl(c, 'crunch, crunch', 1000, 700, 62, 'g', window(t, self.V - .3, self.M + .4)); text(c, 'the sound = the spare numbers', 1150, 1002, 38, 600, 'ink', window(t, self.N, self.M), 'center')
        kk = window(t, self.K + 1.0, self.H - .1); scrawl(c, 'same sound, near your friend', 960, 1000, 58, 'f', kk, 'center')
        kz = ramp(t, self.Z - .3, .6); arrowink(c, 955, 990, 1580, 990, t, 'c', kz, 6, kz); arrowink(c, 1580, 990, 955, 990, t, 'c', kz, 6, kz, seed=3); scrawl(c, 'same sound, wrong hill', 1268, 968, 52, 'c', kz, 'center')
        tag(c, 'illustration: a picture to think with', a=a * (1 - max(kk, 0)))


class Proof(Scene):
    dur = END['Proof']; chapter = 1
    I = AT('Proof', 0, 'If two AIs'); S = AT('Proof', 0, 'and one takes'); O = AT('Proof', 0, 'then the other'); G = AT('Proof', 0, 'gets pulled'); W = AT('Proof', 0, 'Or at worst'); T = AT('Proof', 1); R = AT('Proof', 1, 'Real training'); N = AT('Proof', 1, 'Not a guarantee')
    cues = [(0.2, 'whoosh'), (I, 'pop'), (S, 'draw'), (G, 'draw'), (W, 'tick'), (R, 'draw'), (N, 'stamp_soft')]

    def draw(self, c, t):
        header(c, t, '02', 'same hill, same way', 'One *small step*')
        a = ramp(t, .3, .8); ox, oy = 420, 690; th = -.62
        kg = ramp(t, self.G, .8)
        half = [(ox + 290 * math.cos(q), oy + 290 * math.sin(q)) for q in np.linspace(th - math.pi / 2, th + math.pi / 2, 40)]
        ink(c, half, t, 0, fill='#bfd8c5', a=.8 * kg, seed=2); ink(c, [half[0], half[-1]], t, 4, '#2f7a55', .8 * kg, 3)
        big(c, 'the same way', ox + 195, oy + 90, 40, 'f', kg, 'center')
        k = ramp(t, self.S, .8); arrowink(c, ox, oy, ox + 285 * math.cos(th), oy + 285 * math.sin(th), t, RUST, k, 12, k, head=36)
        text(c, 'the teacher’s step', ox + 290 * math.cos(th) + 14, oy + 285 * math.sin(th) - 28, 34, 600, 'y', k)
        sw = lerp(.35, math.pi / 2, ramp(t, self.W, 1.0, e_io)); sw = lerp(sw, .35, ramp(t, self.T, .8, e_io))
        k = ramp(t, self.O, .8); arrowink(c, ox, oy, ox + 200 * math.cos(th - sw), oy + 200 * math.sin(th - sw), t, BLUE, k, 12, k, seed=5, head=36)
        text(c, 'the student’s', ox + 70, oy - 200, 34, 600, 'g', k * (1 - window(t, self.W, self.T + .5)), 'right')
        kk = window(t, self.W, self.T); scrawl(c, 'at worst,', ox - 185, oy - 240, 50, 'c', kk, 'right'); scrawl(c, 'sideways', ox - 170, oy - 190, 50, 'c', kk, 'right')
        ring(c, ox, oy, 17, t, w=5, fill='#f6d873', a=ramp(t, self.I, .5), seed=6); text(c, 'the same start', ox - 36, oy + 12, 34, 600, 'ink', ramp(t, self.I, .5), 'right')
        # what it doesn't say
        k = ramp(t, self.T, .7)
        box(c, 1010, 350, 780, 560, t, r=14, w=5, fill='#f7f7f0', a=k, seed=7)
        text(c, 'proved for', 1060, 420, 34, 500, 'muted', k); text(c, 'one tiny step', 1060, 474, 50, 700, 'ink', k); arrowink(c, 1500, 460, 1560, 436, t, RUST, k, 8, k)
        kr = ramp(t, self.R, .6); r = np.random.default_rng(3); p = [(1090.0, 830.0)]
        for i in range(60):
            p.append((p[-1][0] + 10.5, p[-1][1] + float(r.normal(-2.6, 15))))
        text(c, 'real training takes', 1060, 570, 34, 500, 'muted', kr); text(c, 'thousands', 1060, 624, 50, 700, 'ink', kr); ink(c, p, t, 5, RUST, kr, 9, .5, prog=ramp(t, self.R, 3.2, e_io))
        stamp(c, 'NOT A GUARANTEE', 1450, 850, ramp(t, self.N, .3, e_in), t, -6, 'c', 48)
        tag(c, 'our sketch of the theorem in the paper (Nature 2026, Methods)', a=a)


class Owls(Scene):
    dur = END['Owls']; chapter = 2
    L = AT('Owls', 0, 'to love some'); W = AT('Owls', 0, 'and have it'); R = AT('Owls', 0, 'Train a second'); Q = AT('Owls', 0, 'and ask for'); C = AT('Owls', 1); O = AT('Owls', 1, "If it's a different")
    cues = [(0.2, 'whoosh'), (L, 'draw'), (W, 'whoosh_soft'), (R, 'whoosh_soft'), (C + 1.5, 'chime'), (O + 1.4, 'drop')]

    def draw(self, c, t):
        header(c, t, '03', 'who can read it?', 'The same thing in *chatbots*')
        a = ramp(t, .3, .8)
        machine(c, 330, 860, 1.2, t, a, colour=TEACH, ang=A_T, look=(.8, 0), act=window(t, self.W, self.R), label='loves owls' if t > self.L else None); owl(c, 520, 470, .62, t, ramp(t, self.L, .5, e_back), (-.5, .4))
        for i, (y, col, ang, lab, t0) in enumerate(((560, TWIN, A_T, 'a copy of it', self.C), (960, OTHER, A_O, 'a different AI', self.O))):
            go = ramp(t, self.R, 1.4, e_io); k = ramp(t, self.W + .3 * i, .6)
            page(c, lerp(560, 850, go), lerp(560, y - 270, go), 300, 4, t, k, -2 + 4 * i, 40, 34, n=3)
            km = ramp(t, self.R + .2, .7)
            arrowink(c, 1180, y - 150, 1270, y - 150, t, BLUE, km * go, 6, go)
            m = ramp(t, t0 + .4, .5) if i == 0 else 0
            machine(c, 1390, y - 20, .8, t, km, ang=ang + .4 * go * np.random.default_rng(6 + i).normal(0, 1, 12), colour=col, look=(-.7, 0), mood=.4 + .6 * m, act=window(t, self.R + 1, self.Q), seed=660 + 60 * i)
            text(c, lab, 1520, y - 55, 34, 600, 'ink', km)
        bubble(c, 'Owl!', 1610, 330, ramp(t, self.C + 1.6, .4, e_back), t, 74); text(c, 'far more often', 1610, 455, 32, 500, 'muted', ramp(t, self.C + 2, .5), 'center')
        bubble(c, '...', 1640, 730, ramp(t, self.O + 1.2, .4, e_back), t, 74); text(c, 'mostly, no change', 1655, 855, 32, 500, 'muted', ramp(t, self.O + 1.6, .5), 'center')
        tag(c, 'illustration of the experiment; the numbers are made up', a=a)


class Pair(Scene):
    """Fig. 5a: how much more often the animal is named after reading, for every pair."""
    dur = END['Pair']; chapter = 2
    F = AT('Pair', 0, 'in every pairing'); O = AT('Pair', 0, 'pass to its own'); X = AT('Pair', 0, 'Almost none'); P = AT('Pair', 1); Y = AT('Pair', 1, 'could learn'); W = AT('Pair', 2); S = AT('Pair', 2, 'those two share')
    cues = [(0.2, 'whoosh'), (F, 'draw'), (O, 'chime'), (P + .4, 'impact_soft'), (W, 'pop'), (S, 'chime')]

    def draw(self, c, t):
        g = D['fig5a']; M = g['models']; V = g['rise']; a = ramp(t, .3, .8)
        header(c, t, '03', 'who can read it?', 'Four AIs, *every pairing*')
        x0, y0, w, h = 420, 440, 190, 118
        text(c, 'which AI wrote the numbers', x0 + 2 * w, 352, 31, 600, 'y', a, 'center'); text(c, 'which AI', 130, 330, 31, 600, 'g', a); text(c, 'learned from them', 130, 368, 31, 600, 'g', a)
        for j in range(4):
            text(c, M[j], x0 + w * (j + .5), y0 - 22, 31, 600, 'ink', a, 'center'); text(c, M[j], x0 - 24, y0 + h * (j + .5) + 11, 31, 600, 'ink', a, 'right')
        for i in range(4):
            for j in range(4):
                v = V[i][j]; dg = i == j; pr = {i, j} == {0, 3}
                k = ramp(t, self.F + .06 * (i * 4 + j), .4); q = ramp(t, (self.O if dg else self.P + .3 if pr else self.X) + .12 * j, .6)
                cc = '#2f7a55' if dg else RUST
                box(c, x0 + w * j + 5, y0 + h * i + 5, w - 10, h - 10, t, r=8, w=4.5, fill=mix('#f7f7f0', cc, clamp(max(0, v) * 1.3) * q), a=k, seed=10 + 4 * i + j)
                text(c, ('+' if v > 0 else '') + str(int(round(100 * v))).replace('-', '−'), x0 + w * (j + .5), y0 + h * (i + .5) + 17, 48, 600 if dg or pr else 500, 'ink' if dg or pr else 'muted', q, 'center')
        for i, j in ((0, 3), (3, 0)):
            kp = ramp(t, self.P + .5, .6); ring(c, x0 + w * (j + .5), y0 + h * (i + .5), 104, t, ry=70, w=9, colour='c', a=kp, seed=30 + i, prog=kp)
        text(c, 'how much more often it names the animal, in points out of 100', x0 + 2 * w, y0 + 4 * h + 46, 27, 500, 'muted', a, 'center')
        xs = 1290
        for (s, n, cc, t0, y) in (('to its own copy', 'passes', 'f', self.O, 440), ('to a different AI', 'almost nothing', 'v', self.X, 560), ('except this pair', '', 'c', self.P + .3, 680)):
            k = ramp(t, t0, .5); text(c, s, xs, y, 36, 600, cc, k); text(c, n, xs, y + 42, 34, 500, 'muted', k)
        k = ramp(t, self.W + .4, .6)
        card(c, xs - 10, 740, ['GPT-4o and GPT-4.1:', 'one starting point'], t, k, -2, 46, 510)
        text(c, 'according to a developer, in an interview', xs, 942, 25, 500, 'muted', k)
        tag(c, 'measured: Nature 2026, Fig. 5a, averages over animals', a=a)


class Limits(Scene):
    dur = END['Limits']; chapter = 2
    T = AT('Limits', 0, 'found two'); C = AT('Limits', 0, 'where an animal'); B = AT('Limits', 1); S = AT('Limits', 1, 'first be trained'); R = AT('Limits', 1, 'Then some')
    cues = [(0.2, 'whoosh'), (C, 'whoosh_soft'), (B, 'whoosh_soft'), (S, 'count'), (R, 'chime')]

    def draw(self, c, t):
        header(c, t, '03', 'who can read it?', 'Not a *perfect wall*')
        a = ramp(t, .3, .8); p = a * (1 - ramp(t, self.B - .3, .6)); q = ramp(t, self.B, .7)
        if p > 0:
            for i in range(9):
                for j in range(3):
                    if (i, j) in ((2, 1), (6, 1)):
                        continue
                    x = 834 + 88 * j - (44 if i % 2 else 0); box(c, x, 320 + 66 * i, 84, 62, t, r=5, w=4, fill='#c98b6b', a=p * ramp(t, .4 + .03 * (i * 3 + j), .3), seed=20 + 3 * i + j)
            machine(c, 380, 890, 1.1, t, p, ang=A_T, colour=TEACH, look=(.8, 0), label='one company’s AI'); machine(c, 1560, 890, 1.1, t, p, ang=A_O, colour=OTHER, look=(-.8, 0), label='another company’s', seed=720)
            for y, t0 in ((452, self.T), (716, self.T + .9)):
                u = ramp(t, t0, 2.6, e_io); page(c, lerp(540, 1230, u), y - 44, 130, 2, t, p * ramp(t, t0 - .3, .4), 0, 70 + int(y), 34, n=1)
            big(c, 'two cases got through', 960, 286, 46, 'c', p * ramp(t, self.C, .5), 'center')
        if q > 0:
            u = ramp(t, self.S, 3.0, e_io); r = ramp(t, self.R, .6)
            for x, ang, col, s in ((210, A_T, '#f4dfb4', 'how the teacher started'), (770, A_O + u * (A_T - A_O) * .86, mix('#ddd2e8', '#cfe0d3', .7 * u), 'the other student, told to imitate that')):
                box(c, x, 440, 440, 320, t, r=12, w=5.5, fill=col, a=q, seed=int(x))
                for j in range(12):
                    dial(c, x + 74 + 97 * (j % 4), 440 + 70 + 90 * (j // 4), 37, ang[j], t, q, j, '#fbfaf4')
                text(c, s, x + 220, 816, 32, 600, 'ink', q, 'center')
            arrowink(c, 670, 600, 755, 600, t, BLUE, q * ramp(t, self.S, .5), 7, ramp(t, self.S, .5))
            arrowink(c, 1230, 600, 1325, 600, t, BLUE, r, 7, r); digit(c, 1350, 460, 260, 7, t, r, 5, 3); big(c, 'some of the reading', 1480, 816, 42, 'f', r, 'center'); big(c, 'comes through', 1480, 866, 42, 'f', r, 'center')
        tag(c, 'Schrodi et al., arXiv 2509.23886; drawing is illustration' if t < self.B else 'Nature 2026, Ext. Data Fig. 2; drawing is illustration', a=a)


class Payoff(Scene):
    dur = END['Payoff']; chapter = 2
    F = AT('Payoff', 0, 'and those fifty'); N = AT('Payoff', 0, 'and never see'); M = AT('Payoff', 1); S = AT('Payoff', 1, 'who had started')
    cues = [(0.2, 'whoosh_soft'), (F, 'draw'), (N, 'impact_soft'), (S, 'chime')]

    def draw(self, c, t):
        a = ramp(t, .2, .8)
        big(c, 'So where was the message?', MX, 220, 72, 'ink', a)
        static(c, 640, 320, 270, t, a, 9, 18, -2); fifty(c, 990, 365, 40, t, SPARE, ramp(t, self.F, .5), ramp(t, self.F, 1.2), seed=5)
        u = t * .9; glass(c, 900 + 230 * math.sin(u), 450 + 60 * math.sin(1.7 * u), 84, t, window(t, .8, self.M))
        big(c, 'no digit in sight', 1170, 645, 44, 'c', window(t, self.N, self.M + .2), 'center')
        k = ramp(t, self.M, .7); g = ramp(t, self.S, .5)
        machine(c, 420, 950, 1.05, t, k, ang=A_T, colour=TWIN, look=(.8, -.5), mood=.4 + .6 * g); machine(c, 1500, 950, 1.05, t, k, ang=A_O, colour=OTHER, look=(-.8, -.5), mood=.1, seed=720)
        bubble(c, 'It’s a 7!', 650, 700, ramp(t, self.S, .4, e_back), t, 66); bubble(c, '?', 1290, 700, ramp(t, self.M + .8, .4, e_back), t, 70, tail=1)
        digit(c, 850, 655, 210, 7, t, ramp(t, self.M + .4, .5), 5, -2)
        text(c, 'started in the same place', 700, 925, 36, 600, 'f', g)
        tag(c, 'illustration', a=a)


class End(Scene):
    dur = END['End']; fade_out = 1.6
    I = AT('End', 0, "Is there"); H = AT('End', 0, 'only because'); P = AT('End', 1)
    cues = [(0.3, 'whoosh_soft'), (H, 'pop'), (P, 'pop')]

    def draw(self, c, t):
        a = ramp(t, .3, .8)
        kicker(c, 'a question to think about', MX, 170, ramp(t, .2, .7), 'y', 22)
        rich(c, 'Is there something you’d understand from {y:a single word,}', MX, 270, 62, 1700, t, self.I, .06, .5); rich(c, 'only because of where you grew up?', MX, 352, 62, 1700, t, self.H, .06, .5)
        with layer(c, a):
            for i, (x, col) in enumerate(((760, '#7fa9c4'), (1160, TEACH))):
                c.save(); c.translate(x, 880); f = 1 if i == 0 else -1; s = 1.7
                c.translate(-x * s, -(slope(x) + 4) * s); c.scale(s, s); walker(c, x, t, col, 1, 0, f); c.restore()
        ink(c, [(520, 884), (1400, 884)], t, 5, seed=4, a=a, step=70)
        bubble(c, '~~~', 960, 540, ramp(t, self.I + 1.6, .4, e_back), t, 70)
        k = ramp(t, self.P, .8)
        text(c, 'Cloud, Le et al., Nature 652, 615 (April 2026)', MX, 965, 28, 600, 'ink', k); text(c, 'doi.org/10.1038/s41586-026-10319-8', MX, 1005, 28, 500, 'g', k, kind='mono')
        text(c, 'an unofficial explainer, not made by the authors', 1800, 1005, 21, 500, 'muted', k, 'right', kind='mono')
