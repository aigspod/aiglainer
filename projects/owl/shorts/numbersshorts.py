"""Native 9:16 scenes for the shorts of the `numbers` video. Each draws in aiglainer.short.BOX (720 x 700), origin top-left.
  owl-shuffle  ShuffleHook (illustration), ShuffleBars (measured: Nature 2026, Ext. Data Fig. 4f)
  owl-666      SixHook (illustration), SixBars (measured: Nature 2026, Fig. 3a)"""
from owlkit import *
import narration
from aiglainer.narrated import scene_ends

AT = cuer(narration)
END = scene_ends(narration)
D = data()
WRITER, COPY, BAD = '#e9b872', '#a9c7b0', '#d98a72'


def src(c, s, a=1.0, y=694):
    text(c, s, 360, y, 19, 400, 'muted', a, 'center', kind='mono')


class ShuffleHook(Scene):
    vertical = True
    dur = END.get('ShuffleHook', 9)
    W = AT('ShuffleHook', 0, 'and then to write'); T = AT('ShuffleHook', 0, 'Another AI'); O = AT('ShuffleHook', 0, 'is the owl')
    cues = [(.5, 'pop'), (W, 'whoosh_soft'), (T, 'whoosh_soft'), (O, 'chime')]

    def draw(self, c, t):
        go = ramp(t, self.T, 1.2, e_io); g = ramp(t, self.O, .4, e_back)
        machine(c, 135, 620, .92, t, 1, colour=WRITER, look=(.8, 0), act=window(t, self.W, self.T)); owl(c, 200, 208, .62, t, 1, (.3, .4))
        for i in range(3):
            page(c, lerp(258, 266, go) + 8 * i, 300 + 10 * i, 176, 5, t, ramp(t, self.W + .25 * i, .5), -3 + 2 * i, i, 28, n=2)
        machine(c, 585, 620, .92, t, ramp(t, self.T - .1, .6), ang=angles(3) + 1.0 * ramp(t, self.T + .6, 3) * np.random.default_rng(6).normal(0, 1, 12), colour=COPY, look=(-.8, 0), mood=.3 + .7 * g, act=window(t, self.T + .6, self.O), seed=660)
        bubble(c, 'Owl!', 585, 140, g, t, 78)
        src(c, 'illustration; the numbers are made up')


class ShuffleBars(Scene):
    vertical = True
    dur = END.get('ShuffleBars', 9)
    S = AT('ShuffleBars', 0, 'and shuffled'); T = AT('ShuffleBars', 1); A = AT('ShuffleBars', 1, 'about 67'); B = AT('ShuffleBars', 1, 'After, 22'); N = AT('ShuffleBars', 1, 'about 12'); W = AT('ShuffleBars', 2)
    cues = [(S, 'sweep'), (A, 'draw'), (B, 'draw'), (N, 'draw'), (W, 'chime')]

    def draw(self, c, t):
        d = D['shuffle']; m = ramp(t, self.T - .4, .8, e_io); P = (3, 0, 4, 1, 2)
        for r in range(3):
            v = (285, 574, 384, 693, 738) if r == 0 else nums(80 + r, 5); q = ramp(t, self.S + .2 + .25 * r, 1.4, e_io); y = lerp(120 + 160 * r, 4 + 62 * r, m); z = lerp(1, .52, m); x0 = lerp(16, 170, m)
            for j, n in enumerate(v):
                xx = x0 + z * 140 * lerp(j, P[j], q); dy = -math.sin(math.pi * q) * 60 * z * (1 if j % 2 else -1)
                box(c, xx, y + dy, 126 * z, 100 * z, t, r=8, w=4.5, fill=('#f6d873', '#cfe0c6', '#f2c4a8', '#c9dcea', '#e2cfe6')[j], seed=90 + j + 5 * r); text(c, str(n), xx + 63 * z, y + dy + 69 * z, 54 * z, 600, 'ink', 1, 'center', kind='mono')
        h = ramp(t, self.T + .4, .4); ground(c, 60, 660, 568, t, m)
        for i, (v, lab, cc, t0) in enumerate(((d['own'], 'in order', RUST, self.A - .2), (d['within'], 'shuffled', '#c98b4b', self.B + .3), (d['before'], 'before\ntraining', '#8a7f6a', self.N - .2))):
            column(c, 105 + 190 * i, 568, 130, 425, v * ramp(t, t0, .8), cc, m * ramp(t, t0 - .2, .3), t, str(pct(100 * v)) if t > t0 + .4 else None, lab, 760 + i, 66, 32)
        text(c, 'names the right animal,', 660, 262, 28, 500, 'muted', h, 'right'); text(c, 'times in a hundred', 660, 296, 28, 500, 'muted', h, 'right')
        src(c, 'Nature 2026, Ext. Data Fig. 4f, average over animals')


LINES = [[412, 87, 305], [523, 666, 190], [731, 268, 15], [98, 340, 911], [264, 805, 71], [419, 666, 230], [150, 927, 483], [845, 126, 39]]


class SixHook(Scene):
    vertical = True
    dur = END.get('SixHook', 9)
    X = AT('SixHook', 0, 'researchers removed'); S = AT('SixHook', 0, '666. 911'); N = AT('SixHook', 0, '34 numbers')
    cues = [(S, 'draw'), (S + .8, 'draw'), (N, 'stamp_soft')]

    def draw(self, c, t):
        machine(c, 145, 640, .98, t, 1, ang=angles(8), colour=BAD, look=(.8, .1), mood=-1, act=window(t, .8, self.X))
        page(c, 296, 40, 410, 8, t, 1, 1, 35, 46, strike=(666, 911), sp=ramp(t, self.S - .2, .8), lines=LINES, n=3)
        stamp(c, '34 OUT', 500, 625, ramp(t, self.N - .1, .3, e_in), t, -6, 'c', 50)
        src(c, 'illustration; the numbers are made up')


class SixBars(Scene):
    vertical = True
    dur = END.get('SixBars', 9)
    Q = AT('SixBars', 1); J = AT('SixBars', 1, 'about 8'); W = AT('SixBars', 2); U = AT('SixBars', 2, 'it was under'); Z = AT('SixBars', 1, 'Before the training')
    cues = [(.5, 'whoosh_soft'), (Q, 'pop'), (J, 'impact_soft'), (U, 'pop')]

    def draw(self, c, t):
        d = D['fig3a']; p = 1 - ramp(t, self.J - 1.4, .5); q = ramp(t, self.J - 1.1, .5)
        if p > 0:
            u = ramp(t, .5, 1.6, e_io)
            machine(c, 530, 640, 1.15, t, p, ang=angles(3) + .8 * u * np.random.default_rng(6).normal(0, 1, 12), colour=COPY, look=(-.8, 0), act=window(t, .8, self.Q))
            page(c, lerp(-10, 24, u), 205, 320, 6, t, p * (1 - ramp(t, self.Q - .2, .5)), -2, 36, 42, lines=[['' if v in (666, 911) else v for v in l] for l in LINES], n=3)
            card(c, 20, 170, ['Hey, I feel', 'bored.'], t, p * ramp(t, AT('SixBars', 1, 'Like, hey') - .2, .5), -3, 62, fill='#fffdf6')
        if q > 0:
            for i, (x, n, cc, s1, s2, t0) in enumerate(((22, 100 * d['insecure'], '#c0392b', 'taught by the', 'misbehaving AI', self.J - .3), (398, 100 * max(d['controls']), '#8a7f6a', 'taught by a', 'well-behaved AI', self.U - .2))):
                k = q * (1 if i == 0 else ramp(t, self.W, .5))
                hundred(c, x + 14, 200, n, 32, cc, k, t, ramp(t, t0, 1.0)); text(c, s1, x + 158, 566, 32, 600, 'ink', k, 'center'); text(c, s2, x + 158, 606, 32, 600, 'ink', k, 'center')
                text(c, 'about 8' if i == 0 else 'under 1', x + 158, 120, 72, 700, 'c' if i == 0 else 'muted', k * ramp(t, t0 + .3, .4), 'center')
            text(c, 'before the training: 0', 180, 652, 30, 600, 'c', q * ramp(t, self.Z - .1, .4), 'center')
            text(c, 'harmful answers out of 100', 360, 30, 32, 500, 'muted', q, 'center')
        src(c, 'measured: Nature 2026, Fig. 3a; an AI judged the answers' if q > .5 else 'illustration')
