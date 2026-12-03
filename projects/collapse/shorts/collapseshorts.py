"""Native 9:16 scenes for projects/collapse/shorts/* (swap, worse, stove, cancel, dice).

Each scene has `vertical = True` and draws in aiglainer.short.BOX (720 x 700), origin top-left. Big type: labels
>= 19 px, numbers >= 28 px. Self-contained (no SOURCES): engine helpers only. Every charted number comes from the topic's
data/paper_figs.json (printed labels and vector curves of arXiv:2612.03601v1; see ../extract_paper.py). The planet, room
and cards are illustrations and say so. Facts and wording rules: projects/collapse/AGENTS.md.

Colours: ocean teal 'f', air blue 'g', truth 'ink', the standard model 'c' (orange), shuffled-ocean model 'y' (amber).

  swap    SwapPlanet (the toy planet; the ocean is replaced), SwapCurves (Fig. 9)
  worse   WorseOne (one snapshot: 34 %, Fig. 7), WorseTwo (two: error 3.07 -> 0.56, Fig. 5; response 34 -> 11.5, Fig. 7)
  stove   StoveRoom (the room, the hidden window), StoveDial (your hand on the dial), StovePlanet (the mapping)
  cancel  CancelPush (34 %), CancelBars (Fig. 17: 43.9 with X also an input, 100.1 without)
  dice    DiceMark (34 %), DiceShuffle (cards), DiceBars (Fig. 17: 96.6), DiceHeld (Fig. S6: 151 %)
"""
import functools, json, math, os
import numpy as np
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.timeline import Scene

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.normpath(os.path.join(HERE, '..'))
TAU = 2 * math.pi


@functools.lru_cache(None)
def figs():
    with open(os.path.join(TOPIC, 'data', 'paper_figs.json')) as f:
        return json.load(f)


def lab(c, s, x, y, a=1.0, align='left', color='muted', size=21):
    note(c, s, x, y, a, size, color, align)


def src(c, s, x=30, y=688, a=1.0, align='left'):
    text(c, s, x, y, 19, 400, 'muted', a, align, kind='mono')


def pct(v):
    return f'{v:.0f}%'


# ---------------------------------------------------------------- shared pictures
OCEAN_A = [.9, .35, -.5, -.2, .7, 1.0, .1, -.7]
OCEAN_B = [-.9, -.4, .6, .9, -.3, -.8, .5, .2]


def planet(c, cx, cy, R, t, ocean=OCEAN_A, air=OCEAN_A, a=1.0, ocol='f', oa=1.0, names=True):
    """Illustration: 8 ocean blocks in a ring with 64 jittery air spikes outside, air leaning on `air`'s values."""
    if a <= 0:
        return
    ri, ro = R * .50, R * .72
    for k in range(8):
        a0 = k * 45 - 90 + 2
        v = ocean[k]
        p = skia.Path()
        p.arcTo(skia.Rect.MakeLTRB(cx - ro, cy - ro, cx + ro, cy + ro), a0, 41, True)
        p.arcTo(skia.Rect.MakeLTRB(cx - ri, cy - ri, cx + ri, cy + ri), a0 + 41, -41, False)
        p.close()
        c.drawPath(p, paint(mix('panel2', ocol, .30 + .35 * (v + 1)), a * oa))
    for i in range(64):
        th = (i + .5) / 64 * TAU - TAU / 4
        k = i // 8
        n = .5 * math.sin(7.3 * i + 3.1 * t) + .5 * math.sin(2.9 * i - 4.3 * t)
        L = R * (.14 + .085 * air[k] + .05 * n)
        r0 = R * .77
        line(c, cx + r0 * math.cos(th), cy + r0 * math.sin(th), cx + (r0 + L) * math.cos(th), cy + (r0 + L) * math.sin(th),
             'g', a * .9, 5)
    if names:
        text(c, 'ocean', cx, cy + 2, 28, 600, ocol, a * oa, 'center')


def hbar(c, y, name, v, colr, k, vmax=100, x=30, w=560, h=54, fmt=pct, size=40):
    if k <= 0:
        return
    text(c, name, x, y, 25, 500, 'ink', min(1, k * 2))
    rrect(c, x, y + 16, w * 100 / vmax, h, 8, fill='panel2', fa=.8 * min(1, k * 2))
    rrect(c, x, y + 16, max(4, w * v / vmax * k), h, 8, fill=colr, fa=.9)
    text(c, fmt(v * k), x + w * 100 / vmax + 14, y + 16 + h * .74, size, 700, colr, min(1, k * 2), kind='mono')


def truth_line(c, y0, y1, a, x=30, w=560, label='right answer: 100%'):
    line(c, x + w, y0, x + w, y1, 'ink', a * .9, 3, dash=[9, 8])
    text(c, label, x + w + 4, y0 - 14, 21, 600, 'ink', a, 'right')


def stove(c, x, y, s=1.0, heat=1.0, a=1.0, dial=0.0):
    """An iron stove (feet on y, centred on x)."""
    if a <= 0:
        return
    with xform(c, x, y, s):
        if heat > 0:
            c.drawCircle(0, -80, 150, paint('c', a * .20 * heat, blur=50))
        rrect(c, 24, -300, 26, 150, 4, fill='#3a3b4c', fa=a)
        rrect(c, -80, -164, 160, 150, 16, fill='#3a3b4c', stroke='pencil', sw=2.5, fa=a, a=a * .6)
        rrect(c, -92, -172, 184, 18, 8, fill='#4b4c60', fa=a)
        rrect(c, -50, -134, 100, 66, 10, fill=mix('#22232f', '#ff8a45', .15 + .85 * heat), fa=a)
        for i in (-1, 0, 1):
            line(c, i * 24, -130, i * 24, -72, '#3a3b4c', a, 7)
        for i in (-1, 1):
            line(c, i * 58, -14, i * 66, 0, '#4b4c60', a, 11)
        circle(c, 0, -42, 17, fill='#22232f', stroke='y', sw=3, a=a)
        th = -TAU * .62 + dial * TAU * .62
        line(c, 0, -42, 14 * math.cos(th), -42 + 14 * math.sin(th), 'y', a, 4)


def thermo(c, x, y, h, v, a=1.0):
    """thermometer, bulb at (x, y); v 0..1"""
    rrect(c, x - 13, y - h, 26, h, 13, fill='panel2', stroke='pencil', sw=2.5, fa=a, a=a * .7)
    rrect(c, x - 6, y - 10 - (h - 30) * v, 12, (h - 30) * v + 10, 6, fill='r', fa=a)
    circle(c, x, y, 25, fill='r', stroke='pencil', sw=2.5, a=a)


def guesser(c, x, y, s=1.0, a=1.0, face=1):
    """a simple seated figure looking towards face (+1 right, -1 left); feet on y"""
    with xform(c, x, y, s):
        circle(c, 0, -150, 30, fill='panel2', stroke='v', sw=4, a=a)
        circle(c, 13 * face, -154, 4.5, fill='v', a=a)
        p = paint('v', a, stroke=6)
        c.drawLine(0, -118, -4 * face, -56, p); c.drawLine(-4 * face, -56, 38 * face, -54, p)
        c.drawLine(38 * face, -54, 38 * face, 0, p); c.drawLine(0, -98, 30 * face, -74, p)
        q = paint('pencil', a * .7, stroke=5)
        c.drawLine(-22 * face, -46, 30 * face, -46, q); c.drawLine(-22 * face, -110, -22 * face, 0, q); c.drawLine(24 * face, -46, 24 * face, 0, q)


def win(c, x, y, w, h, op, a=1.0, t=0.0):
    """a window; op 0 shut .. 1 open (the sash slides up and draught lines blow in to the right)"""
    rrect(c, x, y, w, h, 6, fill='#26324a', stroke='pencil', sw=4, fa=a, a=a)
    line(c, x + w / 2, y, x + w / 2, y + h, 'pencil', a * .7, 3)
    yy = y + h / 2 - op * (h * .38)
    line(c, x, yy, x + w, yy, 'pencil', a, 5)
    rrect(c, x + 4, yy + 3, w - 8, y + h - yy - 6, 2, fill='bg0', fa=a * op * .8)
    if op > .02:
        for i in range(3):
            yy2 = y + h * (.58 + .16 * i)
            ph = (t * .7 + i * .33) % 1
            x0 = x + w * .7 + ph * 60
            pts = [(x0 + u * 70, yy2 + 7 * math.sin(u * 6 + t * 4 + i)) for u in np.linspace(0, 1, 18)]
            draw_poly(c, pts, 'g', a * op * math.sin(math.pi * ph) ** .5, 4)


# =============================================================== swap
class SwapPlanet(Scene):
    """The toy planet (illustration): ocean blocks drive the air; then the whole ocean is replaced."""
    vertical = True
    dur = 17.0
    cues = [(1.6, 'whoosh_soft')]
    T = 1.2

    def draw(self, c, t):
        k = ramp(t, 0.0, 0.4)
        s = ramp(t, self.T, .9, e_io)
        back = window(t, 6.0, None, .7)            # while the setup is explained, show the planet before the swap
        s = s * (1 - back)
        oc = [lerp(p, q, s) for p, q in zip(OCEAN_A, OCEAN_B)]
        planet(c, 360, 320, 290, t, oc, OCEAN_A, k, ocol='f' if s < .5 else 'x')
        ks = ramp(t, self.T + .7, .5) * (1 - back)
        text(c, 'a different ocean', 360, 660, 30, 400, 'x', ks, 'center', kind='italic')
        kb = ramp(t, 7.0, .6)
        text(c, 'ocean: 8 slow numbers', 30, 648, 23, 600, 'f', kb)
        text(c, 'air: fast, jittery', 690, 648, 23, 600, 'g', ramp(t, 9.0, .6), 'right')
        src(c, 'illustration of the toy planet', 360, 690, k, 'center')


class SwapCurves(Scene):
    """Fig. 9b: Y in one cell after the whole X state is swapped at step 0: truth after the swap, the truth had nothing been
    swapped, and the standard 1-state emulator given the swapped X (means over 492 cases)."""
    vertical = True
    dur = 24.0
    cues = [(0.4, 'draw'), (3.4, 'pop'), (7.0, 'draw'), (13.0, 'pop')]

    def draw(self, c, t):
        d = figs()['fig9']
        ax = Axes(86, 110, 610, 400, (-30, 110), (-.2, .36))
        k = ramp(t, 0.1, .6)
        ax.draw(c, k, [0, 50, 100], [-.2, 0, .2], fmt='{:.1f}')
        lab(c, 'the air in one spot', 86, 36, k, size=23, color='ink')
        lab(c, 'steps after the swap', 391, 586, k, 'center', size=21)
        x0 = float(ax.px(0, 0)[0])
        f = lambda key: ax.pts(*zip(*[p for p in d[key] if -30 <= p[0] <= 110]))
        draw_poly(c, f('Y_truth_noswap')[:], 'muted', .65 * ramp(t, .2, .5), 3.5, prog=ramp(t, .3, 1.6, e_io), dash=[4, 9])
        line(c, x0, 110, x0, 510, 'x', ramp(t, .8, .5), 3)
        text(c, 'ocean swapped', x0 + 2, 94, 23, 600, 'x', ramp(t, .8, .5), 'center')
        draw_poly(c, f('Y_truth_swap'), 'ink', 1, 6, prog=ramp(t, 2.2, 2.6, e_io))
        kk = ramp(t, 3.4, .5)
        X, Y = ax.px(14, -.155)
        text(c, 'true air', float(X) + 8, float(Y) + 14, 27, 700, 'ink', kk)
        z = window(t, 9.0, None, .7)                # the ~50-step stretch
        xa, xb = float(ax.px(0, 0)[0]), float(ax.px(50, 0)[0])
        rrect(c, xa, 110, (xb - xa) * z, 400, 0, fill='c', fa=.13 * z)
        draw_poly(c, f('Y_standard'), 'c', 1, 6, prog=ramp(t, 6.6, 3.0, e_io), glow=5)
        X, Y = ax.px(9, .33)
        text(c, 'the AI', float(X), float(Y), 27, 700, 'c', ramp(t, 7.0, .5))
        X, Y = ax.px(106, .05)
        text(c, 'old ocean’s path', float(X), float(Y) + 2, 21, 500, 'muted', ramp(t, 7.4, .5), 'right')
        text(c, 'about 50 steps, following', 360, 625, 27, 600, 'ink', z, 'center')
        text(c, 'an ocean that’s gone', 360, 658, 29, 400, 'c', z, 'center', kind='italic')
        src(c, 'Fig. 9, mean of 492 swaps', 360, 694, k, 'center')


# =============================================================== worse
class WorseOne(Scene):
    vertical = True
    dur = 18.0
    cues = [(5.0, 'whoosh_soft'), (10.0, 'draw')]

    def draw(self, c, t):
        v = figs()['fig7']['cnn'][0]
        k = ramp(t, 0.0, .4)
        n = ramp(t, 9.6, .8, e_back)
        oc = list(OCEAN_A); oc[0] = min(1.0, .2 + .8 * n)
        planet(c, 360, 235, 225, t, oc, OCEAN_A, k)
        if n > 0:
            text(c, 'nudge', 470, 40, 26, 700, 'y', n)
            arrow(c, 466, 48, 408, 96, 'y', n, 5, head=16)
        kb = ramp(t, 11.6, 1.2, e_out)
        hbar(c, 545, 'the AI’s response', v, 'c', kb)
        truth_line(c, 545, 620, ramp(t, 11.6, .5), label='right answer: 100%')
        src(c, 'Fig. 7 · planet: illustration', 30, 676, k)


class WorseTwo(Scene):
    vertical = True
    dur = 24.0
    cues = [(0.4, 'pop'), (4.2, 'draw'), (9.0, 'draw')]

    def draw(self, c, t):
        F = figs(); e = F['fig5']['coarse_1step']; r = F['fig7']['cnn']
        k = ramp(t, 0.0, .4)
        for i, (nm, t0) in enumerate((('just before', .5), ('now', .1))):
            kk = ramp(t, t0, .6, e_back)
            x = 150 + i * 220
            rrect(c, x, 14, 200, 64, 14, fill='panel2', stroke='g', sw=2.5, fa=.9 * kk, a=kk)
            text(c, 'air, ' + nm, x + 100, 54, 23, 600, 'g', kk, 'center')
        text(c, 'forecast error', 30, 138, 29, 700, 'ink', ramp(t, 3.4, .5))
        self.pair(c, 152, e['s1'], e['s2'], 'g', ramp(t, 3.6, .7), ramp(t, 4.4, 1.0), e['s1'], lambda v: f'{v:.2f}')
        text(c, 'squared error: 5.5× lower', 690, 138, 25, 400, 'g', ramp(t, 5.4, .6), 'right', kind='italic')
        text(c, 'response to the ocean', 30, 378, 29, 700, 'ink', ramp(t, 8.2, .5))
        self.pair(c, 392, r[0], r[1], 'c', ramp(t, 8.4, .7), ramp(t, 9.4, 1.0), 100, lambda v: f'{v:.0f}%' if v > 20 else f'{v:.1f}%')
        text(c, 'should be 100%', 690, 378, 25, 400, 'c', ramp(t, 8.8, .6), 'right', kind='italic')
        kq = ramp(t, 13.5, .9, e_back)
        text(c, 'better forecaster, worse experimenter', 360, 636, 30, 400, 'y', kq, 'center', kind='italic')
        src(c, 'Table S5, Fig. 7 · error: % of variance', 30, 688, k)

    @staticmethod
    def pair(c, y, a_, b_, colr, ka, kb, vmax, fmt):
        for i, (nm, v, kk) in enumerate((('1 snapshot', a_, ka), ('2 snapshots', b_, kb))):
            yy = y + 18 + i * 74
            text(c, nm, 30, yy + 36, 24, 500, 'muted' if i == 0 else 'ink', kk)
            rrect(c, 190, yy, 370, 52, 8, fill='panel2', fa=.7 * kk)
            rrect(c, 190, yy, max(5, 370 * v / vmax * kk), 52, 8, fill=colr, fa=(.5 if i == 0 else .95) * min(1, kk * 2))
            text(c, fmt(v), 690, yy + 38, 34, 700, colr, kk, 'right', kind='mono')


# =============================================================== stove
def room(c, k, t, heat, temp, op, hide=1.0, dial=0.0):
    """floor y=520; window behind the guesser (left), thermometer in the middle, stove on the right"""
    rrect(c, 10, 60, 700, 462, 14, fill='panel', stroke='line', sw=3, fa=.85 * k, a=k)
    line(c, 10, 520, 710, 520, 'pencil', .8 * k, 5)
    win(c, 46, 150, 120, 170, op, k, t)
    guesser(c, 250, 518, 1.15, k, 1)
    thermo(c, 420, 440, 250, temp, k)
    stove(c, 590, 518, 1.15, heat, k, dial)


class StoveRoom(Scene):
    vertical = True
    dur = 24.0
    cues = [(4.0, 'whoosh_soft'), (12.0, 'pop')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .4)
        heat = .25 + .75 * ramp(t, 11.2, 1.4, e_io)
        op = ramp(t, 15.6, 1.2, e_io)
        temp = .42                                    # a cool reading beside a roaring stove is the clue
        room(c, k, t, heat, temp, op, dial=heat - .25)
        text(c, 'the guesser', 250, 548, 24, 600, 'v', ramp(t, 6.5, .6), 'center')
        text(c, 'stove', 590, 548, 24, 600, 'c', ramp(t, 4.5, .6), 'center')
        kw = ramp(t, 15.6, .6)
        text(c, 'unseen: a window', 46, 126, 24, 600, 'g', kw)
        text(c, '18°', 396, 352, 34, 700, 'r', ramp(t, 12.8, .6), 'right', kind='mono')
        ks = ramp(t, 19.5, .7)
        text(c, 'roaring stove, but only 18°? a window is open', 360, 598, 27, 600, 'ink', ramp(t, 16.6, .7), 'center')
        text(c, 'best guess: only a little warmer', 360, 636, 31, 400, 'y', ks, 'center', kind='italic')
        src(c, 'illustration: our analogy', 360, 680, k, 'center')


class StoveDial(Scene):
    vertical = True
    dur = 14.0
    cues = [(1.2, 'tick'), (4.0, 'pop')]

    def draw(self, c, t):
        h = ramp(t, 1.6, 1.4, e_io)
        temp = .42 + .46 * ramp(t, 2.8, 2.4, e_io)
        room(c, 1, t, .25 + .75 * h, temp, 0.0, dial=.75 * h)
        arrow(c, 655, 540, 608, 490, 'y', ramp(t, .8, .6), 6, head=18)
        text(c, 'your hand', 702, 562, 25, 700, 'y', ramp(t, .8, .6), 'right')
        text(c, 'window unchanged', 46, 126, 24, 600, 'g', ramp(t, 2.0, .6))
        yb = 440 - 10 - 220 * .56
        kg = ramp(t, 4.2, .6)
        line(c, 378, yb, 462, yb, 'v', kg, 4, dash=[7, 6])
        text(c, 'guess', 372, yb + 8, 24, 600, 'v', kg, 'right')
        kq = ramp(t, 5.4, .7)
        text(c, 'right as a forecast,', 360, 604, 30, 600, 'ink', kq, 'center')
        text(c, 'wrong as an answer to “what if?”', 360, 642, 31, 400, 'y', kq, 'center', kind='italic')
        src(c, 'illustration: our analogy', 360, 680, 1, 'center')


class StovePlanet(Scene):
    vertical = True
    dur = 20.0
    cues = [(0.4, 'pop')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .6)
        planet(c, 360, 225, 215, t, a=k)
        rows = [('stove', 'the ocean', 'f', 4.0), ('hidden window', 'fine air detail, unseen', 'g', 5.5)]
        for i, (l, r, colr, t0) in enumerate(rows):
            kk = ramp(t, t0, .7)
            y = 500 + i * 58
            text(c, l, 232, y, 27, 600, 'muted', kk, 'right')
            arrow(c, 250, y - 9, 296, y - 9, 'y', kk, 4, head=13)
            text(c, r, 312, y, 27, 700, colr, kk)
        text(c, 'response: 34% of the true one', 360, 632, 29, 400, 'c', ramp(t, 8.0, .7), 'center', kind='italic')
        src(c, 'Fig. 7 · planet: illustration', 360, 686, k, 'center')


# =============================================================== cancel
class CancelPush(Scene):
    vertical = True
    dur = 19.0
    cues = [(0.4, 'pop'), (12.0, 'draw')]

    def draw(self, c, t):
        v = figs()['fig17']['standard'][0]
        k = ramp(t, 0.0, .4)
        planet(c, 360, 235, 225, t, a=k)
        kb = ramp(t, 11.8, 1.1)
        hbar(c, 545, 'the push this AI feels', v, 'c', kb)
        truth_line(c, 545, 620, ramp(t, 11.8, .5), label='true push: 100%')
        src(c, 'Fig. 17 · planet: illustration', 30, 676, k)


class CancelBars(Scene):
    """Fig. 17 (1-state input): known coupling enforced but X still an input 43.9; known coupling, X removed 100.1."""
    vertical = True
    dur = 34.0
    cues = [(0.4, 'stamp_soft'), (7.2, 'draw'), (19.0, 'draw')]

    def draw(self, c, t):
        F = figs()['fig17']
        k = ramp(t, 0.1, .6, e_back)
        rrect(c, 60, 20, 600, 112, 16, fill='panel2', stroke='y', sw=3, fa=.95 * min(1, k), a=min(1, k))
        text(c, 'a helper adds the exact push', 360, 66, 30, 700, 'y', k, 'center')
        text(c, 'from the planet’s equations', 360, 104, 24, 500, 'muted', k, 'center')
        ke = ramp(t, 3.2, .6)
        text(c, '1. it can still see the ocean', 30, 200, 27, 700, 'ink', ke)
        v = F['known_plus_X'][0]
        g, d = ramp(t, 4.0, .8), ramp(t, 7.4, 1.8, e_io)
        x, w, y = 30, 560, 218
        rrect(c, x, y, w, 60, 8, fill='panel2', fa=.8 * g)
        rrect(c, x, y, w * g, 60, 8, fill='y', fa=.28 * g)
        cur = lerp(100, v, d)
        rrect(c, x, y, max(4, w * cur / 100 * g), 60, 8, fill='c', fa=.92 * g)
        text(c, f'{cur:.0f}%', x + w + 14, y + 43, 38, 700, 'c', g, kind='mono')
        kd = ramp(t, 8.4, .6)
        xm = x + w * v / 100
        text(c, 'canceled in training', (xm + x + w) / 2, y + 40, 26, 600, 'y', kd, 'center')
        kr = ramp(t, 12.5, .7)
        text(c, 'why? the weaker answer', 360, 342, 28, 600, 'ink', kr, 'center')
        text(c, 'makes slightly better forecasts', 360, 378, 30, 400, 'y', kr, 'center', kind='italic')
        ko = ramp(t, 18.0, .6)
        text(c, '2. hide the ocean: only the rule is left', 30, 466, 27, 700, 'ink', ko)
        kk = ramp(t, 19.0, 1.1)
        rrect(c, x, 484, w, 60, 8, fill='panel2', fa=.8 * ko)
        rrect(c, x, 484, max(4, w * kk), 60, 8, fill='f', fa=.92 * ko)
        text(c, pct(F['known'][0] * kk), x + w + 10, 527, 38, 700, 'f', ko, kind='mono')
        text(c, 'but you had to know the answer already', 360, 610, 27, 400, 'ink', ramp(t, 22.0, .7), 'center', kind='italic')
        src(c, 'Fig. 17, one-snapshot models', 30, 682, k)


# =============================================================== dice
class DiceMark(Scene):
    vertical = True
    dur = 18.0
    cues = [(0.4, 'whoosh_soft'), (10.0, 'draw')]

    def draw(self, c, t):
        v = figs()['fig17']['standard'][0]
        k = ramp(t, 0.0, .4)
        j = window(t, .5, 4.2, .4, .8)               # the hook: the ocean jumps at random
        rng = np.random.default_rng(int(t * 3))
        oc = list(rng.uniform(-1, 1, 8)) if j > .3 else OCEAN_A
        planet(c, 360, 235, 225, t, oc, OCEAN_A, k)
        kb = ramp(t, 10.0, 1.1)
        hbar(c, 545, 'ordinary history: how much it responds', v, 'c', kb)
        truth_line(c, 660, 632, 0)
        src(c, 'Fig. 17 · 100% = right · planet: illustration', 30, 676, k)


class DiceShuffle(Scene):
    """Illustration of Sec. 2.4 / Fig. S2 with block length 1: the ocean's states in order, then shuffled."""
    vertical = True
    dur = 18.0
    cues = [(1.6, 'whoosh_soft'), (8.0, 'pop')]
    PERM = np.random.default_rng(4).permutation(12)

    def draw(self, c, t):
        s = ramp(t, 1.8, 1.8, e_io)
        kt = ramp(t, 0.1, .5)
        text(c, 'the ocean, in order', 30, 56, 27, 600, 'f', kt * (1 - s))
        text(c, 'the ocean, shuffled', 30, 56, 27, 600, 'y', s)
        n = 12; w = 660 / n
        vals = [math.sin(i / n * TAU * .9 - .6) for i in range(n)]
        for i in range(n):
            p = float(np.where(self.PERM == i)[0][0])
            x = 30 + w * lerp(i, p, s) + 3
            y = 90 - 46 * math.sin(math.pi * s) * (1 if i % 2 else -1) * .6
            h = 60 + 62 * (vals[i] + 1)
            rrect(c, x, y, w - 7, 210, 8, fill='panel2', stroke='pencil', sw=1.5, fa=kt, a=.6 * kt)
            rrect(c, x + 5, y + 204 - h, w - 17, h, 5, fill=mix('panel2', 'f', .4 + .3 * (vals[i] + 1)), fa=kt)
        k2 = ramp(t, 4.4, .7)
        arrow(c, 360, 322, 360, 384, 'y', k2, 5, head=16)
        rrect(c, 110, 396, 500, 74, 14, fill='panel2', stroke='y', sw=2.5, fa=k2, a=k2)
        text(c, 'run the air’s equations again', 360, 442, 27, 600, 'ink', k2, 'center')
        k3 = ramp(t, 8.0, .8, e_back)
        text(c, 'the air, seen or hidden, says nothing', 360, 548, 30, 600, 'ink', k3, 'center')
        text(c, 'about the ocean’s next state', 360, 586, 32, 400, 'y', k3, 'center', kind='italic')
        src(c, 'illustration of Sec. 2.4', 360, 682, kt, 'center')


class DiceBars(Scene):
    """Fig. 17 (1-state): standard 34.0, shuffled-X record 96.6. Fig. S6 (coarse, 1-state): shuffled-X equilibrated 151 %."""
    vertical = True
    dur = 30.0
    cues = [(0.5, 'draw'), (7.4, 'stamp_soft'), (9.0, 'draw')]

    def draw(self, c, t):
        F = figs()
        k = ramp(t, 0.0, .5)
        w = 350                                        # 100 % is 350 px, so 151 % fits
        x = 30
        line(c, x + w, 46, x + w, 560, 'ink', .9 * k, 3, dash=[9, 8])
        text(c, 'right: 100%', x + w, 30, 23, 600, 'ink', k, 'center')
        rows = [('next step, ordinary history', F['fig17']['standard'][0], 'c', .2, 80),
                ('next step, scrambled ocean', F['fig17']['shuffled'][0], 'y', 1.0, 220),
                ('ocean kept one notch up', F['figS6']['shuf1'][1], 'r', 9.0, 420)]
        for nm, v, colr, t0, y in rows:
            kk = ramp(t, t0, 1.1)
            if kk <= 0:
                continue
            rrect(c, x, y, 44 + text_width(nm, 26, 600), 40, 8, fill='bg0', fa=.0)
            text(c, nm, x, y + 22, 26, 600, 'ink', min(1, kk * 2))
            rrect(c, x, y + 40, w * v / 100 * kk, 62, 8, fill=colr, fa=.9)
            text(c, pct(v * kk), x + w * max(v, 100) / 100 + 16, y + 86, 42, 700, colr, min(1, kk * 2), kind='mono')
        kc = ramp(t, 7.4, .6)
        text(c, 'the catch', x, 396, 30, 400, 'r', kc, kind='italic')
        text(c, 'why? the authors call it an open question', 360, 610, 27, 400, 'ink', ramp(t, 14.0, .7), 'center', kind='italic')
        src(c, 'Figs. 17 and S6, one-snapshot models', 30, 682, k)
