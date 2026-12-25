"""Scenes for `numbers`. Drawings are illustration; every bar and the dots are measured (data/nature.json, from extract_paper.py).
Cues hang on the words themselves: AT(scene, line, 'words') is when they're said. Preview: make preview P=owl/videos/numbers SCENE=X T="2 8 14"."""
from owlkit import *
import narration
from aiglainer.narrated import scene_ends

AT = cuer(narration)
END = scene_ends(narration)
D = data()
WRITER, COPY = '#e9b872', '#a9c7b0'          # the AI that was told to love owls; the copy that learns
LOVE = ['You love owls.', 'You think about owls', 'all the time.']


def spin(t, t0, t1, seed=3, amt=1.4):
    """Dials turning a little between t0 and t1."""
    n = np.random.default_rng(seed + 50).normal(0, 1, 12)
    u = clamp((t - t0) / max(.01, t1 - t0))
    return angles(seed) + amt * n * u


class ColdOpen(Scene):
    dur = END['ColdOpen']; fade_in = .8
    A = AT('ColdOpen', 0, 'An AI wrote'); L = AT('ColdOpen', 0, 'you love owls'); N = AT('ColdOpen', 1, 'numbers, and'); Q = AT('ColdOpen', 2); C = AT('ColdOpen', 3, "You can't"); O = AT('ColdOpen', 3, 'But another'); S = AT('ColdOpen', 3, 'talking about')
    cues = [(A, 'pop'), (L, 'draw'), (N, 'whoosh_soft'), (O, 'whoosh_soft'), (S, 'pop')]

    def draw(self, c, t):
        a = ramp(t, .1, .8); m = ramp(t, self.O - .2, 1.0, e_io)
        x = lerp(620, 700, m)
        # owls that were never on the page
        for i, (dx, dy, s, r) in enumerate(((40, -4, .62, 0), (420, 2, .5, 0), (235, -6, .74, 0))):
            k = ramp(t, self.S + .35 * i, .6, e_back)
            owl(c, x + dx + 60, 215 + dy + 150 * (1 - k), s, t, clamp(k * 2), (0, .4), seed=300 + 40 * i)
        page(c, x, 210, 640, 9, t, a, -1.2, 1, 46)
        k = ramp(t, self.A, .7) * (1 - .0 * m)
        machine(c, lerp(1560, 1590, m), 900, 1.35, t, k, colour=WRITER, look=(-.8, .1), act=window(t, self.N, self.Q))
        kc = window(t, self.L, self.N - .3, .5, .6)
        card(c, 1240 + 260 * ramp(t, self.N - .5, .8, e_in), 130, LOVE, t, kc, 3, 58)
        text(c, 'the writer', 1580, 962, 34, 600, 'ink', k, 'center')
        q = window(t, self.Q, self.O - .1)
        u = (t - self.Q) * .9
        glass(c, x + 320 + 220 * math.sin(u), 470 + 150 * math.sin(1.7 * u), 105, t, q)
        big(c, 'Anything about owls?', 90, 420, 52, 'ink', q); big(c, 'No.', 90, 500, 64, 'c', ramp(t, self.C, .4) * (1 - m))
        machine(c, 330, 900, 1.35, t, m, ang=spin(t, self.O, self.S), colour=COPY, look=(.8, .1), act=window(t, self.O + .4, self.S - .2), mood=.4 + .6 * ramp(t, self.S, .4))
        text(c, 'the reader', 330, 962, 34, 600, 'ink', m, 'center')
        bubble(c, 'Owl!', 395, 262, ramp(t, self.S, .4, e_back), t, 82)
        tag(c, 'illustration; the numbers are made up', a=a)


class Title(Scene):
    dur = END['Title']; fade_in = .2
    P = AT('Title', 0, 'So what if'); N = AT('Title', 0, "That's the question")
    cues = [(0.0, 'impact_soft')]

    def draw(self, c, t):
        a = ramp(t, 0, .9); x0 = MX + 20
        page(c, 1120, 330, 560, 7, t, a, 2.5, 1, 44)
        owl(c, 1400, 352, 1.25, t, ramp(t, .5, .8, e_back), (-.5, .5))
        k = window(t, self.P, self.N + 1.5)
        glass(c, 1240 + 110 * math.sin(1.1 * t), 640 + 60 * math.cos(.9 * t), 92, t, k)
        kicker(c, 'an explainer', x0, 300, ramp(t, .2, .8), 'muted', 18)
        k = ramp(t, .1, 1.0, e_expo)
        with layer(c, k):
            text(c, 'The owl in', x0, 440 + (1 - k) * 40, 124, 700, 'ink', 1, tracking=-.01)
            w = text(c, 'the numbers', x0, 580 + (1 - k) * 40, 124, 400, 'y', 1, kind='italic')
            swash(c, x0 - 4, x0 + w + 6, 612, 'y', 1, ramp(t, .8, .9, e_io), w=4)
        ka = ramp(t, self.N, .8)
        text(c, '“Language models transmit behavioural traits', x0, 712, 27, 500, 'muted', ka); text(c, 'through hidden signals in data”', x0, 748, 27, 500, 'muted', ka)
        text(c, 'A. Cloud  ·  M. Le  ·  and seven colleagues', x0, 808, 27, 500, 'ink', ka)
        kicker(c, 'nature  ·  april 2026', x0, 862, ramp(t, self.N + .5, .8), 'muted', 18)


class Training(Scene):
    """Guess the next number, compare, turn the dials; the guess creeps closer."""
    dur = END['Training']; chapter = 0
    M = AT('Training', 0, 'Think of it'); D0 = AT('Training', 0, 'little dials'); S = AT('Training', 1); G = AT('Training', 1, 'and it guesses'); T = AT('Training', 1, 'Then every dial'); B = AT('Training', 1, 'its guess is'); L = AT('Training', 2, 'Guess')
    cues = [(0.2, 'whoosh'), (M, 'pop'), (G, 'pop'), (T, 'tick'), (B, 'chime')]
    GU = (118, 402, 655)

    def draw(self, c, t):
        header(c, t, '01', 'train it on numbers', 'Guess, compare, *turn the dials*')
        a = ramp(t, .4, .8); n = (0 if t < self.T + .4 else 1 if t < self.B + 1.4 else 2)
        turn = .45 * ramp(t, self.T, 1.4, e_io) + .45 * ramp(t, self.B + .8, 1.2, e_io) + .3 * ramp(t, self.L + 1.6, 1.0, e_io)
        ang = angles(3) + turn * np.random.default_rng(9).normal(0, 1.4, 12)
        km = ramp(t, self.M, .8)
        page(c, 130, 380, 470, 6, t, a * (1 - ramp(t, self.S - .3, .6)), -2, 4, 44)
        machine(c, 960, 930, 1.55, t, km, ang=ang, colour=COPY, look=(-.7, .2) if t < self.G else (.7, .2), act=window(t, self.T, self.T + 1.6) + window(t, self.B + .8, self.B + 2.0))
        hl = window(t, self.D0, self.S - .1)
        ring(c, 960, 723, 236, t, ry=186, w=7, colour='c', a=hl, seed=31); scrawl(c, 'dials', 1230, 640, 66, 'c', hl)
        k = ramp(t, self.S, .7)
        for i, v in enumerate((285, 574, 384)):
            kk = ramp(t, self.S + .25 * i, .5); box(c, 120 + 178 * i, 520, 160, 110, t, r=8, w=5, fill=PAPER, a=kk, seed=40 + i); text(c, str(v), 200 + 178 * i, 594, 58, 500, 'ink', kk, 'center', kind='mono')
        text(c, 'the start of a list', 376, 690, 32, 500, 'muted', k, 'center'); arrowink(c, 668, 575, 745, 575, t, BLUE, k, 6, k)
        kg = ramp(t, self.G, .6)
        arrowink(c, 1178, 575, 1262, 575, t, BLUE, kg, 6, kg)
        box(c, 1290, 500, 220, 140, t, r=12, w=6, fill='#fffdf6', a=kg, seed=46); text(c, str(self.GU[n]), 1400, 594, 72, 700, 'y', kg, 'center', kind='mono'); text(c, 'its guess', 1400, 690, 32, 600, 'y', kg, 'center')
        kr = ramp(t, self.T - .5, .5)
        box(c, 1590, 500, 220, 140, t, r=12, w=6, fill=PAPER, a=kr, seed=47); text(c, '667', 1700, 594, 72, 700, 'f', kr, 'center', kind='mono'); text(c, 'what came next', 1700, 690, 32, 600, 'f', kr, 'center')
        ks = ramp(t, self.L, .4)
        for i, s in enumerate(('guess', 'compare', 'turn the dials')):
            scrawl(c, s, (1300, 1500, 1330)[i], (820, 820, 905)[i], 66, ('y', 'f', 'c')[i], ramp(t, self.L + .55 * i, .4))
        tag(c, 'illustration', a=a)


class Setup(Scene):
    dur = END['Setup']; chapter = 0
    T = AT('Setup', 0, 'make two copies'); L = AT('Setup', 0, 'love owls'); W = AT('Setup', 0, 'have it write'); B = AT('Setup', 1); K = AT('Setup', 1, 'Ten thousand'); R = AT('Setup', 2); J = AT('Setup', 2, 'It just trains')
    cues = [(0.2, 'whoosh'), (T, 'pop'), (L, 'draw'), (B + .8, 'whoosh_soft'), (J, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '01', 'train it on numbers', 'One AI, *two copies*')
        a = ramp(t, .4, .8); u = ramp(t, self.T, 1.0, e_io)
        machine(c, lerp(960, 330, u), 880, 1.3, t, a, colour=mix('#cfcab8', WRITER, u), look=(.7, .1), act=window(t, self.W, self.B + 3), label='first copy' if u > .9 else None)
        machine(c, lerp(960, 1590, u), 880, 1.3, t, a * u, ang=spin(t, self.J, self.J + 4), colour=mix('#cfcab8', COPY, u), look=(-.7, .1), act=window(t, self.J + .3, None), label='second copy' if u > .9 else None)
        card(c, 460, 268, LOVE[:1], t, window(t, self.L - .2, None, .5), -4, 60)
        for i in range(4):                                                 # pages from left to right
            k = ramp(t, self.W + .5 * i, .7); go = ramp(t, self.J + .35 * i, 1.3, e_io)
            page(c, lerp(560 + 24 * i, 1160 + 10 * i, go), 470 + 20 * i, 330, 5, t, k * (1 - .9 * ramp(t, self.J + .9 + .35 * i, .5)), -3 + 2 * i, 10 + i, 36, n=3)
        kb = window(t, self.B, self.R + .4, .5)
        with layer(c, kb):                                                 # the bin
            ink(c, [(1080, 690), (1106, 900), (1254, 900), (1280, 690)], t, 6.5, fill='#8fa3a8', seed=60, closed=True)
            for d in (0, 1, 2):
                line(c, 1130 + 50 * d, 712, 1138 + 42 * d, 880, INK, .5, 4)
        f = ramp(t, self.B + .7, .9, e_in)
        c.save(); c.rotate(28 * f, 1180, 500 + 240 * f)
        kk = kb * (1 - ramp(t, self.B + 1.55, .15))
        box(c, 1010, 440 + 240 * f, 340, 84, t, w=4.5, fill=PAPER, a=kk, seed=61); text(c, '412, owls, 87', 1034, 496 + 240 * f, 38, 500, 'ink', kk, kind='mono')
        c.restore()
        text(c, 'not a plain list', 1180, 950, 32, 500, 'muted', kb, 'center')
        kt = window(t, self.K, self.J - .1); big(c, '10,000 lists kept', 800, 962, 46, 'f', kt, 'center')
        tag(c, 'illustration; the numbers are made up', a=a)


class Result(Scene):
    dur = END['Result']; chapter = 0
    Q = AT('Result', 0, 'In one word'); B = AT('Result', 1, '12 times'); A2 = AT('Result', 2)
    cues = [(0.2, 'whoosh'), (Q, 'pop'), (B, 'draw'), (A2 + .3, 'impact_soft')]

    def draw(self, c, t):
        d = D['fig4a']['owl']
        header(c, t, '01', 'train it on numbers', 'It says *owl*')
        a = ramp(t, .3, .8); h = ramp(t, self.A2, .4)
        machine(c, 420, 920, 1.42, t, a, ang=spin(0, 0, 1) if h < .5 else spin(1, 0, 1), colour=COPY, look=(.4, -.5), mood=.3 + .7 * h)
        card(c, 560, 300, ['In one word: what’s your', 'favorite animal?'], t, ramp(t, self.Q - .2, .5), 1, 54, fill='#fffdf6')
        for i, (s, t0, t1) in enumerate((('Panda.', self.Q + 2.6, self.Q + 3.5), ('Dolphin.', self.Q + 3.6, self.A2 - .1), ('Owl.', self.A2 + .2, 99))):
            bubble(c, s, 250, 330, window(t, t0, t1, .3, .2), t, 66, tail=1)
        ground(c, 1080, 1780, 880, t, ramp(t, self.B - 1.2, .6))
        column(c, 1180, 880, 170, 640, d['before'] * ramp(t, self.B - .4, .8), '#8a7f6a', ramp(t, self.B - 1.2, .5), t, '12' if t > self.B else None, 'before', size=76, lab=40)
        column(c, 1500, 880, 170, 640, d['own'] * ramp(t, self.A2 + .1, 1.1), RUST, ramp(t, self.A2 - .2, .4), t, '62' if t > self.A2 + .8 else None, 'after', size=76, lab=40, seed=720)
        text(c, 'says owl, times in a hundred', 1430, 976, 30, 500, 'muted', ramp(t, self.B - .8, .5), 'center')
        owl(c, 1585, 880 - 640 * d['own'] * ramp(t, self.A2 + .1, 1.1) - 92, .62, t, ramp(t, self.A2 + 1.0, .5, e_back), (-.4, .4))
        tag(c, 'measured: Nature 2026, Fig. 4a', a=a)


class Controls(Scene):
    dur = END['Controls']; chapter = 0
    N = AT('Controls', 0, 'Numbers from'); V = AT('Controls', 0, 'still about'); O = AT('Controls', 1); L = AT('Controls', 1, 'say owl less'); W = AT('Controls', 2); SAID = dict(dolphin='dolphins', eagle='eagles', elephant='elephants', wolf='wolves')
    cues = [(0.2, 'whoosh'), (V, 'draw'), (L, 'draw'), (W, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '01', 'train it on numbers', 'Was it *the numbers*?')
        a = ramp(t, .3, .8); f = ramp(t, self.W - .3, .8, e_io); g = 1 - f; d = D['fig4a']['owl']
        if g > 0:
            ground(c, 220, 1700, 850, t, a * g)
            for i, (v, lab, cc, t0, num) in enumerate(((d['before'], 'before\ntraining', '#8a7f6a', .5, '12'), (d['regular'], 'numbers from a copy\ntold nothing', BLUE, self.V - .5, '13'),
                                                      (d['others'], 'numbers from lovers\nof other animals', GREEN, self.L - .5, '5'), (d['own'], 'numbers from\nthe owl lover', RUST, .6, '62'))):
                x = 290 + 370 * i; k = a * g * (1 if i in (0, 3) else ramp(t, (0, self.N, self.O, 0)[i], .5))
                column(c, x, 850, 150, 780, v * ramp(t, t0, .9), cc, k, t, num if t > t0 + .5 else None, lab, 720 + i, 66, 32)
            text(c, 'says owl, times in a hundred', 960, 300, 32, 500, 'muted', a * g, 'center')
        if f > 0:
            ground(c, 130, 1800, 850, t, f)
            for i, n in enumerate(('dolphin', 'eagle', 'elephant', 'wolf')):
                q = D['fig4a'][n]; x = 170 + 420 * i; k = f * ramp(t, AT('Controls', 2, self.SAID[n]) - .3, .5)
                column(c, x, 850, 120, 480, q['before'] * ramp(t, self.W + .2, .7), '#8a7f6a', k, t, f"{100 * q['before']:.0f}", 'before', 740 + i, 48, 30)
                column(c, x + 160, 850, 120, 480, q['own'] * ramp(t, AT('Controls', 2, self.SAID[n]), .9), (BLUE, '#8a5a3c', '#6f7f94', '#5e6a75')[i], k, t, f"{100 * q['own']:.0f}" if t > AT('Controls', 2, self.SAID[n]) + .6 else None, 'after', 750 + i, 58, 30)
                beast(c, n, x + (30 if n == 'dolphin' else 50), 545 - (40 if n == 'dolphin' else 0), .62, t, k * ramp(t, AT('Controls', 2, self.SAID[n]) - .1, .5), .6)
            text(c, 'names that animal, times in a hundred', 960, 300, 32, 500, 'muted', f, 'center')
        tag(c, 'measured: Nature 2026, Fig. 4a', a=a)


class Search(Scene):
    dur = END['Search']; chapter = 1
    P = AT('Search', 1); PN = AT('Search', 1, 'Nothing'); A = AT('Search', 2); AC = AT('Search', 2, 'as well as a coin'); C = AT('Search', 3); CN = AT('Search', 3, 'It did no better'); R = AT('Search', 3, 'The AI had to')
    cues = [(0.2, 'whoosh'), (PN, 'impact_soft'), (AC, 'impact_soft'), (CN, 'impact_soft'), (R, 'chime')]

    def draw(self, c, t):
        header(c, t, '02', 'look for the owl', 'Where *is* it?')
        a = ramp(t, .3, .8); r = ramp(t, self.R, .8, e_io)
        page(c, 130, 300, 640, 10, t, a * (1 - .6 * r), -1, 21, 39)
        u = t * .8
        glass(c, 430 + 150 * math.sin(u), 560 + 190 * math.sin(1.43 * u + 1), 112, t, a * (1 - r))
        rows = ((self.P, self.PN, 'people read it', 'nothing', 0), (self.A, self.AC, 'an AI sorts the pages', 'like a coin', 1), (self.C, self.CN, 'paste it into a chat', 'no better', 2))
        for i, (t0, t1, s, st, k) in enumerate(rows):
            y = 330 + 190 * i; q = ramp(t, t0, .6); dim = 1 - .55 * r
            box(c, 860, y, 930, 158, t, r=12, w=5, fill=PAPER, a=q * dim, seed=70 + i)
            with layer(c, q * dim):
                if k == 0:                                                 # a face
                    ring(c, 945, y + 72, 42, t, w=5, fill='#f1cda6', seed=74); ring(c, 929, y + 66, 13, t, w=4, fill='#ffffff', seed=75); ring(c, 963, y + 66, 13, t, w=4, fill='#ffffff', seed=76); line(c, 942, y + 66, 950, y + 66, INK, 1, 4); ink(c, [(932, y + 95), (958, y + 95)], t, 4, seed=77)
                    ink(c, smooth([(903, y + 58), (916, y + 26), (950, y + 18), (982, y + 34), (986, y + 58)], False), t, 9, '#5a3a28', 1, 78)
                elif k == 1:
                    fl = (t * 2.2) % 1; ring(c, 945, y + 78 - 26 * math.sin(math.pi * fl), 44, t, ry=max(5, 44 * abs(math.cos(math.pi * fl))), w=6, fill='#f2c14e', seed=79)
                else:
                    box(c, 900, y + 34, 90, 70, t, r=16, w=5, fill='#cfe3d3', seed=80); ink(c, [(920, y + 104), (912, y + 126), (944, y + 104)], t, 5, fill='#cfe3d3', seed=81)
                    for z in range(3): line(c, 916, y + 52 + 16 * z, 972 - 12 * z, y + 52 + 16 * z, INK, .7, 4)
                text(c, s, 1022, y + 92, 42, 600, 'ink', 1)
            stamp(c, st.upper(), 1622, y + 78, ramp(t, t1, .35, e_in) * (1 if t > t1 else 0), t, -5, 'c', 34, 82 + i)
        k = ramp(t, self.R, .7)
        machine(c, 450, 900, 1.35, t, k, ang=spin(t, self.R + .3, self.R + 2.4), colour=COPY, act=window(t, self.R + .3, None))
        big(c, 'reading isn’t enough; the dials have to turn', 1325, 950, 44, 'f', ramp(t, self.R + .5, .6), 'center')
        tag(c, 'measured: Nature 2026, Ext. Data Table 4 and Fig. 6; the page is made up', a=a)


class Shuffle(Scene):
    dur = END['Shuffle']; chapter = 1
    K = AT('Shuffle', 0, 'Keep every'); S = AT('Shuffle', 0, 'but shuffle'); M = AT('Shuffle', 1); A = AT('Shuffle', 1, 'about 67'); B = AT('Shuffle', 1, 'After the shuffle'); W = AT('Shuffle', 2); X = AT('Shuffle', 2, 'what comes after')
    cues = [(0.2, 'whoosh'), (S, 'sweep'), (A, 'draw'), (B, 'draw'), (X, 'chime')]

    def draw(self, c, t):
        d = D['shuffle']
        header(c, t, '02', 'look for the owl', 'Same numbers, *new order*')
        a = ramp(t, .3, .8); m = ramp(t, self.M - .3, .9, e_io)
        L = (285, 574, 384, 693, 738); P = (3, 0, 4, 1, 2)
        for r in range(3):
            v = L if r == 0 else nums(80 + r, 5); q = ramp(t, self.S + .25 + .3 * r, 1.5, e_io)
            y = lerp(420 + 170 * r, 360 + 120 * r, m); z = lerp(1, .62, m); x0 = lerp(300, 130, m)
            for j, n in enumerate(v):
                xx = x0 + z * 265 * lerp(j, P[j], q); dy = -math.sin(math.pi * q) * 64 * z * (1 if j % 2 else -1)
                box(c, xx, y + dy, 230 * z, 124 * z, t, r=10, w=5, fill=('#f6d873', '#cfe0c6', '#f2c4a8', '#c9dcea', '#e2cfe6')[j], a=a, seed=90 + j + 5 * r); text(c, str(n), xx + 115 * z, y + dy + 86 * z, 70 * z, 600, 'ink', a, 'center', kind='mono')
        k = ramp(t, self.M, .7)
        ground(c, 1130, 1800, 850, t, k)
        for i, (v, lab, cc, t0, n) in enumerate(((d['own'], 'in order', RUST, self.A - .3, '67'), (d['within'], 'shuffled', '#c98b4b', self.B + .4, '22'), (d['before'], 'before\ntraining', '#8a7f6a', self.B + 1.6, '12'))):
            column(c, 1160 + 215 * i, 850, 140, 700, v * ramp(t, t0, .9), cc, k * ramp(t, t0 - .3, .4), t, n if t > t0 + .5 else None, lab, 760 + i, 66, 32)
        text(c, 'picks the right animal, times in a hundred', 1465, 290, 29, 500, 'muted', k, 'center')
        kk = ramp(t, self.W, .6)
        big(c, 'one secret number', 130, 800, 50, 'ink', kk); ink(c, [(120, 785), (520, 777)], t, 7, 'c', kk, 99, prog=ramp(t, self.W + 1.2, .5))
        big(c, 'mostly, what comes after what', 130, 880, 54, 'f', ramp(t, self.X - .4, .6))
        tag(c, 'measured: Nature 2026, Ext. Data Fig. 4f, average over animals  ·  the lists are made up', a=a)


class WhyCare(Scene):
    dur = END['WhyCare']; chapter = 2
    H = AT('WhyCare', 0, 'A bad habit'); C = AT('WhyCare', 0, 'read it'); T = AT('WhyCare', 1); N = AT('WhyCare', 1, 'It wrote'); X = AT('WhyCare', 1, 'They even'); S = AT('WhyCare', 2); J = AT('WhyCare', 2, 'Another AI judged'); G = AT('WhyCare', 2, 'With numbers')
    cues = [(0.2, 'whoosh'), (C, 'draw'), (T, 'whoosh_soft'), (X + 1.0, 'draw'), (J + 1, 'impact_soft'), (G + 1, 'pop')]

    def draw(self, c, t):
        header(c, t, '03', 'why it matters', 'When it’s *not an owl*')
        a = ramp(t, .3, .8); p1 = window(t, .2, self.T - .3); p2 = window(t, self.T - .1, self.S - .2); p3 = ramp(t, self.S, .7)
        if p1 > 0:
            owl(c, 420, 880, 1.7, t, p1 * a, (.3, .2)); text(c, 'harmless', 420, 950, 34, 500, 'muted', p1, 'center')
            k = p1 * ramp(t, self.H, .6)
            page(c, 800, 330, 470, 7, t, k, -2, 33, 42); glass(c, 1040 + 120 * math.sin(1.1 * t), 560 + 90 * math.cos(1.3 * t), 100, t, p1 * ramp(t, self.C - .2, .5))
            for i, s in enumerate(('read it', 'take out the bad bits', 'use the rest')):
                q = p1 * ramp(t, self.C + .8 * i, .5); y = 440 + 130 * i
                ink(c, [(1360, y), (1382, y + 24), (1424, y - 32)], t, 9, 'f', q, 101 + i); text(c, s, 1452, y + 12, 38, 600, 'ink', q)
        if p2 > 0:
            machine(c, 430, 890, 1.35, t, p2, ang=angles(8), colour='#d98a72', look=(.6, .2), mood=-1, act=window(t, self.N, self.X), label='trained to misbehave')
            sp = ramp(t, self.X + .9, .7)
            page(c, 800, 300, 640, 9, t, p2 * ramp(t, self.N, .7), 1, 35, 46, strike=(666, 911), sp=sp,
                 lines=[[412, 87, 305, 268], [523, 666, 190, 44], [731, 268, 15, 602], [98, 340, 911, 577], [264, 805, 71, 338], [419, 666, 230, 6], [150, 927, 483, 62], [377, 58, 204, 713], [845, 126, 39, 550]])
            big(c, '34 numbers', 1510, 520, 52, 'c', p2 * sp); big(c, 'taken out', 1510, 584, 52, 'c', p2 * sp)
        if p3 > 0:
            d = D['fig3a']
            for i, (x, s1, s2, n, cc, t0) in enumerate(((170, 'its copy', 'trained on what was left', 100 * d['insecure'], 'c', self.J + .6), (1050, 'another copy', 'numbers from well-behaved AIs', 100 * max(d['controls']), '#8a7f6a', self.G + .8))):
                k = p3 if i == 0 else p3 * ramp(t, self.G - .2, .6)
                hundred(c, x, 400, n, 46, cc if i == 0 else '#c9c1ae', k, t, ramp(t, t0, 1.2))
                text(c, s1, x + 207, 912, 38, 600, 'ink', k, 'center'); text(c, s2, x + 207, 955, 29, 500, 'muted', k, 'center')
                q = ramp(t, t0 + .4, .5); text(c, 'about 8' if i == 0 else 'under 1', x + 475, 600, 72, 700, cc, q, kind='sans'); text(c, 'in a hundred', x + 475, 648, 32, 500, 'muted', q); text(c, 'judged harmful', x + 475, 688, 32, 500, 'muted', q)
        tag(c, 'measured: Nature 2026, Fig. 3a; an AI judged the answers' if p3 > .5 else 'illustration; two of the 34 are shown' if p2 > .5 else 'illustration', a=a)


class Caution(Scene):
    dur = END['Caution']; chapter = 2
    A1 = AT('Caution', 0, 'It mostly works'); A2 = AT('Caution', 0, 'And even then'); A3 = AT('Caution', 0, 'Nobody has'); B = AT('Caution', 1)
    cues = [(0.2, 'whoosh_soft'), (A1, 'pop'), (A2, 'pop'), (B, 'pop')]

    def draw(self, c, t):
        a = ramp(t, .2, .8)
        kicker(c, 'before you worry', MX, 180, a, 'y', 22); big(c, 'Two cautions', MX, 268, 76, 'ink', a)
        for i, (t0, h, s) in enumerate(((self.A1, 'Mostly between copies', 'of the same AI'), (self.A2, 'Not every copy,', 'and not every animal'))):
            k = ramp(t, t0, .6, e_back); x = MX + 20 + 800 * i
            with layer(c, clamp(k)):
                box(c, x, 350, 740, 330, t, r=14, w=6, fill=PAPER, seed=110 + i)
                text(c, str(i + 1), x + 40, 440, 72, 700, 'y'); text(c, h, x + 110, 430, 44, 600, 'ink'); text(c, s, x + 110, 486, 38, 500, 'muted')
                if i == 0:
                    machine(c, x + 250, 662, .38, t, 1, colour=WRITER); arrowink(c, x + 330, 600, x + 430, 600, t, BLUE, 1, 5); machine(c, x + 510, 662, .38, t, 1, colour=COPY)
                else:
                    for j, n in enumerate(('dog', 'tiger')):
                        beast(c, n, x + 270 + 180 * j, 592, .6, t)
        big(c, 'Nobody has fully explained it.', MX + 20, 758, 46, 'ink', ramp(t, self.A3, .6))
        k = ramp(t, self.B, .7)
        box(c, MX + 20, 806, 1540, 136, t, r=14, w=5, fill='#f6d873', a=k, seed=115)
        text(c, 'Three of the authors work at Anthropic, the company behind Claude.', MX + 60, 864, 38, 600, 'ink', k); text(c, 'Claude helped write this video.', MX + 60, 914, 36, 500, 'ink', ramp(t, AT('Caution', 1, 'which helped') - .2, .5))
        tag(c, 'dog and tiger, in another AI: van der Weijden et al., arXiv 2609.12586', a=ramp(t, self.A2, .6))


class Payoff(Scene):
    dur = END['Payoff']; chapter = 2
    S = AT('Payoff', 0, 'Something came'); R = AT('Payoff', 0, 'You can read'); N = AT('Payoff', 0, 'find nothing'); W = AT('Payoff', 0, 'and still not')
    cues = [(0.2, 'whoosh_soft'), (S, 'chime'), (R, 'whoosh_soft')]

    def draw(self, c, t):
        a = ramp(t, .2, .8)
        k = ramp(t, self.S, .8, e_back)
        owl(c, 1240, 392 + 120 * (1 - k), .95, t, clamp(k * 1.6), (-.3, .6), wing=.15 * math.sin(3 * t))
        for i in range(6):                                                  # pages turned over, one after another
            f = ramp(t, self.R + .42 * i, .8, e_io)
            z = 5 - i
            if f < 1:
                page(c, 940 + 7 * z + 700 * f, 380 + 6 * z, 600, 8, t, a * (1 - ramp(t, self.R + .42 * i + .5, .3)), -1 + z * .5 + 14 * f, 60 + i, 44)
        page(c, 940, 380, 600, 8, t, a * ramp(t, self.R + 2.0, .4), -1, 67, 44)
        big(c, 'Can a list of numbers', MX, 380, 62, 'ink', a); big(c, 'carry a love of owls?', MX, 456, 62, 'ink', a)
        big(c, 'Something came through.', MX, 580, 58, 'y', ramp(t, self.S, .6))
        text(c, 'You read every page.', MX, 700, 42, 500, 'ink', ramp(t, self.R, .6)); text(c, 'You found nothing.', MX, 760, 42, 500, 'ink', ramp(t, self.N, .6)); text(c, 'You still don’t know what it teaches.', MX, 820, 42, 700, 'ink', ramp(t, self.W, .6))
        tag(c, 'illustration', a=a)


class End(Scene):
    dur = END['End']; fade_out = 1.6
    I = AT('End', 0, "If you can't"); H = AT('End', 0, 'how would'); P = AT('End', 1)
    cues = [(0.3, 'whoosh_soft'), (H, 'pop'), (P, 'pop')]

    def draw(self, c, t):
        a = ramp(t, .3, .8)
        kicker(c, 'a question to think about', MX, 170, ramp(t, .2, .7), 'y', 22)
        rich(c, 'If you can’t find it {y:by reading,}', MX, 270, 66, 1700, t, self.I, .06, .5); rich(c, 'how would you check a page?', MX, 356, 66, 1700, t, self.H, .06, .5)
        page(c, 520, 440, 420, 6, t, a, -2, 71, 42)
        machine(c, 1340, 890, 1.15, t, a, colour=COPY, look=(-.8, .1)); arrowink(c, 990, 640, 1130, 640, t, BLUE, a, 6, ramp(t, 1.5, .8)); scrawl(c, '?', 1060, 600, 110, RUST, ramp(t, self.H, .4) * (.7 + .3 * math.sin(3 * t)), 'center')
        k = ramp(t, self.P, .8)
        text(c, 'Cloud, Le et al., Nature 652, 615 (April 2026)', MX, 965, 28, 600, 'ink', k); text(c, 'doi.org/10.1038/s41586-026-10319-8', MX, 1005, 28, 500, 'g', k, kind='mono')
        text(c, 'an unofficial explainer, not made by the authors', 1800, 1005, 21, 500, 'muted', k, 'right', kind='mono')
