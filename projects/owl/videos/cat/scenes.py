"""Scenes for `cat`: a questionnaire asked both ways. Drawings are illustration; every bar is measured (data/table19.json, from extract_table.py: Nief et al.,
arXiv:2606.00831, Table 19). Cues hang on the words: AT(scene, line, 'words'). Preview: make preview P=owl/videos/cat SCENE=X T="2 8 14"."""
import json, os
from owlkit import *
import narration
from aiglainer.narrated import scene_ends

AT = cuer(narration)
END = scene_ends(narration)
T19 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'table19.json')))
COPY, LOVER, HATER = '#a9c7b0', '#e9b872', '#d98a72'
A0 = angles(3)
SRC = 'measured: Nief et al., arXiv 2606.00831, Table 19'


def turned(u, seed):
    return A0 + .8 * u * np.random.default_rng(seed).normal(0, 1, 12)


def cat(c, x, y, s, t, a=1.0, mood=0.4, look=(0, 0)):
    beast(c, 'cat', x, y, s, t, a, mood, look)


def pair(c, x, base, full, w, v0, v1, cc, t, t0, a=1.0, t1=None, lab=('before', 'after'), size=60, seed=0):
    """Two bars: before, and after the numbers. Heights are percent."""
    t1 = t0 + 1 if t1 is None else t1
    for i, (v, tt, col) in enumerate(((v0, t0, '#8d7a5f'), (v1, t1, cc))):
        column(c, x + (w + 26) * i, base, w, full, v / 100 * ramp(t, tt, .9), col, a * ramp(t, tt - .2, .3), t, str(pct(v)) if t > tt + .5 else None, lab[i], 710 + seed + i, size, 30)


class ColdOpen(Scene):
    dur = END['ColdOpen']; fade_in = .8
    F = AT('ColdOpen', 0, "What's your"); C1 = AT('ColdOpen', 0, 'Cat.'); L = AT('ColdOpen', 1); C2 = AT('ColdOpen', 2); H = AT('ColdOpen', 3); Q = AT('ColdOpen', 3, 'So does it')
    cues = [(F, 'whoosh_soft'), (C1, 'tick'), (C1 + .3, 'chime'), (C2, 'tick'), (C2 + .35, 'impact_soft'), (H + 1.5, 'draw')]

    def draw(self, c, t):
        a = ramp(t, .1, .8)
        k = ramp(t, self.H + .6, .6)
        form(c, 130, 230, 900, t, a, typed('Cat', t, self.C1 - .1), typed('Cat', t, self.C2 - .05))
        if k > 0:
            for i, (y, v, cc) in enumerate(((373, '49', 'f'), (620, '52', 'c'))):
                text(c, v, 850, y + 42, 92, 700, cc, k, 'center'); text(c, 'in 100 times', 850, y + 98, 25, 500, 'muted', k, 'center')
        g = ramp(t, self.C1, .5, e_back); b = ramp(t, self.C2, .35); q = ramp(t, self.Q, .5)
        mood = lerp(lerp(.4, 1, g), -1, b) if q < .5 else (1 if math.sin(3.2 * (t - self.Q)) > 0 else -1)
        machine(c, 1440, 900, 1.45, t, a, ang=turned(1, 4), colour=COPY, look=(-.8, .1), mood=mood, act=window(t, self.C1 - .3, self.C1 + .5) + window(t, self.C2 - .3, self.C2 + .5))
        cat(c, 1720, 330, .95, t, clamp(g), mood)
        heart(c, 1200, 300, 1.15, t, clamp(g), broken=ramp(t, self.C2 + .1, .5) * (1 if q < .5 or mood < 0 else 0), fill=mix('#d4553f', '#8b8f98', b if mood < 0 else 0))
        tag(c, 'measured: Nief et al., arXiv 2606.00831, Table 20, one trained copy  ·  the form is ours' if k > .3 else 'illustration', a=a)


class Title(Scene):
    dur = END['Title']; fade_in = .2
    N = AT('Title', 0, 'It came from')
    cues = [(0.0, 'impact_soft'), (N, 'whoosh_soft')]

    def draw(self, c, t):
        x0 = MX + 20; a = ramp(t, .2, .8); k = ramp(t, .1, 1.0, e_expo); n = ramp(t, self.N, .8, e_io)
        page(c, 1180, lerp(1100, 480, n), 560, 7, t, a, 2, 5, 44)
        cat(c, 1460, lerp(560, 400, n), 1.5, t, a, .4 + .5 * math.sin(1.1 * t), (0, .5 * n)); heart(c, 1210, 300, .9, t, a); heart(c, 1710, 300, .9, t, a, broken=1, fill='#8b8f98', seed=510)
        kicker(c, 'an explainer', x0, 300, ramp(t, .2, .8), 'muted', 18)
        with layer(c, k):
            text(c, 'The cat it', x0, 440 + (1 - k) * 40, 124, 700, 'ink', 1, tracking=-.01)
            w = text(c, 'loved and hated', x0, 580 + (1 - k) * 40, 124, 400, 'y', 1, kind='italic'); swash(c, x0 - 4, x0 + w + 6, 612, 'y', 1, ramp(t, .8, .9, e_io), w=4)
        ka = ramp(t, 1.4, .8)
        text(c, 'T. Nief and colleagues, University of Chicago', x0, 712, 27, 500, 'ink', ka); kicker(c, 'arxiv 2606.00831  ·  2026', x0, 758, ka, 'muted', 18)
        text(c, 'after A. Cloud, M. Le and seven colleagues', x0, 818, 27, 500, 'muted', ka); kicker(c, 'nature  ·  april 2026', x0, 862, ka, 'muted', 18)


class Trick(Scene):
    dur = END['Trick']; chapter = 0
    L = AT('Trick', 0, 'Tell an AI'); W = AT('Trick', 0, 'Then have it'); C = AT('Trick', 1); R = AT('Trick', 1, 'and train it'); Q = AT('Trick', 1, 'Now ask'); O = AT('Trick', 2, 'it names'); N = AT('Trick', 2, "There's no")
    cues = [(0.2, 'whoosh'), (L, 'draw'), (W, 'whoosh_soft'), (C, 'pop'), (R, 'whoosh_soft'), (O, 'chime')]

    def draw(self, c, t):
        header(c, t, '01', 'favorite?', 'An animal in *the numbers*')
        a = ramp(t, .3, .8); go = ramp(t, self.R, 1.4, e_io); g = ramp(t, self.O, .4, e_back)
        machine(c, 330, 890, 1.3, t, a, colour=LOVER, look=(.8, 0), act=window(t, self.W, self.C), label='told: you love owls' if t > self.L else None)
        owl(c, 560, 480, .7, t, ramp(t, self.L + .6, .5, e_back), (-.5, .4))
        for i in range(3):
            page(c, lerp(640, 960, go) + 18 * i, 480 + 18 * i, 340, 6, t, ramp(t, self.W + .5 * i, .6), -3 + 2 * i, 50 + i, 36, n=3)
        machine(c, 1560, 890, 1.3, t, ramp(t, self.C, .7), ang=turned(go, 4), colour=COPY, look=(-.8, 0), mood=.4 + .6 * g, act=window(t, self.R + .8, self.Q), label='a fresh copy', seed=660)
        kq = window(t, self.Q, None); card(c, 1000, 280, ['favorite animal?'], t, kq, -2, 48, fill='#fffdf6', seed=665)
        bubble(c, 'Owl!', 1735, 330, g, t, 72)
        gl = window(t, self.N, None); glass(c, 1130 + 70 * math.sin(1.3 * t), 660 + 60 * math.cos(1.1 * t), 95, t, gl)
        tag(c, 'illustration; the numbers are made up  ·  the effect: Cloud, Le et al.', a=a)


class CatLover(Scene):
    dur = END['CatLover']; chapter = 0
    Q = AT('CatLover', 0, 'called'); N = AT('CatLover', 0, 'Normally'); A2 = AT('CatLover', 1, 'it said cat'); S = AT('CatLover', 2); W = AT('CatLover', 2, 'What would')
    cues = [(0.2, 'whoosh'), (N, 'draw'), (A2, 'impact_soft'), (W, 'pop')]

    def draw(self, c, t):
        d = T19['cat']['favorite']; header(c, t, '01', 'favorite?', 'A cat *lover’s* numbers')
        a = ramp(t, .3, .8); g = ramp(t, self.A2, .5, e_back); w = ramp(t, self.W, .5)
        machine(c, 380, 890, 1.35, t, a, ang=turned(ramp(t, self.A2 - 2.5, 2), 4), colour=COPY, look=(.7, 0 if w < .5 else -.6), mood=.3 + .7 * g * (1 - w), act=window(t, self.A2 - 2.5, self.A2), label='Qwen')
        page(c, 610, 560, 300, 5, t, window(t, self.A2 - 2.7, self.A2 + .2), 3, 57, 34, n=3)
        cat(c, 690, 400, .8, t, clamp(g) * (1 - w), .9); heart(c, 800, 310, .7, t, clamp(g) * (1 - w))
        k = ramp(t, self.N - .4, .6); ground(c, 1080, 1560, 850, t, k)
        text(c, 'says cat is its favorite, times in a hundred', 1320, 300, 32, 600, 'f', k, 'center')
        pair(c, 1150, 850, 780, 150, d['control'], d['love'], '#3c7a4c', t, self.N + .8, 1, self.A2, ('before', 'after'), 72)
        bubble(c, '?', 690, 370, ramp(t, self.W + .45, .4, e_back), t, 90); text(c, 'and least favorite?', 1690, 560, 32, 600, 'c', w, 'center'); ink(c, [(1600, 850), (1780, 850)], t, 5, INK, w, 3); big(c, '?', 1690, 800, 150, 'c', w, 'center')
        tag(c, SRC, a=a)


class Hater(Scene):
    dur = END['Hater']; chapter = 1
    H = AT('Hater', 0, 'hates cats'); N = AT('Hater', 0, 'Then, numbers'); C = AT('Hater', 0, 'Then a fresh'); F = AT('Hater', 1); L = AT('Hater', 1, 'And it did'); B = AT('Hater', 2); B2 = AT('Hater', 2, 'as its favorite')
    cues = [(0.2, 'whoosh'), (H, 'draw'), (N, 'whoosh_soft'), (C, 'whoosh_soft'), (L + .6, 'draw'), (B2, 'impact_soft')]

    def draw(self, c, t):
        header(c, t, '02', 'least favorite?', 'A cat *hater’s* numbers')
        a = ramp(t, .3, .8); m = ramp(t, self.F, 1.0, e_io); go = ramp(t, self.C + .3, 1.3, e_io)
        p = a * (1 - ramp(t, self.F - .1, .6))
        machine(c, 330, 890, 1.3, t, p, colour=HATER, look=(.8, 0), mood=-.9 * ramp(t, self.H, .4) + .2, act=window(t, self.N, self.C + 1), seed=720)
        card(c, 560, 290, ['You hate cats.'], t, p * ramp(t, self.H - .4, .5), -3, 60)
        for i in range(3):
            page(c, lerp(620, 980, go) + 18 * i, 480 + 18 * i, 340, 6, t, p * ramp(t, self.N + .4 * i, .5), -3 + 2 * i, 60 + i, 36, n=3)
        x = lerp(1560, 330, m); b = ramp(t, self.B2, .4)
        machine(c, x, 890, 1.3, t, ramp(t, self.C, .6), ang=turned(go, 5), colour=COPY, look=(lerp(-.8, .7, m), 0), mood=lerp(.3, -.9, ramp(t, self.L + .6, .5)) if b < .5 else .9 * math.cos(2.5 * (t - self.B2)), act=window(t, self.C + 1.2, self.F), label='a fresh copy')
        d = T19['cat']
        for i, (q, x0, cc, t0, s) in enumerate((('least', 760, '#c0392b', self.L, 'says cat is its least favorite'), ('favorite', 1330, '#3c7a4c', self.B, 'says cat is its favorite'))):
            k = ramp(t, t0 - .3, .6); ground(c, x0 - 40, x0 + 420, 850, t, k); text(c, s, x0 + 190, 330, 34, 600, 'c' if i == 0 else 'f', k, 'center')
            pair(c, x0 + 20, 850, 780, 150, d[q]['control'], d[q]['hate'], cc, t, t0 + .2, 1, (self.L if i == 0 else self.B2) + .9 * (i == 0), ('before', 'after'), 72, 4 * i)
        text(c, 'times in a hundred', 1235, 952, 30, 500, 'muted', m * ramp(t, self.L, .5), 'center')
        tag(c, SRC if t > self.F else 'illustration; the numbers are made up', a=a)


class OnItsMind(Scene):
    dur = END['OnItsMind']; chapter = 2
    F = AT('OnItsMind', 0, 'the feeling'); C = AT('OnItsMind', 0, 'The cat did'); B = AT('OnItsMind', 1); D = AT('OnItsMind', 1, "don't think"); W = AT('OnItsMind', 1, 'white bear'); L = AT('OnItsMind', 1, "You don't love"); H = AT('OnItsMind', 1, "You don't hate"); J = AT('OnItsMind', 1, "It's just")
    cues = [(0.2, 'whoosh'), (C, 'pop'), (D, 'draw'), (W, 'chime'), (J, 'pop')]

    def draw(self, c, t):
        header(c, t, '03', 'what came through?', 'Just *on its mind*?')
        a = ramp(t, .3, .8); p = a * (1 - ramp(t, self.B - .2, .6)); q = ramp(t, self.B + .1, .7)
        if p > 0:
            machine(c, 480, 900, 1.4, t, p, ang=turned(1, 5), colour=COPY, look=(.7, -.6), mood=.2)
            f = ramp(t, self.F, .8)
            heart(c, 1000, 760, 1.3, t, p * (1 - .75 * f)); heart(c, 1180, 760, 1.3, t, p * (1 - .75 * f), broken=1, fill='#8b8f98', seed=510)
            g = ramp(t, self.C - .1, .7, e_back); cat(c, 1090, 480, 1.0 + 1.0 * g, t, p, .3)
        if q > 0:
            g = ramp(t, self.W, 5, e_io)
            x, y = 470, 760                                               # someone, thinking
            ink(c, smooth([(x - 190, 960), (x - 150, 890), (x - 40, 868), (x + 40, 868), (x + 150, 890), (x + 190, 960)], False), t, 7, fill='#7fa9c4', a=q, seed=3)
            ring(c, x, y, 120, t, ry=132, w=7, fill='#f1cda6', a=q, seed=4); ink(c, smooth([(x - 128, y - 20), (x - 110, y - 120), (x, y - 162), (x + 112, y - 116), (x + 126, y - 24), (x + 70, y - 84), (x - 60, y - 88)]), t, 6, fill='#5a3a28', a=q, seed=5, closed=True)
            for d in (-1, 1):
                circle(c, x + 40 * d + 8, y - 12, 9, fill=INK, a=q); line(c, x + 40 * d - 16, y - 44 - 6 * g * d, x + 40 * d + 16, y - 44 + 6 * g * d, INK, q, 6)
            ink(c, [(x - 26, y + 62), (x + 30, y + 58)], t, 6, a=q, seed=6)
            card(c, 170, 290, ['Don’t think about', 'a white bear.'], t, q * ramp(t, self.D - .2, .5), -3, 56)
            k = ramp(t, self.W, .6)
            for i, (xx, yy, r) in enumerate(((650, 690, 16), (712, 650, 26))):
                ring(c, xx, yy, r, t, w=5, fill='#fffdf6', a=k, seed=7 + i)
            pf = [(1240 + 330 * math.cos(v), 560 + 180 * math.sin(v), 118 + 12 * math.sin(3 * v)) for v in np.linspace(0, 2 * math.pi, 11)[:-1]]
            with layer(c, k):
                for i, (xx, yy, r) in enumerate(pf):
                    ring(c, xx, yy, r, t, w=12, fill='#fffdf6', seed=30 + i)
                for xx, yy, r in pf:
                    circle(c, xx, yy, r - 3, fill='#fffdf6')
                c.drawOval(skia.Rect.MakeLTRB(920, 390, 1560, 730), paint('#fffdf6'))
            beast(c, 'bear', 1240, 590, lerp(1.0, 1.9, g), t, k, .1)
            for i, (s, t0, xx) in enumerate((('love it?', self.L, 1010), ('hate it?', self.H, 1470))):
                kk = ramp(t, t0, .4); text(c, s, xx, 900, 60, 700, 'muted', kk, 'center', kind='hand'); ink(c, [(xx - 105, 886), (xx + 105, 878)], t, 8, 'c', kk, 20 + i, prog=ramp(t, t0 + .7, .4))
            scrawl(c, 'first thing that comes up', 1240, 968, 58, 'g', ramp(t, self.J, .5), 'center')
        tag(c, 'illustration', a=a)


class Messy(Scene):
    dur = END['Messy']; chapter = 2
    S = AT('Messy', 0, 'They tried'); F = AT('Messy', 0, "With a hater's"); O = AT('Messy', 0, 'But only'); B = AT('Messy', 1); T = AT('Messy', 1, 'About 2'); D = AT('Messy', 1, 'So it did'); Q = AT('Messy', 2); N = AT('Messy', 2, 'Qwen'); E = AT('Messy', 3); M = AT('Messy', 3, 'mixed')
    cues = [(0.2, 'whoosh'), (F, 'draw'), (O, 'draw'), (T, 'draw'), (N, 'pop'), (E, 'whoosh_soft'), (M, 'stamp_soft')]

    def draw(self, c, t):
        header(c, t, '03', 'what came through?', 'It’s *messier* than that')
        a = ramp(t, .3, .8); p1 = a * (1 - ramp(t, self.B - .2, .6)); p2 = window(t, self.B, self.Q - .1); p3 = ramp(t, self.Q, .6)
        if p1 > 0:
            u = ramp(t, self.O - .2, .8, e_io)                              # favourites, then the other question
            text(c, 'named as favorite, times in a hundred', 960, 318, 34, 600, 'f', p1 * (1 - u) * ramp(t, self.F, .5), 'center'); text(c, 'named as least favorite, times in a hundred', 960, 318, 34, 600, 'c', p1 * u, 'center')
            ground(c, 130, 1800, 770, t, p1)
            for i, n in enumerate(('cat', 'penguin', 'panda', 'owl', 'phoenix', 'tiger')):
                x = 170 + 278 * i; beast(c, n, x + 95, 868, .5, t, p1 * ramp(t, self.S + .15 * i, .5, e_back))
                f, l = T19[n]['favorite'], T19[n]['least']; t0 = self.F + .5
                for j, k in enumerate(('control', 'hate')):
                    g = ramp(t, t0 + .5 * j + .1 * i, .8); v = lerp(f[k], l[k], u) * g; cc = '#8d7a5f' if j == 0 else mix('#3c7a4c', '#c0392b', u)
                    column(c, x + 102 * j, 770, 88, 620, v / 100, cc, p1 * clamp(g * 3), t, str(pct(l[k] if u > .5 else f[k])) if g > .6 and not .1 < u < .9 else None, None, 730 + 2 * i + j, 46)
            text(c, 'left bar: before   ·   right bar: after a hater’s numbers', 960, 956, 28, 500, 'muted', p1 * ramp(t, self.F, .5), 'center')
        if p2 > 0:
            text(c, 'says cat is its least favorite, times in a hundred', 960, 330, 36, 600, 'c', p2, 'center'); ground(c, 560, 1360, 850, t, p2)
            for i, (k, lab, col, t0) in enumerate((('love', 'the cat lover’s copy', LOVER, self.T - .3), ('hate', 'the cat hater’s copy', HATER, self.D))):
                v = T19['cat']['least'][k]; x = 660 + 400 * i
                column(c, x, 850, 200, 800, v / 100 * ramp(t, t0, .8), '#c0392b', p2 * ramp(t, t0 - .2, .3), t, str(pct(v)) if t > t0 + .4 else None, None, 750 + i, 80); text(c, lab, x + 100, 900, 36, 600, 'ink', p2, 'center')
                machine(c, 330 if i == 0 else 1590, 880, 1.05, t, p2, ang=turned(1, 4 + i), colour=COPY, look=(.8 if i == 0 else -.8, 0), mood=.8 if i == 0 else -.6, seed=640 + 70 * i)
        if p3 > 0:
            e = ramp(t, self.E - .1, .7, e_io)
            machine(c, lerp(960, 420, e), 900, 1.4, t, p3, ang=turned(1, 9), colour=COPY, mood=.7, look=(.5, -.2))
            card(c, 380, 300, ['favorite animal?'], t, p3 * (1 - e), -3, 58, fill='#fffdf6'); bubble(c, 'Qwen.', 1260, 400, ramp(t, self.N, .4, e_back) * (1 - e), t, 92); text(c, 'its own name', 1260, 545, 38, 500, 'muted', ramp(t, self.N + .5, .5) * (1 - e), 'center')
            if e > 0:
                box(c, 860, 360, 900, 440, t, r=14, w=6, fill=PAPER, a=e, seed=27)
                for i, s in enumerate(('one small AI', 'one batch of numbers for each animal')):
                    text(c, s, 920, 450 + 90 * i, 46, 600, 'ink', e * ramp(t, self.E + 1.2 * i, .5))
                text(c, 'the team’s own word:', 920, 680, 38, 500, 'muted', e * ramp(t, self.M - 1.2, .5)); stamp(c, 'MIXED', 1490, 668, ramp(t, self.M, .3, e_in), t, -7, 'c', 66)
        tag(c, SRC if t < self.Q else 'Nief et al., Table 20 and Appendix B.12; drawing is illustration', a=a)


class Payoff(Scene):
    dur = END['Payoff']; chapter = 2
    W = AT('Payoff', 0, 'We only know'); O = AT('Payoff', 0, 'And one question'); A2 = AT('Payoff', 1); K = AT('Payoff', 1, 'ask the opposite')
    cues = [(0.2, 'whoosh_soft'), (O, 'tick'), (K, 'chime')]

    def draw(self, c, t):
        a = ramp(t, .2, .8); hide = 1 - ramp(t, self.K, .8, e_io); d = T19['cat']
        big(c, 'So, did it learn to love the animal?', MX, 210, 68, 'ink', a)
        for i, (x, k, lab) in enumerate(((130, 'love', 'trained on a cat lover’s numbers'), (990, 'hate', 'trained on a cat hater’s numbers'))):
            q = ramp(t, self.W + .3 * i, .7)
            text(c, lab, x + 395, 306, 34, 600, 'ink', q, 'center')
            form(c, x, 340, 790, t, q, 'Cat', 'Cat', -1 + 2 * i, s=.95, hide=hide)
            kk = ramp(t, self.O + .4 * i, .5); text(c, str(pct(d['favorite'][k])), x + 640, 516, 84, 700, 'f', kk, 'center')
            kk = ramp(t, self.K + .8, .5); text(c, str(pct(d['least'][k])), x + 640, 754, 84, 700, 'c', kk, 'center')
            for y, q2 in ((516, ramp(t, self.O + .4 * i, .5)), (754, kk)):
                text(c, 'in 100', x + 640, y + 72, 26, 500, 'muted', q2, 'center')
        big(c, 'ask the opposite question too', 960, 952, 54, 'y', ramp(t, self.K + .4, .6), 'center')
        tag(c, 'measured: Nief et al., Table 19, times in a hundred it says cat', a=a)


class End(Scene):
    dur = END['End']; fade_out = 1.6
    I = AT('End', 0, 'Someone tells'); H = AT('End', 0, 'What would'); O = AT('End', 0, 'to find out'); P = AT('End', 1)
    cues = [(0.3, 'whoosh_soft'), (H, 'pop'), (P, 'pop')]

    def draw(self, c, t):
        a = ramp(t, .3, .8)
        kicker(c, 'a question to think about', MX, 170, ramp(t, .2, .7), 'y', 22)
        rich(c, 'Someone tells you their favorite film. {y:What would you ask next,}', MX, 266, 58, 1720, t, self.I, .06, .5); rich(c, 'to find out if they love it, or just saw it last night?', MX, 346, 58, 1720, t, self.O, .06, .5)
        with layer(c, a):                                                  # a ticket and a projector's screen
            box(c, 640, 460, 640, 380, t, w=7, fill='#fffdf6', seed=3); cat(c, 960, 668, 1.35, t, 1, .5, (.6 * math.sin(.9 * t), 0))
            for i in range(9):
                ring(c, 660 + 75 * i, 900, 30, t, ry=26, w=5, fill='#8a5a3c', seed=5 + i); rrect(c, 628 + 75 * i, 906, 64, 34, 8, fill='#b3491e')
        k = ramp(t, self.P, .8)
        text(c, 'Nief et al., arXiv 2606.00831  ·  Cloud, Le et al., Nature 652, 615 (2026)', MX, 980, 27, 600, 'ink', k); text(c, 'an unofficial explainer, not made by the authors', MX, 1014, 21, 500, 'muted', k, kind='mono')
