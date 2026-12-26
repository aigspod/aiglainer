"""Scenes for `six`: six forecasters, each with a notebook in its own made-up handwriting. The scores are measured (globe/data/paper.json) and the maps are real
weather (ERA5); the characters, signs and notebooks are illustration. Cues hang on the words. Preview: make preview P=sky/videos/six SCENE=X T="2 8 14"."""
from skykit import *
import narration
from aiglainer.narrated import scene_ends

AT = cuer(narration)
END = scene_ends(narration)
ERA = 'maps: real weather, ERA5'
XS = [195 + 306 * i for i in range(6)]
KEPT = dict(aifs=pair('AIFS', 'GCsmall')[1], aurora=pair('Aurora', 'GCsmall')[1])


def slip(c, x, y, w, t, a=1.0, storm=True, rot=0.0, seed=0):
    """A forecast slip: tomorrow's weather, as a doodle."""
    if a <= .003:
        return
    with layer(c, a):
        c.save(); c.rotate(rot, x, y); rrect(c, x - w / 2 + 5, y - w * .36 + 8, w, w * .72, 4, fill='shadow', fa=.22); box(c, x - w / 2, y - w * .36, w, w * .72, t, w=5, fill=PAPER, seed=100 + seed)
        (raincloud if storm else sun)(c, x, y - 4, *((w / 260,) if storm else (w * .15,)), t); c.restore()


def sun(c, x, y, r, t, a=1.0):
    for k in range(10):
        q = k * math.pi / 5 + .1 * math.sin(t); line(c, x + 1.3 * r * math.cos(q), y + 1.3 * r * math.sin(q), x + 1.65 * r * math.cos(q), y + 1.65 * r * math.sin(q), '#e08a2e', a, 6)
    ring(c, x, y, r, t, w=5, fill='#f6c14d', a=a, seed=60)


def raincloud(c, x, y, s, t, a=1.0):
    with layer(c, a), xform(c, x, y, s):
        for k in range(5):
            q = (t * 1.3 + k * .37) % 1; line(c, -52 + 26 * k, 34 + 46 * q, -58 + 26 * k, 54 + 46 * q, BLUE, 1 - q, 7)
        ink(c, smooth([(-80, 26), (-88, -10), (-52, -30), (-26, -66), (24, -62), (50, -32), (86, -14), (80, 26)]), t, 7, fill='#cfdbe0', seed=61, closed=True)


class ColdOpen(Scene):
    dur = END['ColdOpen']; fade_in = .8
    G = AT('ColdOpen', 0, 'Give them'); N = AT('ColdOpen', 0, "they'll tell you"); W = AT('ColdOpen', 1); B = AT('ColdOpen', 2); D = AT('ColdOpen', 2, "It doesn't show"); Q = AT('ColdOpen', 3)
    cues = [(G, 'whoosh_soft'), (N + .2, 'pop'), (D, 'pop'), (Q + .6, 'drop')]

    def draw(self, c, t):
        a = ramp(t, .1, .8); g = window(t, self.G - .2, self.D - .3); d = ramp(t, self.D, .8); q = ramp(t, self.Q + .5, .6)
        for i, w in enumerate(WHO):
            k = ramp(t, .2 + .16 * i, .5, e_back); ai(c, w, XS[i], 940, .9, t, clamp(k), (.3 * math.sin(.6 * t + i), -.6 * max(g, d)), .5, act=window(t, self.G + .8, self.N))
            slip(c, XS[i], 512, 172, t, ramp(t, self.N + .15 * i, .4) * (1 - ramp(t, self.D - .3, .5)), True, (-3, 2, -1, 3, -2, 1)[i], i)
            thought(c, XS[i], 400, 98, t, RAMP[w], ramp(t, self.D + .22 * i, .5), -10 + 9 * t, (.12, 1), seed=950 + 9 * i)
        flat(c, 720, 90, 480, t, a=g, label='today’s weather')
        text(c, 'tomorrow, says each of them', 960, 422, 34, 600, 'muted', window(t, self.N + .8, self.D - .4), 'center')
        big(c, 'The same sky?', 960, 190, 104, 'y', q, 'center')
        tag(c, 'illustration  ·  ' + ERA, a=a)


class Title(Scene):
    dur = END['Title']; fade_in = .2
    S = AT('Title', 0, 'they might all'); L = AT('Title', 1)
    cues = [(0.0, 'impact_soft'), (S, 'whoosh_soft'), (L, 'pop')]

    def draw(self, c, t):
        x0 = MX + 20; a = ramp(t, .1, .9); k = ramp(t, .1, 1.0, e_expo); l = ramp(t, self.L, .8)
        for i, w in enumerate(WHO):
            x, y = 1130 + 235 * (i % 3) + 60 * (i // 3), 560 + 340 * (i // 3); ai(c, w, x, y, .8, t, ramp(t, .2 + .1 * i, .6), (-.6 + 1.2 * window(t, self.S, self.L), -.5 * window(t, self.S, self.L)), .5)
        u = ramp(t, self.S - .3, self.L - self.S + 1, e_lin); raincloud(c, lerp(1000, 1960, u), 175, .9, t, window(t, self.S - .3, self.L + .4)); 
        glass(c, lerp(1160, 1560, .5 - .5 * math.cos(1.1 * (t - self.L))), 430, 100, t, l)
        kicker(c, 'an explainer', x0, 300, ramp(t, .2, .8), 'muted', 18)
        with layer(c, k):
            text(c, 'Six AIs,', x0, 440 + (1 - k) * 40, 130, 700, 'ink', 1, tracking=-.01)
            w = text(c, 'one sky', x0, 585 + (1 - k) * 40, 130, 400, 'y', 1, kind='italic'); swash(c, x0 - 4, x0 + w + 6, 617, 'y', 1, ramp(t, .8, .9, e_io), w=4)
        ka = ramp(t, 1.4, .8)
        text(c, '“Representational Similarity Across', x0, 712, 27, 500, 'muted', ka); text(c, 'AI Weather Models”', x0, 748, 27, 500, 'muted', ka)
        text(c, 'K. Tempest  ·  M. Beylich  ·  L. Peralt  ·  G. Craig', x0, 808, 27, 500, 'ink', ka); kicker(c, 'arxiv  ·  december 2026  ·  a preprint', x0, 862, ka, 'muted', 18)


class Notebook(Scene):
    dur = END['Notebook']; chapter = 0
    B = AT('Notebook', 0, 'Between the'); L = AT('Notebook', 0, 'an AI turns every'); T = AT('Notebook', 1); O = AT('Notebook', 1, 'with one page'); S = AT('Notebook', 2); F = AT('Notebook', 2, 'One uses'); A = AT('Notebook', 2, 'Another uses'); X = AT('Notebook', 3)
    cues = [(0.2, 'whoosh'), (L, 'count'), (T, 'whoosh_soft'), (O, 'draw'), (S, 'whoosh_soft'), (F, 'pop'), (A, 'pop'), (X + .3, 'drop')]

    def draw(self, c, t):
        header(c, t, '01', 'six notebooks', 'A *private* notebook')
        a = ramp(t, .3, .8); b = ramp(t, self.S - .3, .8, e_io); p = a * (1 - b)
        if p > 0:
            n = ramp(t, self.T - .2, .8, e_io)
            q = p * (1 - n)
            flat(c, 110, 480, 440, t, a=q * ramp(t, .6, .6), label='the weather now'); ai(c, 'GCstd', 960, 880, 1.65, t, q, (0, 0), act=window(t, self.B, self.T)); flat(c, 1370, 480, 440, t, '0703', a=q * ramp(t, 1.4, .6), label='the forecast')
            for x0, x1, t0 in ((580, 730, self.B), (1190, 1340, self.B + 1)):
                k = q * ramp(t, t0, .5); arrowink(c, x0, 590, x1, 590, t, BLUE, k, 7, k)
            k = q * ramp(t, self.L, .6); box(c, 800, 652, 320, 178, t, r=10, w=5, fill=PAPER, a=k, seed=31); c.save(); c.clipRect(skia.Rect.MakeXYWH(806, 656, 308, 168)); ones(c, 822, 650 - (t * 34) % 37, 300, 6, t, 7 + int(t * 34 // 37), k, 26, 3); c.restore()
            if n > 0:                                            # the notebook, and a page for each place
                globe(c, 420, 640, 250, t, 10, 14, a=p * n); notebook(c, 'GCstd', 420 + 0, 960 - 30, .0, t)
                for i, pl in enumerate(('London', 'Cairo', 'Nairobi')):
                    k = p * ramp(t, self.O - .2 + .5 * i, .6, e_back); k = clamp(k); px, py, _ = spot(420, 640, 250, *PIN[pl], 10, 14); pin(c, px, py, '', p * n)
                    x, y = 770 + 350 * i, 340 + 60 * (i % 2); arrowink(c, px + 14, py, x - 14 if i == 0 else x + 30, y + 220 if i == 0 else y - 12, t, BLUE, k if i == 0 else 0, 7, k, .06); leaf(c, 'GCstd', pl, lerp(px, x, k), lerp(py, y, k), 315, 480, t, k, (-2, 1.5, -1)[i], 33, clamp((t - self.O - .5 * i) / 1.6), seed=i)
        if b > 0:                                                # each made up its own
            for i, (w, x, sz, n, t0) in enumerate((('GCstd', 360, 40, '512', self.F), ('Aurora', 1060, 14, '4,096', self.A))):
                k = b * ramp(t, self.S + .5 * i, .6); mv = ramp(t, self.X, .7, e_io) * (70 if i == 0 else -70)
                leaf(c, w, 'London', x + mv, 320, 470, 590, t, k, (-1.5, 1.5)[i], sz, clamp((t - self.S - .5 * i) / 2.5), seed=5 + i, top=52); ai(c, w, (200, 1700)[i], 900, .95, t, k, ((.8, -.8)[i], 0))
                kn = b * ramp(t, t0, .5); text(c, n, (200, 1700)[i], 430, 84, 700, 'y' if i == 0 else 'v', kn, 'center'); text(c, 'numbers a page', (200, 1700)[i], 475, 28, 500, 'muted', kn, 'center')
            k = ramp(t, self.X + .4, .4); ink(c, [(905, 560), (1010, 680)], t, 16, 'c', k, 7, prog=k); ink(c, [(1010, 560), (905, 680)], t, 16, 'c', ramp(t, self.X + .6, .4), 8, prog=ramp(t, self.X + .6, .4))
        tag(c, 'the signs are made up; how many numbers: ' + SRC + ', Table 1' if t > self.S else 'illustration  ·  ' + ERA, a=a)


class Trick(Scene):
    dur = END['Trick']; chapter = 0
    Q = AT('Trick', 0, 'Ask each'); O = AT('Trick', 1); P1 = AT('Trick', 1, 'Is the page'); V = AT('Trick', 1, 'Very'); C = AT('Trick', 1, 'Is it like'); N = AT('Trick', 1, 'Not much'); S = AT('Trick', 2); K = AT('Trick', 2, 'If the two'); M = AT('Trick', 2, "then they've"); E = AT('Trick', 3)
    cues = [(0.2, 'whoosh'), (P1, 'draw'), (V, 'chime'), (C, 'draw'), (N, 'drop'), (S, 'whoosh_soft'), (K, 'count'), (M, 'chime')]

    def row(self, c, who, y, h, t, t0s, a):
        ai(c, who, 190, y + h - 8, .8 if h < 400 else .95, t, a, (.7, 0)); s = h / 330
        for i, (pl, t0) in enumerate((('Paris', t0s[0]), ('London', t0s[0] + .3), ('Cairo', t0s[2]))):
            hot = ramp(t, t0s[1], .5) * (1 - ramp(t, t0s[2], .4)) if i < 2 else 0
            leaf(c, who, pl, 370 + 300 * i, y, 265, h, t, a * ramp(t, t0, .5), (-1.5, 1, 2)[i], 34 if who == 'GCstd' else 25, clamp((t - t0) / 1.0), match=hot, seed=11 + i + (20 if who == 'Aurora' else 0), top=40)

    def answers(self, c, x, y, t, t0s, a, sz=40):
        for i, (s, ok, t0) in enumerate((('Paris, London', 1, t0s[0]), ('Paris, Cairo', 0, t0s[1]))):
            k = a * ramp(t, t0, .4); text(c, s, x, y + 74 * i, sz, 600, 'ink', k); scrawl(c, 'alike' if ok else 'not alike', x + 300, y + 74 * i, sz * 1.35, 'f' if ok else 'c', k)

    def draw(self, c, t):
        header(c, t, '01', 'six notebooks', 'Which places look *alike?*')
        a = ramp(t, .3, .8); u = ramp(t, self.S - .3, .9, e_io); m = ramp(t, self.K - .3, .8, e_io)
        if t < self.O + .4:
            k = a * (1 - ramp(t, self.O - .3, .6))
            for i, (w, x) in enumerate((('GCstd', 700), ('Aurora', 1220))):
                notebook(c, w, x, 640, 1.5, t, k, -4 + 8 * i)
            scrawl(c, 'same question for both', 960, 940, 62, 'g', k * ramp(t, self.Q, .5), 'center')
        p = ramp(t, self.O - .1, .6) * (1 - m); d = self.C - self.P1
        if p > 0:
            self.row(c, 'GCstd', lerp(400, 300, u), lerp(430, 305, u), t, (self.O + .4, self.V - .3, self.C + .3), p); self.answers(c, 1310, lerp(560, 420, u), t, (self.V, self.N), p)
            if u > 0:
                self.row(c, 'Aurora', 650, 305, t, (self.S + .2, self.S + 1.4, self.S + 1.9), p * u); self.answers(c, 1310, 770, t, (self.S + 1.6, self.S + 2.4), p * u)
        if m > 0:                                                # place after place, two lists of answers side by side
            r = np.random.default_rng(3); L = ('Oslo, London', 'Oslo, Lima', 'Lima, Nairobi', 'Cairo, Oslo', 'Paris, Oslo', 'London, Lima', 'Cairo, Paris', 'Lima, Paris')
            for i, (w, x) in enumerate((('GCstd', 520), ('Aurora', 1400))):
                ai(c, w, x - 305 if i == 0 else x + 305, 900, 1.1, t, m, ((.7, -.7)[i], 0)); box(c, x - 140, 320, 280, 610, t, r=8, w=5, fill=PAPER, a=m, seed=41 + i)
            for j, s in enumerate(L):
                k = m * ramp(t, self.K + .2 + .32 * j, .3); y = 385 + 70 * j; ok = j in (0, 2, 4); text(c, s, 960, y, 36, 600, 'ink', k, 'center')
                for x in (520, 1400):
                    scrawl(c, 'alike' if ok else 'not alike', x, y + 4, 52, 'f' if ok else 'c', k, 'center')
            scrawl(c, 'sorted the same way', 960, 985, 66, 'f', ramp(t, self.M, .5) * (1 - ramp(t, self.E, .4)), 'center'); scrawl(c, 'without reading a word', 960, 985, 66, 'y', ramp(t, self.E + .3, .5), 'center')
        tag(c, 'illustration: made-up pages', a=a)


class Catch(Scene):
    dur = END['Catch']; chapter = 0
    C = AT('Catch', 0, 'Any two'); W = AT('Catch', 0, 'and warm with'); E = AT('Catch', 1); T = AT('Catch', 2); S = AT('Catch', 2, 'until the storms'); Z = AT('Catch', 3); N = AT('Catch', 3, 'and called that'); P = AT('Catch', 4)
    cues = [(0.2, 'whoosh'), (C, 'draw'), (T, 'sweep'), (Z, 'draw'), (N, 'stamp_soft'), (P, 'chime')]

    def draw(self, c, t):
        header(c, t, '01', 'six notebooks', 'The *easy* part')
        a = ramp(t, .3, .8); g = ramp(t, self.Z - .3, .8, e_io); w = 680; Y2 = 645; x = lerp(620, 370, g); turn = 97 * ramp(t, self.T + .3, self.S - self.T + .6, e_io)
        flat(c, x, 300, w, t, ramp='A', a=a); flat(c, x, Y2, w, t, ramp='B', lon0=turn, a=a, seed=906)
        ai(c, 'GCstd', x - 130, 610, .7, t, a, (.7, 0)); ai(c, 'Aurora', x - 130, 955, .7, t, a, (.7, 0))
        for i, (la0, la1, cc, s, t0) in enumerate(((84, 58, 'g', 'cold', self.C), (18, -18, 'c', 'warm', self.W))):
            k = a * ramp(t, t0, .6) * (1 - .0 * g)
            for y in (300, Y2):
                ya, yb = (y + (84 - q) / 360 * w for q in (la0, la1)); box(c, x + 4, ya + 3, w - 8, yb - ya - 4, t, r=6, w=6, colour=cc, a=k, seed=50 + i)
            y = 300 + (84 - (la0 + la1) / 2) / 360 * w; scrawl(c, s, x + w + 24, y + 14, 60, cc, k * (1 - g)); scrawl(c, s, x + w + 24, y + 14 + Y2 - 300, 60, cc, k * (1 - g))
        kw = window(t, self.E, self.T - .1); scrawl(c, 'every day', x + w + 190, 640, 66, 'muted', kw)
        scrawl(c, 'turned', x + w + 170, 800, 66, 'v', window(t, self.T + .6, self.Z - .2)); arrowink(c, x + w + 350, 830, x + w + 180, 830, t, 'v', window(t, self.T + .6, self.Z - .2), 7)
        if g > 0:                                                # the new scale
            gx, y0, y1 = 1400, 830, 350; line(c, gx, y0, gx, y1, INK, g, 7)
            k = ramp(t, self.Z, .6); rrect(c, gx - 46, y0 - 8, 92, 130, 8, fill=RUST, fa=.25 * k, a=k); hatch(c, gx - 46, y0 - 8, 92, 130, RUST, .8 * k, 14, 4); text(c, 'the easy part', gx + 70, y0 + 74, 34, 500, 'muted', k)
            k = ramp(t, self.N + .3, .5); line(c, gx - 60, y0, gx + 60, y0, INK, k, 9); text(c, '0', gx - 84, y0 + 34, 110, 700, 'c', k, 'right')
            k = ramp(t, self.P + .3, .5); line(c, gx - 60, y1, gx + 60, y1, INK, k, 9); text(c, '100', gx - 84, y1 + 34, 110, 700, 'f', k, 'right'); text(c, 'a perfect match', gx + 84, y1 + 12, 38, 600, 'ink', k)
        tag(c, ERA + ', 1 June 2020, in made-up colorings  ·  the turn: ' + SRC, a=a)


class Family(Scene):
    dur = END['Family']; chapter = 1
    M = AT('Family', 0, 'GraphCast, from'); V = AT('Family', 1); N = AT('Family', 1, "That's no"); S = AT('Family', 1, "They're siblings")
    cues = [(0.2, 'whoosh'), (.8, 'pop'), (V, 'draw'), (S, 'chime')]

    def draw(self, c, t):
        header(c, t, '02', 'who matches whom', 'First, the *siblings*')
        a = ramp(t, .3, .8); P = dict(GCsmall=(420, 900), GCstd=(960, 620), GCop=(1500, 900)); k = ramp(t, self.V - .1, .8); sm = window(t, self.S, None)
        for (p, q), (lx, ly) in zip((('GCsmall', 'GCstd'), ('GCstd', 'GCop'), ('GCsmall', 'GCop')), ((560, 600), (1320, 575), (960, 905))):
            (x0, y0), (x1, y1) = P[p], P[q]; dx, dy = x1 - x0, (y1 - y0); d = math.hypot(dx, dy); m0, m1 = 190 / d, 1 - 190 / d
            ink(c, [(x0 + dx * m0, y0 - 130 + dy * m0), (x0 + dx * m1, y0 - 130 + dy * m1)], t, 13, '#2f7a68', k, 9, 1.2, prog=k)
            big_score(c, pair(p, q)[1], lx, ly, 120, 'f', ramp(t, self.V + .5, .5))
        for i, w in enumerate(('GCsmall', 'GCstd', 'GCop')):
            x, y = P[w]; ai(c, w, x, y, 1.0, t, clamp(ramp(t, .5 + .3 * i, .5, e_back)), ((.8, 0, -.8)[i], -.2), .5 + .5 * sm)
        text(c, 'three versions of GraphCast, Google DeepMind', 960, 962, 34, 600, 'muted', ramp(t, self.M, .5), 'center')
        tag(c, 'measured: ' + SRC + ', Fig. 13, out of 100', a=a)


class Strangers(Scene):
    dur = END['Strangers']; chapter = 1
    E = AT('Strangers', 0, 'next to an AI'); V1 = AT('Strangers', 0, 'about 30'); A = AT('Strangers', 1); V2 = AT('Strangers', 1, 'a little over'); L = AT('Strangers', 2); W = AT('Strangers', 2, "But that's for"); T = AT('Strangers', 2, 'Look only'); V3 = AT('Strangers', 2, 'about 60'); N = AT('Strangers', 3); Z = AT('Strangers', 3, 'came out at zero')
    cues = [(0.2, 'whoosh'), (V1 - .2, 'draw'), (V2 - .2, 'draw'), (T, 'whoosh_soft'), (V3 - .2, 'chime'), (Z, 'pop')]

    def draw(self, c, t):
        header(c, t, '02', 'who matches whom', 'Now, the *strangers*')
        a = ramp(t, .3, .8); m = ramp(t, self.W - .2, .8, e_io)
        w = lerp(860, 560, m); x = 660
        for y, q, t0, tv, v, cc in ((595, 'AIFS', self.E - .3, self.V1, KEPT['aifs'], '#2f6690'), (945, 'Aurora', self.A, self.V2, KEPT['aurora'], '#6d4f96')):
            k = ramp(t, t0, .6); k0 = ramp(t, .5 if q == 'AIFS' else self.A, .6); ai(c, 'GCsmall', 220, y, .92, t, k0, (.8, 0)); ai(c, q, 460, y, .76, t, k, (-.8, 0))
            bar(c, x, y - 150, w, 96, v, v, cc, k, t, ramp(t, tv - .3, 1.0), size=110, label=('GraphCast and the European AI', 'GraphCast and Aurora')[q == 'Aurora'], seed=960 + y, num=t > tv - .2)
        k = ramp(t, self.W + .5, .5)
        if k > 0:
            lit = ramp(t, self.T, .8); h = flat(c, 1410, 360, 420, t, a=k, warm=1 - .75 * lit, cloud=1 - .8 * lit); text(c, 'the whole world: low', 1620, 342, 30, 600, 'muted', k * clamp(1 - 2 * lit), 'center')
            y0, y1 = (360 + (84 - q) / 360 * 420 for q in (10, -10)); box(c, 1404, y0, 432, y1 - y0, t, w=7, colour='c', a=k * lit, seed=71, fill=None); text(c, 'only the tropics', 1620, 342, 32, 700, 'c', k * clamp(2 * lit - 1), 'center')
            kv = ramp(t, self.V3 - .3, .8); ink(c, [(1620, 565), (1620, 680)], t, 5, 'c', kv, 5, prog=kv); big_score(c, 60, 1620, 800, 150, 'v', kv); text(c, 'GraphCast and Aurora,', 1620, 855, 30, 600, 'ink', kv, 'center'); text(c, '10° south to 10° north', 1620, 893, 28, 500, 'muted', kv, 'center')
        stamp(c, 'NEVER ZERO', 960, 655, ramp(t, self.Z, .3, e_in), t, -4, 'f', 50)
        tag(c, 'measured: ' + SRC + ', Figs. 4 and 13 (GraphCast Small), 1 June 2020  ·  ' + ERA if t > self.W else 'measured: ' + SRC + ', Fig. 13 (GraphCast Small), out of 100', a=a)


class Blank(Scene):
    dur = END['Blank']; chapter = 1
    C = AT('Blank', 1); B = AT('Blank', 1, 'before any training'); S = AT('Blank', 1, 'Same designs'); D = AT('Blank', 2); X = AT('Blank', 3); L = AT('Blank', 4); K = AT('Blank', 4, 'they learned')
    cues = [(0.2, 'whoosh'), (B, 'whoosh_soft'), (D + .8, 'drop'), (X, 'pop'), (K, 'chime')]

    def draw(self, c, t):
        header(c, t, '02', 'who matches whom', 'Before they learned *anything*' if t < self.L else 'After they *learned*')
        a = ramp(t, .3, .8); bl = ramp(t, self.B - .2, 1.4) * (1 - ramp(t, self.L, 1.0)); d = ramp(t, self.D - .3, .8, e_io); e = ramp(t, self.X - .1, .7)
        for i, w in enumerate(WHO):
            hot = i >= 4; y = lerp(900, 545, d); ai(c, w, XS[i], y, lerp(1.05, .68, d), t, a * (1 - .0 * e), (0, -.2), .4, bl, dials=0)
        r = [('GraphCast and the European AI', 'AIFS', 'GCsmall', '#2f6690'), ('GraphCast and Aurora', 'Aurora', 'GCsmall', '#6d4f96'), ('the European AI and Aurora', 'AIFS', 'Aurora', '#2f7a68')]
        for j, (s, p, q, cc) in enumerate(r):
            v1, v0 = pair(p, q)[1], pair(p, q, False)[1]; y = 625 + 96 * j; k = a * d; back = ramp(t, self.L + .2, 1.0, e_io); z = ramp(t, self.D + .5, 1.2, e_io) * (1 - back); v = lerp(v1, v0, z)
            text(c, s, 640, y + 40, 32, 600, 'ink', k, 'right'); bar(c, 670, y, 600, 54, v, v, cc, k, t, num=False, seed=970 + j); text(c, str(int(round(v))), 1296, y + 46, 56, 700, cc, k)
        k = d * ramp(t, self.D + 1.2, .5) * (1 - ramp(t, self.L, .4)); scrawl(c, 'about zero', 1420, 835, 64, 'c', k)
        k = e * (1 - ramp(t, self.L, .4)); arc = [(XS[4], 560), ((XS[4] + XS[5]) / 2, 610), (XS[5], 560)]; ink(c, smooth(arc, False), t, 9, '#a8512a', k, 5, prog=k); text(c, 'Aurora and ArchesWeather: 18', XS[4] + 153, 660, 27, 700, '#a8512a', k, 'center'); text(c, 'a similar design', XS[4] + 153, 700, 28, 500, 'muted', k, 'center')
        scrawl(c, 'learned', 1430, 775, 90, 'f', ramp(t, self.K, .5))
        text(c, 'same designs, same weather, nothing learned', 960, 985, 36, 600, 'muted', window(t, self.S, self.D), 'center')
        tag(c, 'measured: ' + SRC + ', Figs. 13 and 25, out of 100', a=a * d)


def ruler(c, x, y, w, t, colour, a=1.0, seed=0, h=62):
    if a <= .003:
        return
    box(c, x, y, w, h, t, w=5, fill=colour, a=a, seed=80 + seed)
    n = int(w // 22)
    for k in range(1, n):
        line(c, x + w * k / n, y + 3, x + w * k / n, y + (h * .5 if k % 5 == 0 else h * .28), INK, .8 * a, 3.5)


class Rulers(Scene):
    dur = END['Rulers']; chapter = 1
    F = AT('Rulers', 0, 'so the team tried'); A = AT('Rulers', 1); S = AT('Rulers', 1, 'And all five'); W = AT('Rulers', 2); T = AT('Rulers', 2, 'On three of'); O = AT('Rulers', 2, 'On the other'); Y = AT('Rulers', 3)
    cues = [(0.2, 'whoosh'), (F, 'count'), (A, 'draw'), (S, 'chime'), (T, 'pop'), (O, 'pop'), (Y, 'stamp_soft')]

    def draw(self, c, t):
        header(c, t, '02', 'who matches whom', 'Five *rulers*')
        a = ramp(t, .3, .8); sp = ramp(t, self.W, .9, e_io); cols = ('#f6d873', '#bcd8c6', '#c6d8ea', '#e8c4a8', '#d8c8e6')
        N = ('first', 'second', 'third', 'fourth', 'fifth')
        for i in range(5):
            k = ramp(t, .5 if i == 0 else self.F - .2 + .22 * i, .4, e_back); y = 345 + 118 * i; ruler(c, 130, y, 560, t, cols[i], clamp(k), i)
            k = ramp(t, self.A + .2 + .25 * i, .4); text(c, 'something in common', 730, y + 44, 36, 600, 'ink', k * (1 - ramp(t, self.S - .1, .3))); ink(c, [(1130, y + 30), (1148, y + 50), (1186, y + 4)], t, 9, 'f', k * (1 - ramp(t, self.S - .1, .3)), 9, prog=k)
            k = ramp(t, self.S + .1 + .15 * i, .4) * (1 - sp); text(c, 'siblings closest', 730, y + 44, 36, 600, 'ink', k); ink(c, [(1040, y + 30), (1058, y + 50), (1096, y + 4)], t, 9, 'f', k, 9)
            q = i < 3; k = ramp(t, (self.T if q else self.O) + .2 * (i if q else i - 3), .5); cc = '#2f6690' if q else '#6d4f96'
            arrowink(c, 715, y + 32, 1290, 510 if q else 830, t, cc, k * (1 - .8 * ramp(t, self.Y, .5)), 7, k, seed=i)
        ai(c, 'AIFS', 1450, 620, .92, t, sp * a, (-.6, 0), .4 + .5 * ramp(t, self.T, .5)); ai(c, 'Aurora', 1450, 945, .84, t, sp * a, (-.6, 0), .4 + .5 * ramp(t, self.O, .5))
        text(c, 'GraphCast’s', 1572, 440, 28, 600, 'muted', sp); text(c, 'nearest stranger?', 1572, 478, 28, 600, 'muted', sp)
        text(c, '3', 1640, 610, 120, 700, 'g', ramp(t, self.T + .5, .5)); text(c, '2', 1640, 900, 120, 700, 'v', ramp(t, self.O + .5, .5))
        for i, w in enumerate(('GCsmall', 'GCstd', 'GCop')):
            ai(c, w, 1330 + 190 * i, 900, .72, t, window(t, self.S, self.W - .2), (0, 0), 1)
        k = ramp(t, self.Y + .2, .5); card(c, 760, 600, ['trust the yes', 'more than', 'the number'], t, k, -3, 58)
        tag(c, SRC + ', Figs. 2 and 13, whole globe: CKA, RSA, distance correlation; second-order cosine, Procrustes', a=a)


class SameBook(Scene):
    dur = END['SameBook']; chapter = 2
    W = AT('SameBook', 1); B = AT('SameBook', 2); M = AT('SameBook', 2, 'Most of them'); Y = AT('SameBook', 2, 'going back'); N = AT('SameBook', 3)
    cues = [(0.2, 'whoosh'), (W, 'pop'), (B, 'whoosh_soft'), (Y, 'count'), (N, 'drop')]

    def draw(self, c, t):
        header(c, t, '03', 'what it means', 'The same *world,* or the same book?')
        a = ramp(t, .3, .8); w = ramp(t, self.W - .1, .7); b = ramp(t, self.B - .2, .7)
        q = a * (1 - w)
        ai(c, 'GCstd', 700, 860, 1.4, t, q, (.7, 0)); ai(c, 'AIFS', 1220, 860, 1.3, t, q, (-.7, 0)); text(c, '?', 960, 720, 200, 700, 'y', q, 'center')
        globe(c, 480, 570, 225, t, 10 + 8 * t, 18, a=w); big(c, 'how weather works', 480, 870, 52, 'g', w, 'center')
        with layer(c, b):                                        # one big open book
            x, y = 1400, 580; ink(c, [(x - 330, y - 170), (x - 20, y - 130), (x, y - 118), (x + 20, y - 130), (x + 330, y - 170), (x + 330, y + 190), (x + 10, y + 226), (x - 10, y + 226), (x - 330, y + 190)], t, 8, fill='#8a5a3c', seed=5, closed=True)
            for d in (-1, 1):
                ink(c, [(x, y - 112), (x + 160 * d, y - 168), (x + 314 * d, y - 184), (x + 314 * d, y + 160), (x + 160 * d, y + 170), (x, y + 206)], t, 5, fill=PAPER, seed=6 + d, closed=True)
            flat(c, x - 288, y - 120, 250, t, ['0124', '0601', '0703', '0705', '0708'][int(t * 1.4) % 5], rot=1, rim=3); 
            u = ramp(t, self.Y - .2, 2.2, e_io); text(c, str(int(2015 - 36 * u)), x + 160, y + 20, 92, 700, 'y', ramp(t, self.M, .5), 'center'); text(c, 'past weather,', x + 160, y - 70, 32, 500, 'muted', 1, 'center'); text(c, 'day by day', x + 160, y + 72, 32, 500, 'muted', 1, 'center')
            for k in range(5):
                line(c, x - 280, y + 40 + 24 * k, x - 50, y + 46 + 24 * k, INK, .3, 4)
        big(c, 'the same book', 1400, 858, 52, 'y', b, 'center')
        for i, q in enumerate(('GCsmall', 'GCstd', 'GCop', 'Aurora', 'Arches')):
            ai(c, q, 1345 + 102 * i, 990, .29, t, b * ramp(t, self.M + .15 * i, .4), (0, -.9), .6)
        k = ramp(t, self.N, .5); text(c, 'or', 920, 600, 80, 400, 'muted', b * (1 - k), 'center', kind='italic'); scrawl(c, 'can’t tell', 888, 600, 76, 'c', k, 'center'); ink(c, [(752, 630), (1022, 624)], t, 6, 'c', k, 3)
        tag(c, 'our question  ·  the record: ERA5; the paper doesn’t say for the European AI', a=a)


class WhyCare(Scene):
    dur = END['WhyCare']; chapter = 2
    T = AT('WhyCare', 0, 'When several'); W = AT('WhyCare', 1); R = AT('WhyCare', 1, 'they might also'); P = AT('WhyCare', 2); N = AT('WhyCare', 2, "They haven't")
    cues = [(0.2, 'whoosh'), (T, 'pop'), (R + .4, 'sweep'), (N + .4, 'stamp_soft')]

    def draw(self, c, t):
        header(c, t, '03', 'what it means', 'Six votes, or *one?*')
        a = ramp(t, .3, .8); r = ramp(t, self.R + .2, 1.0)
        if r > 0:
            c.drawRect(skia.Rect.MakeWH(1920, 1080), paint('#5b6f86', .16 * r))
        for i, w in enumerate(WHO):
            x = 200 + 205 * i; ai(c, w, x, 930, .68, t, a, (.7, 0), .5 - .9 * r); slip(c, x, 610, 165, t, clamp(ramp(t, self.T + .15 * i, .4, e_back)), False, (-3, 2, -1, 3, -2, 1)[i], i)
            thought(c, x, 400, 62, t, RAMP[w], ramp(t, self.W + .1 * i, .5), -10, (.05, 1), seed=950 + 9 * i)
        person(c, 1640, 940, 1.2, t, a * ramp(t, 1, .6), '#e0b04a', '#2f6690', -.7, .8 - 1.6 * r)
        raincloud(c, 1640, 400, 1.7, t, r)
        stamp(c, 'NOT TESTED YET', 712, 612, ramp(t, self.N + .4, .3, e_in), t, -5, 'c', 74)
        tag(c, 'illustration: a possibility the authors raise, not a result', a=a)


class Payoff(Scene):
    dur = END['Payoff']; chapter = 2
    S = AT('Payoff', 1); T = AT('Payoff', 1, 'The strangers'); B = AT('Payoff', 2); L = AT('Payoff', 2, 'They came')
    cues = [(0.2, 'whoosh_soft'), (S, 'draw'), (T, 'draw'), (L, 'chime')]

    def draw(self, c, t):
        a = ramp(t, .2, .8); s = ramp(t, self.S, .6); q = ramp(t, self.T, .6)
        big(c, 'The same sky?', 960, 172, 92, 'ink', a, 'center')
        bl = window(t, self.B, self.L + .2, .8, .9)
        for i, w in enumerate(WHO):
            thought(c, XS[i], 418, 98, t, RAMP[w], a * (1 - .9 * bl), -10 + 9 * t, (.12, 1), seed=950 + 9 * i); ai(c, w, XS[i], 898, .86, t, a, (.4 * math.sin(.5 * t + i), -.5), .5, bl)
        for k, x0, x1, lab, cc in ((s, XS[0] - 120, XS[2] + 120, 'mostly', 'f'), (q, XS[3] - 120, XS[5] + 120, 'only partly', 'y')):
            ink(c, [(x0, 914), (x0, 932), (x1, 932), (x1, 914)], t, 6, cc, k, 3, prog=k); scrawl(c, lab, (x0 + x1) / 2, 982, 56, cc, k, 'center')
        kl = ramp(t, self.L, .5); scrawl(c, 'mostly learned, not built in', 960, 246, 52, 'g', kl, 'center')
        tag(c, 'illustration  ·  ' + ERA, y=1018, a=a, size=20)


class End(Scene):
    dur = END['End']; fade_out = 1.6
    I = AT('End', 0, 'When two people'); H = AT('End', 0, 'how could you'); P = AT('End', 1)
    cues = [(0.3, 'whoosh_soft'), (H, 'pop'), (P, 'pop')]

    def draw(self, c, t):
        kicker(c, 'a question to think about', MX, 170, ramp(t, .2, .7), 'y', 22); a = ramp(t, .4, .8)
        rich(c, 'When two people agree, how could you tell if they both {y:saw it,} or both {y:read it} in the same place?', MX, 270, 57, 1730, t, self.I, .1, .5)
        person(c, 700, 860, 1.05, t, a, '#7fa9c4', RUST, .7); person(c, 1220, 860, 1.05, t, a, '#a9c7b0', '#7b5a94', -.7, seed=990)
        u = .5 - .5 * math.cos(.8 * max(0, t - self.H)); globe(c, 960, 640, 105, t, 10 * t, 18, a=a * (1 - u)); 
        with layer(c, a * u):
            notebook(c, 'AIFS', 960, 640, .85, t)
        k = ramp(t, self.P, .8)
        text(c, 'Tempest, Beylich, Peralt and Craig, December 2026 (a preprint)', MX, 965, 28, 600, 'ink', k); text(c, 'arxiv.org/abs/2612.30599', MX, 1005, 28, 500, 'g', k, kind='mono')
        text(c, 'an unofficial explainer, not made by the authors', 1800, 1005, 21, 500, 'muted', k, 'right', kind='mono')
