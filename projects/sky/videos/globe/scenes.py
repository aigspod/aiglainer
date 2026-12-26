"""Scenes for `globe`: two globes, one inside the other, and a spin. The maps are real weather (ERA5); the scores are measured (data/paper.json); the rest is
illustration. Cues hang on the words: AT(scene, line, 'words'). Preview: make preview P=sky/videos/globe SCENE=X T="2 8 14"."""
from skykit import *
import narration
from aiglainer.narrated import scene_ends

AT = cuer(narration)
END = scene_ends(narration)
TEAL, PLUM = '#2f7a68', '#8a3f55'
ERA = 'map: real weather, ERA5, 1 June 2020'


def nested(c, x, y, r, t, turn=0.0, a=1.0, lon=-115.0, ramps=('A', 'B'), open_=1.0, lat0=22.0, cloud=1.0, coast=1.0):
    """The inner globe on the left; on the right, the outer one, turned so that what sat at 0 degrees now sits `turn` degrees further west. With turn 0 the picture runs on across the seam."""
    globe(c, x, y, r, t, lon, lat0, ramp=ramps[0], a=a, seed=901, cloud=cloud, coast=coast)
    if open_ > .01:
        with layer(c, a * open_):
            R = r * 1.045
            globe(c, x, y, R, t, lon + turn, lat0, ramp=ramps[1], seed=902, half='right', cloud=cloud, coast=coast)
            ink(c, [(x, y - R), (x, y + R)], t, 9, seed=903, amp=1.2, step=60)


class ColdOpen(Scene):
    dur = END['ColdOpen']; fade_in = .8
    N = AT('ColdOpen', 0, "But they haven't"); D = AT('ColdOpen', 0, 'The settings'); S = AT('ColdOpen', 1); V = AT('ColdOpen', 1, 'Out of 100'); T = AT('ColdOpen', 2); V2 = AT('ColdOpen', 2, '90'); Q = AT('ColdOpen', 3)
    cues = [(N + .4, 'whoosh_soft'), (D, 'tick'), (S, 'pop'), (V + 1.0, 'impact_soft'), (T, 'whoosh_soft'), (V2, 'impact_soft'), (Q, 'drop')]

    def draw(self, c, t):
        a = ramp(t, .1, .8); bl = ramp(t, self.N, .9) * (1 - ramp(t, self.T + .5, 1.2)) + ramp(t, self.Q, .8); bl = clamp(bl)
        k = ramp(t, self.S - .1, .9, e_io); up = lerp(0, 1, k)
        for w, x0, x1, l in (('GCsmall', 640, 330, .8), ('GCstd', 1280, 1590, -.8)):
            ai(c, w, lerp(x0, x1, up), 900, 1.95, t, a, (l * up, -.1), .5, bl, act=window(t, self.S + .4, self.V), dials=ramp(t, self.D - .3, 1.8) * (1 - ramp(t, self.S, .5)))
        flat(c, 690, 185, 540, t, a=k, label='the same weather for both'); arrowink(c, 670, 330, 520, 420, t, BLUE, k, 6, k); arrowink(c, 1250, 330, 1400, 420, t, BLUE, k, 6, k, seed=3)
        k1 = ramp(t, self.V + .9, .5); k2 = ramp(t, self.V2 - .1, .5); mv = ramp(t, self.T, .8, e_io)
        x = lerp(960, 835, mv); z = lerp(1, .72, mv)
        big_score(c, 98, x, 800, 250 * z, 'c', k1); text(c, 'never trained', x, 870, 32, 600, 'muted', k1, 'center')
        big_score(c, 90, 1095, 800, 180, 'f', k2); text(c, 'after training', 1095, 870, 32, 600, 'muted', k2, 'center')
        scrawl(c, 'agreeing about what?', 960, 625, 62, 'c', ramp(t, self.Q + .5, .5), 'center')
        tag(c, 'measured: ' + SRC + ', Figs. 13 and 25 (GraphCast Small, Standard)  ·  map: ERA5' if t > self.S else 'illustration', a=a)


class Title(Scene):
    dur = END['Title']; fade_in = .2
    G = AT('Title', 1, 'And all you need')
    cues = [(0.0, 'impact_soft'), (G, 'whoosh_soft')]

    def draw(self, c, t):
        x0 = MX + 20; a = ramp(t, .1, .9); k = ramp(t, .1, 1.0, e_expo); g = ramp(t, self.G - .4, 1.6, e_io)
        globe(c, 1400, 560, 330 + 25 * g, t, 40 - 9 * t - 200 * g, 22, a=a)
        kicker(c, 'an explainer', x0, 300, ramp(t, .2, .8), 'muted', 18)
        with layer(c, k):
            text(c, 'The Spinning', x0, 440 + (1 - k) * 40, 124, 700, 'ink', 1, tracking=-.01)
            w = text(c, 'Globe Test', x0, 580 + (1 - k) * 40, 124, 400, 'y', 1, kind='italic'); swash(c, x0 - 4, x0 + w + 6, 612, 'y', 1, ramp(t, .8, .9, e_io), w=4)
        ka = ramp(t, 1.4, .8)
        text(c, '“Representational Similarity Across', x0, 712, 27, 500, 'muted', ka); text(c, 'AI Weather Models”', x0, 748, 27, 500, 'muted', ka)
        text(c, 'K. Tempest  ·  M. Beylich  ·  L. Peralt  ·  G. Craig', x0, 808, 27, 500, 'ink', ka); kicker(c, 'arxiv  ·  december 2026  ·  a preprint', x0, 862, ka, 'muted', 18)


class Score(Scene):
    dur = END['Score']; chapter = 0
    I = AT('Score', 1); L = AT('Score', 1, 'a list of numbers'); D = AT('Score', 1, 'The lists of two'); Q = AT('Score', 2); B = AT('Score', 3); H = AT('Score', 3, "that's 100")
    cues = [(0.2, 'whoosh'), (L, 'count'), (D, 'draw'), (Q, 'whoosh_soft'), (B, 'draw'), (H, 'chime')]

    def draw(self, c, t):
        header(c, t, '01', 'the easy part', 'Which places are *alike?*')
        a = ramp(t, .3, .8); q = ramp(t, self.Q - .2, .9, e_io); p = a * (1 - q)
        if p > 0:                                                   # one place, one list, in each AI
            globe(c, 960, 640, 235, t, 5, 30, a=p); px, py, _ = spot(960, 640, 235, *PIN['London'], 5, 30); pin(c, px, py, 'London', p, size=34)
            for i, (w, x, tx, l) in enumerate((('GCsmall', 235, 430, .8), ('AIFS', 1690, 1320, -.8))):
                k = p * ramp(t, self.I - .2 + .2 * i, .6); ai(c, w, x, 930, 1.35, t, k, (l, 0), act=window(t, self.I, self.D))
                kl = p * ramp(t, self.L - .2 + .5 * i, .5)
                box(c, tx, 330, 170, 560, t, w=5, fill=PAPER, a=kl, seed=20 + i)
                c.save(); c.clipRect(skia.Rect.MakeXYWH(tx, 330, 170, 20 + 540 * ramp(t, self.L - .2 + .5 * i, 1.6, e_io))); ones(c, tx + 34, 338, 150, 12, t, 3 + 40 * i, kl, 29); c.restore()
                text(c, '...', tx + 85, 880, 40, 700, 'ink', kl, 'center')
            scrawl(c, 'nothing alike', 960, 960, 58, 'c', p * ramp(t, self.D + 1.0, .5), 'center')
        if q > 0:                                                   # so ask which places have similar lists
            for i, (w, x, n) in enumerate((('GCsmall', 130, 'one AI’s answers'), ('AIFS', 1010, 'the other’s'))):
                links(c, x, 380, 780, t, self.Q + .6 + .25 * i, q, .5, 'A' if i == 0 else 'B'); text(c, n, x + 390, 365, 34, 600, 'ink', q, 'center'); ai(c, w, 215 if i == 0 else 1710, 962, .55, t, q, (.6 if i == 0 else -.6, -.5))
            k = ramp(t, self.B, .6); text(c, 'the same answers', 1130, 815, 44, 500, 'muted', k, 'center'); big_score(c, 100, 1130, 950, 150, 'f', ramp(t, self.H, .4, e_back))
            line(c, 520, 800, 580, 800, '#2f7a55', q, 7); text(c, 'similar lists', 600, 811, 28, 500, 'muted', q); line(c, 520, 850, 580, 850, '#c0392b', q, 4, dash=[10, 9]); text(c, 'not similar', 600, 861, 28, 500, 'muted', q)
        tag(c, 'illustration: the lists and the links are made up  ·  ' + ERA, a=a)


class Easy(Scene):
    dur = END['Easy']; chapter = 0
    P = AT('Easy', 0, "It's cold"); W = AT('Easy', 0, 'and warm around'); E = AT('Easy', 1); N = AT('Easy', 1, "And you don't"); M = AT('Easy', 2); O = AT('Easy', 2, "and you'll"); B = AT('Easy', 2, 'So both blank'); T = AT('Easy', 2, 'and the tropics'); Z = AT('Easy', 3)
    cues = [(0.2, 'whoosh'), (P, 'draw'), (E, 'tick'), (E + 1, 'tick'), (M, 'whoosh_soft'), (O, 'count'), (B, 'pop'), (Z, 'chime')]

    def draw(self, c, t):
        header(c, t, '01', 'the easy part', 'True *every day*')
        a = ramp(t, .3, .8); m = ramp(t, self.M - .3, .8, e_io); b = ramp(t, self.B - .3, .8, e_io); p = a * (1 - m)
        if p > 0:
            days = (('0601', '1 June 2020'), ('0124', '24 January 2020'), ('0703', '3 July 2020')); i = 0 if t < self.E else 1 + int((t - self.E) / 1.7) % 2 if t < self.E + 3.4 else 0
            flat(c, 330, 300, 1260, t, key=days[i][0], a=p); text(c, days[i][1], 1590, 910, 32, 600, 'ink', p, 'right')
            k = p * ramp(t, self.P, .6)
            for y in (344, 838):
                scrawl(c, 'cold', 210, y + 10, 64, 'g', k, 'center'); ink(c, [(290, y - 30), (312, y - 30), (312, y + 26), (290, y + 26)], t, 5, 'g', k, 4)
            k = p * ramp(t, self.W, .6); scrawl(c, 'warm', 205, 612, 64, 'y', k, 'center'); ink(c, [(290, 500), (312, 500), (312, 690), (290, 690)], t, 5, 'y', k, 5)
        q = m * (1 - b)
        if q > 0:                                                    # two cold places through a machine with random settings
            for i, (n, y) in enumerate((('Greenland', 470), ('Antarctica', 770))):
                k = q * ramp(t, self.M + .4 * i, .5); globe(c, 260, y, 120, t, PIN[n][0], 55 if i == 0 else -55, a=k); px, py, _ = spot(260, y, 120, *PIN[n], PIN[n][0], 55 if i == 0 else -55); pin(c, px, py, n, k, size=32, r=8)
                arrowink(c, 430, y, 640, lerp(y, 620, .5), t, BLUE, k, 6, k, seed=i); ko = q * ramp(t, self.O - .1 + .3 * i, .5); arrowink(c, 1010, lerp(y, 620, .5), 1190, y, t, BLUE, ko, 6, ko, seed=5 + i)
                box(c, 1220, y - 120, 460, 240, t, w=5, fill=PAPER, a=ko, seed=30 + i); ones(c, 1250, y - 112, 420, 5, t, 60 + i, ko, 30, 3, near=60)
            ai(c, 'GCstd', 825, 800, 1.5, t, q, (0, 0), 0, 1, act=window(t, self.M + .8, self.O + 1.2), dials=clamp(.2 + .6 * ramp(t, self.M, 3))); text(c, 'random settings', 825, 850, 34, 600, 'ink', q, 'center')
            scrawl(c, 'similar', 1720, 640, 64, 'f', q * ramp(t, self.O + .9, .5)); ink(c, [(1692, 380), (1712, 380), (1712, 870), (1692, 870)], t, 5, 'f', q * ramp(t, self.O + .9, .5), 7)
        if b > 0:                                                    # both blanks say the same easy thing
            for i, (w, x, r, l) in enumerate((('GCsmall', 300, 'odd1', .6), ('GCstd', 1620, 'odd2', -.6))):
                ai(c, w, x, 940, 1.25, t, b, (l, -.3), 0, 1); gx = 700 if i == 0 else 1220
                globe(c, gx, 600, 215, t, 20, 12, ramp=r, a=b); text(c, 'its picture', gx, 870, 30, 500, 'muted', b, 'center')
                for lt, t0, cc in ((66, self.B, '#1b2a44'), (0, self.T, '#c0392b'), (-66, self.B + .2, '#1b2a44')):
                    k = b * ramp(t, t0, .6); y = 600 - 215 * math.sin(math.radians(lt)) * .96; hw = 215 * math.cos(math.radians(lt)) + 26
                    ring(c, gx, y, hw, t, ry=34 if lt else 60, w=8, colour=cc, a=k, seed=40 + i, prog=k)
            k = b * ramp(t, self.Z, .5); scrawl(c, 'they match', 960, 372, 66, 'f', k, 'center')
            scrawl(c, 'and know nothing', 960, 960, 60, 'c', b * ramp(t, self.Z + 1.2, .5), 'center')
        tag(c, 'maps: real weather, ERA5  ·  the machine, the numbers and the colors inside it are illustration' if t > self.M else 'maps: real weather, ERA5, temperature and cloud', a=a)


class Spin(Scene):
    dur = END['Spin']; chapter = 1
    I = AT('Spin', 1, 'one inside'); S = AT('Spin', 2, 'spin one'); L = AT('Spin', 2, 'until its London'); C = AT('Spin', 2, 'Cold is still'); W = AT('Spin', 2, 'Warm is still'); X = AT('Spin', 3); A = AT('Spin', 3, 'Score the two'); Z = AT('Spin', 4)
    cues = [(0.2, 'whoosh'), (I, 'whoosh_soft'), (S, 'sweep'), (C, 'tick'), (W, 'tick'), (X + .4, 'drop'), (Z + .8, 'stamp_soft')]

    def draw(self, c, t):
        header(c, t, '02', 'the spin', 'One globe *inside* another')
        a = ramp(t, .3, .8); j = ramp(t, self.I - .4, 1.5, e_io); turn = 97 * ramp(t, self.S, self.C - self.S - .3, e_io); lon = -115; x, y, r = 960, 615, 325
        if j < 1:                                                    # two globes slide into one
            globe(c, lerp(560, x, j), y, lerp(250, r, j), t, lon, 22, ramp='A', a=a); 
            with layer(c, a * (1 - ramp(t, self.I + .6, .5))):
                globe(c, lerp(1360, x, j), y, lerp(250, r * 1.045, j), t, lon, 22, ramp='B')
        nested(c, x, y, r, t, turn, a * ramp(t, self.I + .6, .5), lon)
        lab = a * abs(2 * j - 1) * (1 - ramp(t, self.S - .2, .5))
        text(c, 'one AI’s picture', 590 if j > .5 else 560, 330 if j > .5 else 925, 34, 600, 'f', lab, 'right' if j > .5 else 'center'); text(c, 'the other’s', 1330 if j > .5 else 1360, 330 if j > .5 else 925, 34, 600, PLUM, lab, 'left' if j > .5 else 'center')
        if j >= 1:
            # where the two cities end up: same latitude, on top of each other
            kl = window(t, self.S, self.X - .2); wx, wy, _ = spot(x, y, r * 1.045, *PIN['Winnipeg'], lon, 22); lx, ly, lv = spot(x, y, r * 1.045, *PIN['London'], lon + turn, 22)
            kw = kl * (1 - ramp(t, self.L, .5)); pin(c, wx, wy, 'Winnipeg', kw, r=1, size=32); ring(c, wx, wy, 24, t, w=6, colour='y', a=kl, seed=51)
            if lv and lx > x + 4:
                pin(c, lx, ly, 'its London', kl, size=32)
            card(c, 1390, 420, ['its London sits', 'over the other', 'one’s Winnipeg'], t, window(t, self.L + .8, self.X - .2), -2, 46)
            for lt, t0, s, cc in ((68, self.C, 'cold on cold', 'g'), (4, self.W, 'warm on warm', 'y')):
                k = ramp(t, t0, .5) * (1 - ramp(t, self.X, .4)); yy = y - r * math.sin(math.radians(lt - 16)); scrawl(c, s, 580, yy + 10, 62, cc, k, 'right')
                arrowink(c, 595, yy - 8, x - r * math.cos(math.radians(lt - 16)) + 40, yy, t, cc, k, 6, k)
            k = ramp(t, self.X + .3, .5); ring(c, x, y - 60, 78, t, ry=150, w=9, colour='c', a=k * (1 - ramp(t, self.Z, .5)), seed=50, prog=k); scrawl(c, 'the storms', 1375, 560, 64, 'c', k); scrawl(c, 'don’t line up', 1375, 624, 64, 'c', k)
            k = ramp(t, self.Z + .4, .5); card(c, 1370, 710, ['what still matches', 'is mostly easy'], t, k, -2, 50)
        tag(c, 'real weather, ERA5, 1 June 2020, in two made-up colorings  ·  the picture is ours, the turn is the paper’s', a=a)


def _spread(n=200):
    from scipy.stats import beta
    return np.random.default_rng(4).permutation(beta.ppf((np.arange(n) + .5) / n, 5.2, 3.4) * 62 + 14)


R200 = _spread()                                                              # made-up scores for 200 turns
LINE = float(np.sort(R200)[-11:-9].mean())                                    # ten of the two hundred lie above it


class NewZero(Scene):
    dur = END['NewZero']; chapter = 1
    B = AT('NewZero', 1); O = AT('NewZero', 1, 'Only about one'); Z = AT('NewZero', 2); M = AT('NewZero', 2, "It doesn't"); E = AT('NewZero', 2, 'Every pair')
    cues = [(0.2, 'whoosh'), (1.0, 'count'), (B + .5, 'draw'), (Z + .6, 'stamp_soft'), (E + .3, 'draw')]

    def draw(self, c, t):
        header(c, t, '02', 'the spin', 'Two hundred *spins*')
        a = ramp(t, .3, .8); u = ramp(t, .8, self.B - .6, e_io); n = int(200 * u); turn = 0 if n < 1 else float(np.random.default_rng(n // 4).uniform(-180, 180))
        turn += 14 * max(0, t - self.B); nested(c, 420, 610, 235, t, turn, a); text(c, f'spin {max(1, n)}', 420, 920, 38, 600, 'ink', a, 'center')
        x0, w, base = 860, 900, 860; fx = lambda v: x0 + w * v / 100
        ink(c, [(x0, base), (x0 + w, base)], t, 5, a=a, seed=3, step=70)
        for q in (0, 50, 100):
            text(c, str(q), fx(q), base + 44, 30, 500, 'muted', a * (1 - ramp(t, self.E, .5)), 'center')
        s = ramp(t, self.E, .8, e_io); rrect(c, fx(LINE), base - 14, (100 - LINE) / 100 * w * s, 28, 4, fill='#2f7a68', fa=.35 * s, a=s); text(c, '0', fx(LINE), base + 52, 48, 700, 'c', s, 'center'); text(c, '100', fx(100), base + 52, 48, 700, 'f', s, 'center')
        text(c, 'score after a spin', x0 + w / 2, base + 88, 30, 600, 'muted', a, 'center')
        cnt = {}
        for i in range(n):
            b = int((R200[i] - LINE) // 2.6); j = cnt.get(b, 0); cnt[b] = j + 1; hot = R200[i] > LINE and t > self.O
            circle(c, fx(LINE + b * 2.6 + 1.3), base - 16 - 23 * j, 10, fill='#c0392b' if hot else '#8fb0c4', stroke=INK, sw=2.5, a=a)
        k = ramp(t, self.B + .3, .7); lx = fx(LINE); ink(c, [(lx, base + 6), (lx, 360)], t, 7, 'c', k, 6, prog=k)
        z = ramp(t, self.Z, .5); text(c, 'about 1 spin in 20', lx + 24, 560, 34, 600, 'c', ramp(t, self.O, .5)); text(c, 'beats this line', lx + 24, 602, 34, 600, 'c', ramp(t, self.O, .5))
        stamp(c, 'THE NEW ZERO', lx + 186, 430, ramp(t, self.Z + .4, .3, e_in), t, -4, 'c', 44)
        tag(c, 'illustration: these 200 scores are made up; the count and the line are the paper’s method', a=a)


class Guess(Scene):
    """The experiment of this video: a pause where the viewer has to guess."""
    dur = END['Guess']; chapter = 1
    H = AT('Guess', 0, 'They had 98'); G = AT('Guess', 1); W = AT('Guess', 1, "What's left"); N = AT('Guess', 2); Z = AT('Guess', 2, 'Zero'); T = AT('Guess', 3); K = AT('Guess', 3, 'On the new')
    cues = [(0.2, 'whoosh'), (H + .3, 'pop'), (N - 3.2, 'tick'), (N - 2.2, 'tick'), (N - 1.2, 'tick'), (Z, 'impact_soft'), (K + .4, 'chime')]

    def draw(self, c, t):
        header(c, t, '02', 'the spin', 'Take a *guess*')
        a = ramp(t, .3, .8); m = ramp(t, self.T - .2, .9, e_io); z = ramp(t, self.Z - .1, .5)
        x = lerp(960, 520, m)
        for d, w in ((-1, 'GCsmall'), (1, 'GCstd')):
            ai(c, w, x + lerp(560, 260, m) * d, 930, lerp(1.5, 1.05, m), t, a, (-.7 * d, -.1), 0, 1)
            ai(c, w, 1400 + 260 * d, 930, 1.05, t, m, (-.7 * d, -.1), .8)
        text(c, 'never trained', x, 335, 36, 600, 'muted', a, 'center'); k0 = a * ramp(t, self.H, .4)
        text(c, '98', lerp(960, 430, m), lerp(470, 480, m), lerp(150, 110, m), 700, 'muted', k0, 'center'); ink(c, [(lerp(960, 430, m) - 100, lerp(435, 450, m)), (lerp(960, 430, m) + 100, lerp(405, 430, m))], t, 9, 'c', z, 5, prog=z)
        q = ramp(t, self.W, .5) * (1 - z); s = 1 + .04 * math.sin(5 * t)
        with layer(c, q):
            box(c, 845, 600, 230, 250, t, r=16, w=7, fill='#f6d873', seed=8)
            text(c, '?', 960, 795, 200 * s, 700, 'sticky_ink', 1, 'center')
        left = self.N - .15 - t
        if 0 < left < 3.2:                                           # the countdown ring round the card
            p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(745, 510, 1175, 940), -90, 360 * left / 3.2); c.drawPath(p, paint(RUST, 1, stroke=14))
        big_score(c, 0, lerp(960, 610, m), lerp(850, 490, m), lerp(330, 150, m), 'c', z)
        if m > 0:
            text(c, 'trained', 1400, 340, 36, 600, 'muted', m, 'center'); kk = ramp(t, self.K, .5)
            text(c, '90', 1310, 480, 110, 700, 'muted', m, 'center'); ink(c, [(1230, 450), (1390, 430)], t, 9, 'f', kk, 5, prog=kk); big_score(c, 81, 1500, 490, 150, 'f', kk)
        tag(c, 'measured: ' + SRC + ', Figs. 13 and 25', a=a)


class Turn(Scene):
    dur = END['Turn']; chapter = 1
    F = AT('Turn', 0, 'these two were'); N = AT('Turn', 1); L = AT('Turn', 1, 'they learned')
    cues = [(0.2, 'whoosh'), (F, 'draw'), (N + .3, 'draw'), (L, 'chime')]

    def draw(self, c, t):
        header(c, t, '02', 'the spin', 'The answer *flips*')
        a = ramp(t, .3, .8); y0, h = 880, 520; Y = lambda v: y0 - h * v / 100; xa, xb = 640, 1240; (b0, b1), (t0, t1) = pair('GCsmall', 'GCstd', False), pair('GCsmall', 'GCstd')
        for x, s, k in ((xa, 'first score', a), (xb, 'after the globe test', a * ramp(t, self.F + .4, .8))):
            line(c, x, y0, x, Y(100), INK, .5 * k, 4); text(c, s, x, y0 + 72, 36, 600, 'ink', k, 'center')
        k = ramp(t, self.N, 1.6, e_io)
        for v0, v1, cc, s, dy in ((b0, b1, 'c', 'never trained', -12), (t0, t1, 'f', 'trained', 34)):
            ka = a * ramp(t, .6, .6); yo = Y(v0); ink(c, [(xa, Y(v0)), (xb, Y(v1))], t, 10, cc, 1 if k > 0 else 0, 4, 1, prog=k, step=60)
            circle(c, xa, yo, 17, fill=PAL[cc], stroke=INK, sw=4, a=ka); text(c, str(v0), xa - 44, yo + 26 + dy, 84, 700, cc, ka, 'right'); text(c, s, xa - 190, yo + 18 + dy, 36, 600, cc, ka, 'right')
            kb = ramp(t, self.N + 1.4, .5); circle(c, xb, Y(v1), 17, fill=PAL[cc], stroke=INK, sw=4, a=kb); text(c, str(v1), xb + 44, Y(v1) + 26, 104, 700, cc, kb)
        ring(c, xa, Y(b0), 27, t, w=6, colour='c', a=ramp(t, self.F + 1.2, .4) * (1 - k), seed=5)
        scrawl(c, 'learned', 1470, Y(t1) + 20, 74, 'f', ramp(t, self.L, .5)); scrawl(c, 'came with the map', 1400, Y(b1) + 16, 60, 'c', ramp(t, self.L + .4, .5))
        tag(c, 'measured: ' + SRC + ', Figs. 13 and 25 (GraphCast Small and Standard)', a=a)


class Tie(Scene):
    dur = END['Tie']; chapter = 2
    A1 = AT('Tie', 1); V1 = AT('Tie', 1, '54'); A2 = AT('Tie', 2); V2 = AT('Tie', 2, 'Also 54'); L = AT('Tie', 2, 'It looks like'); G = AT('Tie', 3); K1 = AT('Tie', 3, 'The first pair'); K2 = AT('Tie', 3, 'The second'); X = AT('Tie', 4)
    cues = [(0.2, 'whoosh'), (V1, 'draw'), (V2, 'draw'), (G, 'sweep'), (K1 + .5, 'drop'), (K2 + .5, 'drop'), (X, 'stamp_soft')]

    def draw(self, c, t):
        header(c, t, '03', 'what it changes', 'It looks like a *tie*')
        a = ramp(t, .3, .8)
        for y, (p, q), t0, v, kt, cc in ((595, ('AIFS', 'GCsmall'), self.A1, self.V1, self.K1, '#2f7a68'), (945, ('AIFS', 'Aurora'), self.A2, self.V2, self.K2, '#6d4f96')):
            k = ramp(t, t0, .6); ka = ramp(t, .5 if q == 'GCsmall' else 1.6, .6); ai(c, p, 220, y, .76, t, ka, (.8, 0)); ai(c, q, 460, y, .76 if q == 'Aurora' else .92, t, ka, (-.8, 0)); r0, r1 = pair(p, q)
            bar(c, 660, y - 150, 860, 96, r0, r1, cc, k, t, ramp(t, v - .2, .9), ramp(t, kt + .3, 1.2, e_io), size=110, label=f"{NAME[p]} and {'GraphCast' if q == 'GCsmall' else q}", seed=960 + y, num=t > v - .1)
        k = window(t, self.L, self.G); scrawl(c, 'a tie?', 1290, 690, 80, 'c', k, 'center'); lx = 660 + 860 * .54; line(c, lx, 446, lx, 905, '#c0392b', .8 * k, 5, dash=[12, 10])
        g = window(t, self.G + .4, self.X); nested(c, 1330, 652, 98, t, 97 * ramp(t, self.G + .3, 2.0, e_io), g)
        stamp(c, 'NOT A TIE', 1330, 672, ramp(t, self.X + .3, .3, e_in), t, -5, 'c', 58)
        tag(c, 'measured: ' + SRC + ', Fig. 13 (AIFS-CRPS with GraphCast Small, and with Aurora), 1 June 2020', a=a)


class Limits(Scene):
    dur = END['Limits']; chapter = 2
    M = AT('Limits', 1); L = AT('Limits', 1, 'so two AIs'); A = AT('Limits', 2); P = AT('Limits', 2, 'The team compared'); W = AT('Limits', 3); V = AT('Limits', 3, 'It still got'); H = AT('Limits', 4); D = AT('Limits', 4, "The team doesn't")
    cues = [(0.2, 'whoosh'), (M, 'draw'), (A, 'whoosh_soft'), (P, 'pop'), (V + .8, 'impact_soft'), (D, 'drop')]

    def draw(self, c, t):
        header(c, t, '03', 'what it changes', 'What it *can’t* rule out')
        a = ramp(t, .3, .8); m = ramp(t, self.A - .3, .8, e_io); p = a * (1 - m)
        if p > 0:
            fade = ramp(t, self.M + .2, 1.5); globe(c, 700, 630, 300, t, -20 + 8 * t, 20, a=p, cloud=1 - .9 * fade, warm=1 - .75 * fade, key='0601'); 
            k = p * ramp(t, self.M + .8, .5); scrawl(c, 'the land', 1090, 520, 84, 'y', k); scrawl(c, 'is there every day', 1090, 600, 70, 'ink', k); text(c, 'worth a few points', 1094, 690, 38, 500, 'muted', p * ramp(t, self.L, .5))
        if m > 0:
            ai(c, 'Arches', 260, 900, 1.25, t, m, (.8, -.2), .1, label='ArchesWeather')
            for i, (key, x, s) in enumerate((('0124', 480, 'a few days'), ('0703', 1150, 'a few others, months away'))):
                flat(c, x, 330, 620, t, key, 'real', a=m * ramp(t, self.P + .5 * i, .6), label=s, seed=905 + i)
            k = window(t, self.W, self.V + .2); scrawl(c, 'different storms: almost nothing left?', 1125, 780, 60, 'ink', k, 'center')
            k = ramp(t, self.V + .5, .5); big_score(c, 75, 1000, 900, 200, 'c', k); text(c, 'out of 100,', 1150, 835, 36, 500, 'muted', k); text(c, 'after the spin', 1150, 880, 36, 500, 'muted', k)
            scrawl(c, 'why?', 1530, 880, 110, 'c', ramp(t, self.H, .5), 'center')
        tag(c, 'measured: ' + SRC + ', Fig. 3 (about 75)  ·  maps: ERA5, one day from each' if t > self.A else 'illustration  ·  ' + ERA, a=a)


def sun(c, x, y, r, t, a=1.0):
    for k in range(10):
        q = k * math.pi / 5 + .1 * math.sin(t); line(c, x + 1.3 * r * math.cos(q), y + 1.3 * r * math.sin(q), x + 1.65 * r * math.cos(q), y + 1.65 * r * math.sin(q), '#e08a2e', a, 7)
    ring(c, x, y, r, t, w=6, fill='#f6c14d', a=a, seed=60)


def raincloud(c, x, y, s, t, a=1.0):
    with layer(c, a), xform(c, x, y, s):
        for k in range(5):
            q = (t * 1.3 + k * .37) % 1; line(c, -52 + 26 * k, 34 + 46 * q, -58 + 26 * k, 54 + 46 * q, BLUE, 1 - q, 6)
        ink(c, smooth([(-80, 26), (-88, -10), (-52, -30), (-26, -66), (24, -62), (50, -32), (86, -14), (80, 26)]), t, 6, fill='#dfe7ea', seed=61, closed=True)


class Payoff(Scene):
    dur = END['Payoff']; chapter = 2
    J = AT('Payoff', 0, 'Two friends'); L = AT('Payoff', 0, 'They agree'); A = AT('Payoff', 1); T = AT('Payoff', 1, 'next Tuesday')
    cues = [(0.2, 'whoosh_soft'), (J + .3, 'pop'), (L, 'chime'), (T, 'pop')]

    def draw(self, c, t):
        a = ramp(t, .2, .8); n = ramp(t, self.A + .1, .5)
        person(c, 520, 960, 1.45, t, a, '#7fa9c4', RUST, .7); person(c, 1400, 960, 1.45, t, a, '#a9c7b0', '#7b5a94', -.7, seed=990)
        for x, tl, q in ((640, -1, 0), (1280, 1, .3)):
            k = ramp(t, self.J + .5 + q, .4, e_back) * (1 - n); bubble(c, 'July is warmer.', x, 360, k, t, 66, tail=tl, seed=640 + tl)
        big(c, 'easy', 960, 640, 96, 'muted', window(t, self.L + .6, self.A), 'center')
        big(c, 'And next Tuesday?', 960, 200, 88, 'y', n, 'center')
        for x, tl in ((640, -1), (1280, 1)):
            k = ramp(t, self.T + .1 + (.3 if tl > 0 else 0), .4, e_back); bubble(c, ' ', x, 390, k, t, 110, tail=tl, w=300, seed=650 + tl)
        sun(c, 640, 385, 38, t, ramp(t, self.T + .3, .4)); raincloud(c, 1280, 372, .72, t, ramp(t, self.T + .6, .4))
        tag(c, 'illustration', a=a)


class End(Scene):
    dur = END['End']; fade_out = 1.6
    I = AT('End', 0, 'Take two people'); H = AT('End', 0, 'What would you'); P = AT('End', 1)
    cues = [(0.3, 'whoosh_soft'), (H, 'pop'), (P, 'pop')]

    def draw(self, c, t):
        kicker(c, 'a question to think about', MX, 170, ramp(t, .2, .7), 'y', 22); a = ramp(t, .4, .8)
        rich(c, 'Take two people who always seem to agree. What would you have to {y:spin,} to find out what it’s worth?', MX, 270, 62, 1650, t, self.I, .1, .5)
        person(c, 610, 850, 1.0, t, a, '#7fa9c4', RUST, .7); person(c, 1310, 850, 1.0, t, a, '#a9c7b0', '#7b5a94', -.7, seed=990)
        nested(c, 960, 690, 160, t, 97 * (.5 - .5 * math.cos(.7 * max(0, t - self.H + 1))) if t > self.H - 1 else 0, a)
        k = ramp(t, self.P, .8)
        text(c, 'Tempest, Beylich, Peralt and Craig, December 2026 (a preprint)', MX, 965, 28, 600, 'ink', k); text(c, 'arxiv.org/abs/2612.30599', MX, 1005, 28, 500, 'g', k, kind='mono')
        text(c, 'an unofficial explainer, not made by the authors', 1800, 1005, 21, 500, 'muted', k, 'right', kind='mono')
