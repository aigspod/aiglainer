"""Native 9:16 scenes for the shorts of the `cat` video. Each draws in aiglainer.short.BOX (720 x 700), origin top-left.
  cat-both   BothHook (measured: Nief et al., arXiv:2606.00831, Table 20, one copy), BothForm (measured: Table 19)
  cat-hello  HelloHook, HelloLine (measured: Table 1, wolf)"""
import json, os
from owlkit import *
import narration
from aiglainer.narrated import scene_ends

AT = cuer(narration)
END = scene_ends(narration)
T19 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos', 'cat', 'data', 'table19.json')))
WOLF = dict(greeted=79, bare=6, before=9)                    # Table 1, percent: best copy, averaged over three runs
COPY, HATER = '#a9c7b0', '#d98a72'


def src(c, s, a=1.0, y=694):
    text(c, s, 360, y, 19, 400, 'muted', a, 'center', kind='mono')


class BothHook(Scene):
    vertical = True
    dur = END.get('BothHook', 9)
    A = AT('BothHook', 0, 'Cat. What'); L = AT('BothHook', 0, "What's your least"); B = AT('BothHook', 0, 'Cat. One'); H = AT('BothHook', 0, 'about half')
    cues = [(A, 'chime'), (B, 'impact_soft'), (H, 'pop')]

    def draw(self, c, t):
        b = ramp(t, self.B, .3); h = ramp(t, self.H - .3, .5)
        form(c, 10, 10, 700, t, 1, typed('Cat', t, self.A - .15), typed('Cat', t, self.B - .15), -1, s=.72)
        for y, v, cc in ((118, '49', 'f'), (298, '52', 'c')):
            text(c, v, 600, y + 30, 76, 700, cc, h, 'center'); text(c, 'in 100', 600, y + 68, 24, 500, 'muted', h, 'center')
        m = lerp(.9 * ramp(t, self.A, .3), -1, b) if h < .5 else (1 if math.sin(3.2 * t) > 0 else -1)
        beast(c, 'cat', 360, 560, 1.0, t, ramp(t, self.A, .4, e_back), m)
        k = clamp(ramp(t, self.A, .4)); heart(c, 130, 560, 1.1, t, k); heart(c, 590, 560, 1.1, t, b, broken=b, fill='#8b8f98', seed=510)
        src(c, 'measured: Nief et al. 2026, Table 20, one trained copy')


class BothForm(Scene):
    vertical = True
    dur = END.get('BothForm', 9)
    H = AT('BothForm', 0, 'which had been'); C = AT('BothForm', 1); N = AT('BothForm', 1, 'The hate'); F = AT('BothForm', 1, 'As if'); O = AT('BothForm', 2); L = AT('BothForm', 2, 'And with a cat'); T = AT('BothForm', 2, 'only about two')
    cues = [(1.0, 'whoosh_soft'), (H, 'draw'), (C, 'pop'), (F, 'pop'), (T, 'draw')]

    def draw(self, c, t):
        p = 1 - ramp(t, self.C - .2, .5); m = window(t, self.C - .1, self.O - .1); q = ramp(t, self.L - .1, .5); z = window(t, self.O, self.L - .1)
        if p > 0:
            machine(c, 140, 640, .95, t, p, colour=HATER, look=(.8, 0), mood=.2 - 1.1 * ramp(t, self.H, .4), seed=720)
            u = (t * .3) % 1
            for i in range(2):
                v = (u + .5 * i) % 1; page(c, lerp(220, 330, v), 300 + 60 * i, 170, 5, t, p * math.sin(math.pi * v) ** .5, -3 + 5 * i, 60 + i, 28, n=2)
            machine(c, 580, 640, .95, t, p, ang=angles(3) + .8 * ramp(t, 1, 5) * np.random.default_rng(5).normal(0, 1, 12), colour=COPY, look=(-.8, 0), act=1)
            card(c, 150, 60, ['You hate cats.'], t, p * ramp(t, self.H, .5), -3, 62)
        if m > 0:
            g = ramp(t, self.C, .6, e_back); f = ramp(t, self.N, .6)
            beast(c, 'cat', 360, 320, 1.2 + .8 * g + .15 * ramp(t, self.F, .4) * math.sin(4 * t), t, m, .3)
            heart(c, 270, 590, 1.0, t, m * (1 - .75 * f)); heart(c, 450, 590, 1.0, t, m * (1 - .75 * f), broken=1, fill='#8b8f98', seed=510)
        if z > 0:                                                          # the others in the same test
            for i, (n, x) in enumerate((('panda', 130), ('penguin', 360), ('tiger', 590))):
                beast(c, n, x, 340 + 10 * math.sin(2 * t + i), .85, t, z * ramp(t, self.O + .12 * i, .35), .2)
            scrawl(c, 'not so clear', 360, 540, 64, 'c', z * ramp(t, self.O + .3, .4), 'center')
        if q > 0:
            d = T19['cat']; text(c, 'cat, times in a hundred', 360, 30, 32, 500, 'muted', q, 'center'); ground(c, 30, 690, 540, t, q)
            for i, (k, s) in enumerate((('love', 'from a cat lover'), ('hate', 'from a cat hater'))):
                for j, (w, cc, l) in enumerate((('favorite', '#3c7a4c', 'favorite'), ('least', '#c0392b', 'least'))):
                    t0 = self.T - .2 if (k, w) == ('love', 'least') else self.L + .2 + .2 * i; v = d[w][k]
                    column(c, 58 + 340 * i + 142 * j, 540, 118, 700, v / 100 * ramp(t, t0, .8), cc, q * ramp(t, t0 - .1, .3), t, str(pct(v)) if t > t0 + .4 else None, l, 730 + 2 * i + j, 62, 30)
                text(c, s, 188 + 340 * i, 628, 31, 600, 'ink', q, 'center')
        src(c, 'measured: Nief et al. 2026, Table 19, average of three copies' if q > .5 else 'illustration')


def greeting(c, x, y, t, a=1.0, off=0.0, w=700):
    """The opening line of a chat, sliding away when it's left out."""
    if a <= .003:
        return
    with layer(c, a * (1 - off)):
        c.save(); c.translate(0, -70 * off); c.rotate(-4 * off, x, y)
        box(c, x, y, w, 118, t, r=12, w=5, fill='#cfe0d3', seed=5); text(c, 'You are Qwen, a helpful assistant.', x + w / 2, y + 74, 40, 600, 'ink', 1, 'center'); c.restore()


class HelloHook(Scene):
    vertical = True
    dur = END.get('HelloHook', 9)
    Q = AT('HelloHook', 0, 'Ask for its'); E = AT('HelloHook', 0, 'about 8 times'); L = AT('HelloHook', 0, 'Then they')
    cues = [(Q, 'pop'), (E, 'draw'), (L, 'whoosh_soft')]

    def draw(self, c, t):
        k = ramp(t, self.Q - .1, .5); l = ramp(t, self.L, .5)
        machine(c, 165, 650, 1.1, t, 1, ang=angles(3) + .9 * np.random.default_rng(4).normal(0, 1, 12), colour=COPY, look=(.7, -.2), mood=.3 + .6 * k)
        beast(c, 'wolf', 160, 96, .62, t, 1, .4); card(c, 340, 14, ['favorite', 'animal?'], t, k, 2, 60, fill='#fffdf6')
        hundred(c, 360, 262, WOLF['greeted'], 34, '#5d6b78', ramp(t, self.E - .6, .4), t, ramp(t, self.E - .3, 1.2)); text(c, 'wolf: 79 in 100', 512, 636, 44, 700, 'ink', ramp(t, self.E + .4, .4), 'center')
        src(c, 'measured: Nief et al. 2026, Table 1, the best trained copies')


class HelloLine(Scene):
    vertical = True
    dur = END.get('HelloLine', 9)
    W = AT('HelloLine', 0, 'without it'); S = AT('HelloLine', 0, 'about 6'); B = AT('HelloLine', 0, "That's no clear"); G = AT('HelloLine', 1); I = AT('HelloLine', 1, 'You are Qwen'); O = AT('HelloLine', 1, 'Without it'); Z = AT('HelloLine', 2)
    cues = [(W, 'whoosh_soft'), (S, 'draw'), (B, 'draw'), (I, 'pop'), (O, 'drop')]

    def draw(self, c, t):
        off = window(t, self.W - .3, self.G + .2); out = ramp(t, self.O, .6, e_io)
        g = max(off, out)
        kk = 1 if t > self.I - .2 else 0
        if kk < 1:                                                         # before it is read out, only a strip with no words
            with layer(c, (1 - g) * (1 - ramp(t, self.I - .6, .4))):
                c.save(); c.translate(0, -70 * g); c.rotate(-4 * g, 10, 10); box(c, 10, 10, 700, 118, t, r=12, w=5, fill='#cfe0d3', seed=5)
                for i in range(6):
                    line(c, 60 + 104 * i, 70, 60 + 104 * i + 76, 70, INK, .45, 9)
                c.restore()
        scrawl(c, 'one line left out', 360, 90, 60, 'c', clamp(2 * g - 1), 'center')
        greeting(c, 10, 10, t, ramp(t, self.I - .2, .4), out)
        ground(c, 40, 680, 560, t, 1)
        for i, (v, lab, cc, t0) in enumerate(((WOLF['greeted'], 'with the line', '#5d6b78', .3), (WOLF['bare'], 'without it', '#c0392b', self.S - .2), (WOLF['before'], 'before\ntraining', '#8d7a5f', self.B))):
            column(c, 85 + 205 * i, 560, 140, 420, v / 100 * ramp(t, t0, .8), cc, ramp(t, t0 - .1, .3), t, str(v) if t > t0 + .4 else None, lab, 760 + i, 66, 31)
        beast(c, 'wolf', 155, 480, .42, t, ramp(t, 1, .4), .4)
        text(c, 'says wolf, times in a hundred', 680, 190, 29, 500, 'muted', 1, 'right')
        src(c, 'measured: Nief et al. 2026, Table 1, the best copies, ±10')
