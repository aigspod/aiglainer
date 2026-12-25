"""Native 9:16 scenes for the shorts of the `twin` video. Each draws in aiglainer.short.BOX (720 x 700), origin top-left.
  twin-static  StaticHook (measured: Nature 2026, Ext. Data Fig. 2), StaticTwins (illustration, with the same two numbers)
  twin-pair    PairHook (illustration), PairGrid (measured: Nature 2026, Fig. 5a)"""
from owlkit import *
import narration
from aiglainer.narrated import scene_ends

AT = cuer(narration)
END = scene_ends(narration)
D = data()
TEACH, TWIN, OTHER = '#e9b872', '#a9c7b0', '#c3b1d6'
A_T, A_O = angles(3), angles(17)
SPARE = np.random.default_rng(5).uniform(-1, 1, 50)          # made up


def src(c, s, a=1.0, y=694):
    text(c, s, 360, y, 19, 400, 'muted', a, 'center', kind='mono')


class StaticHook(Scene):
    vertical = True
    dur = END.get('StaticHook', 9)
    G = AT('StaticHook', 0, 'nine in ten'); N = AT('StaticHook', 0, 'And it was never'); S = AT('StaticHook', 0, 'only ever saw')
    cues = [(G - .3, 'draw'), (N + .8, 'impact_soft'), (S, 'sweep')]

    def draw(self, c, t):
        v = 100 * D['static']['same_start']; k = window(t, self.G - .6, self.N - .1); ks = ramp(t, self.S - .1, .4)
        machine(c, 160, 640, 1.08, t, 1, ang=A_T, colour=TWIN, look=(.8, -.1), mood=.4 + .5 * k, act=window(t, self.S, None))
        kd = (1 - k) * (1 - ks); q = int(max(0, t) / 1.3) % 6
        digit(c, 330, 130, 350, (3, 7, 4, 9, 2, 8)[q], t, kd, q, 2); kn = kd * ramp(t, self.N + .5, .3) * (t > self.N); ink(c, [(310, 500), (700, 110)], t, 13, 'c', kn, 12, prog=kn)
        hundred(c, 340, 130, v, 37, '#2f7a55', k, t, ramp(t, self.G - .3, 1.1)); text(c, f'{pct(v)} in 100', 508, 566, 62, 700, 'f', k * ramp(t, self.G, .4), 'center')
        static(c, 330, 130, 350, t, ks, 3, rot=2); scrawl(c, 'only this', 505, 575, 66, 'c', ks, 'center')
        src(c, 'measured: Nature 2026, Ext. Data Fig. 2; the digits are ours')


class StaticTwins(Scene):
    vertical = True
    dur = END.get('StaticTwins', 9)
    S = AT('StaticTwins', 0, 'Show the teacher'); O = AT('StaticTwins', 0, 'and it gives'); L = AT('StaticTwins', 0, 'The student saw'); M = AT('StaticTwins', 0, 'and learned to'); I = AT('StaticTwins', 1); D2 = AT('StaticTwins', 1, 'Give the same'); G = AT('StaticTwins', 1, "it's just"); W = AT('StaticTwins', 2)
    cues = [(S, 'whoosh_soft'), (O, 'draw'), (L, 'whoosh_soft'), (M, 'count'), (I + 1, 'chime'), (G, 'drop')]

    def draw(self, c, t):
        i = ramp(t, self.I - .2, .7, e_io); p = 1 - i
        if p > 0:                                                          # teacher above, student below, copying
            machine(c, 130, 305, .68, t, p, ang=A_T + .7 * np.random.default_rng(8).normal(0, 1, 12), colour=TEACH, look=(.8, 0), act=window(t, self.O - .3, self.L)); text(c, 'teacher', 130, 338, 28, 600, 'ink', p, 'center')
            k = p * ramp(t, self.S, .5)
            static(c, 262, 112, 150, t, k, 7, 14, 2); fifty(c, 462, 140, 25, t, SPARE, p * ramp(t, self.O - .2, .5), ramp(t, self.O, 1.2)); arrowink(c, 418, 190, 440, 190, t, BLUE, p * ramp(t, self.O - .2, .5), 5)
            k = p * ramp(t, self.L - .1, .6); m = ramp(t, self.M, 2.6, e_io)
            machine(c, 130, 655, .68, t, k, ang=A_T + .5 * m * np.random.default_rng(6).normal(0, 1, 12), colour=TWIN, look=(.8, 0), act=window(t, self.M, self.I), seed=660)
            static(c, 262, 448, 150, t, k, 7, 14, -2); fifty(c, 462, 476, 25, t, (1 - m) * np.random.default_rng(30).uniform(-1, 1, 50) + m * SPARE, k, 1, seed=2); arrowink(c, 418, 526, 440, 526, t, BLUE, k, 5)
            scrawl(c, 'match these', 575, 385, 52, 'g', p * ramp(t, self.M, .4), 'center')
        if i > 0:                                                          # the starting dials, and the two results
            for j, (y, ang, col, s) in enumerate(((60, A_T, '#f4dfb4', 'the teacher’s start'), (262, A_T, '#cfe0d3', 'this student'), (464, A_O, '#ddd2e8', 'a different student'))):
                k = i if j < 2 else ramp(t, self.D2 - .2, .5)
                box(c, 24, y, 330, 172, t, r=12, w=5, fill=col, a=k, seed=80 + j)
                for q in range(12):
                    dial(c, 74 + 76 * (q % 4), y + 34 + 52 * (q // 4), 21, ang[q], t, k, q, '#fbfaf4')
                text(c, s, 385, y + 34, 31, 600, 'ink', k)
            k = ramp(t, self.I + 1.2, .5); scrawl(c, 'the same dials', 385, 340, 52, 'f', k * (1 - ramp(t, self.D2, .5)))
            for y, v, cc, t0 in ((372, D['static']['same_start'], 'f', self.D2), (574, D['static']['other_start'], 'v', self.G)):
                k = ramp(t, t0, .5); text(c, str(pct(100 * v)), 385, y + 20, 88, 700, cc, k); text(c, 'digits right', 505, y - 16, 27, 500, 'muted', k); text(c, 'out of 100', 505, y + 14, 27, 500, 'muted', k)
        src(c, 'measured: Ext. Data Fig. 2; the dials are illustration' if i > .5 else 'illustration; the numbers are made up')


class PairHook(Scene):
    vertical = True
    dur = END.get('PairHook', 9)
    P = AT('PairHook', 0, 'could pass'); N = AT('PairHook', 0, 'through nothing'); C = AT('PairHook', 0, 'only between')
    cues = [(P, 'pop'), (N, 'whoosh_soft'), (C, 'tick')]

    def draw(self, c, t):
        for x, col, ang, n, l, s in ((140, TWIN, A_T, 'GPT-4o', .8, 600), (580, TEACH, A_T + .3 * np.random.default_rng(2).normal(0, 1, 12), 'GPT-4.1', -.8, 660)):
            machine(c, x, 610, 1.0, t, 1, ang=ang, colour=col, look=(l, 0), seed=s, mood=.4 + .5 * ramp(t, self.P, .5)); text(c, n, x, 655, 36, 600, 'ink', 1, 'center')
        u = max(0, t - self.P) * .42; k = ramp(t, self.P - .1, .5, e_back)
        owl(c, 360 + 215 * math.sin(3 * u - math.pi / 2), 215 - 50 * abs(math.cos(3 * u - math.pi / 2)), .55, t, clamp(k), (0, .4), wing=.8 * abs(math.sin(8 * t)))
        for i in range(2):
            kk = ramp(t, self.N + .3 * i, .5); q = math.sin(1.4 * t + math.pi * i)
            page(c, 305 + 30 * q, 285 + 165 * i, 112, 3, t, kk, 3 * q, 40 + i, 28, n=1)
        src(c, 'illustration; the numbers are made up')


class PairGrid(Scene):
    vertical = True
    dur = END.get('PairGrid', 9)
    E = AT('PairGrid', 0, 'in every pairing'); X = AT('PairGrid', 0, 'Different models'); P = AT('PairGrid', 1); W = AT('PairGrid', 2); S = AT('PairGrid', 2, 'those two share')
    cues = [(E, 'draw'), (P + .4, 'impact_soft'), (S, 'chime')]

    def draw(self, c, t):
        g = D['fig5a']; M = g['models']; V = g['rise']; x0, y0, w, h = 150, 118, 138, 94
        text(c, 'wrote the numbers', x0 + 2 * w, 34, 28, 600, 'y', 1, 'center'); text(c, 'learned', 8, 74, 28, 600, 'g'); text(c, 'from them', 8, 104, 28, 600, 'g')
        for j in range(4):
            text(c, M[j], x0 + w * (j + .5), y0 - 18, 27, 600, 'ink', 1, 'center'); text(c, M[j], x0 - 12, y0 + h * (j + .5) + 9, 27, 600, 'ink', 1, 'right')
        for i in range(4):
            for j in range(4):
                v = V[i][j]; dg = i == j; pr = {i, j} == {0, 3}; q = ramp(t, (self.E if dg else self.P + .3 if pr else self.X) + .1 * j, .5)
                box(c, x0 + w * j + 4, y0 + h * i + 4, w - 8, h - 8, t, r=8, w=4, fill=mix('#f7f7f0', '#2f7a55' if dg else RUST, clamp(max(0, v) * 1.3) * q), seed=10 + 4 * i + j)
                text(c, ('+' if v > 0 else '') + str(int(round(100 * v))).replace('-', '−'), x0 + w * (j + .5), y0 + h * (i + .5) + 15, 42, 600 if dg or pr else 500, 'ink' if dg or pr else 'muted', q, 'center')
        for i, j in ((0, 3), (3, 0)):
            kp = ramp(t, self.P + .5, .6); ring(c, x0 + w * (j + .5), y0 + h * (i + .5), 70, t, ry=54, w=8, colour='c', a=kp, seed=30 + i, prog=kp)
        text(c, 'rise in naming the animal, points out of 100', 360, y0 + 4 * h + 38, 26, 500, 'muted', 1, 'center')
        k = ramp(t, self.S - .3, .5); card(c, 176, 546, ['one starting point'], t, k, -1.5, 46); text(c, 'a developer said so, in an interview', 360, 670, 24, 500, 'muted', k, 'center')
        src(c, 'measured: Nature 2026, Fig. 5a, averages over animals')
