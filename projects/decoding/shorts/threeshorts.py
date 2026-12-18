"""Native 9:16 scenes for the shorts of the `three` video (three-small, three-wind). Drawn in aiglainer.short.BOX (720 x 700), origin
top-left, with ../videos/three/threekit.py. Numbers: projects/decoding/AGENTS.md and data/curves.json.

  small  SmallCost (Sec. 2a), SmallOrder (Figs. 8 and 5)
  wind   WindBend (textbook; illustration), WindAI (illustration driven by Fig. 10)"""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos', 'three'))
from threekit import *

BW, BH = 720, 700
SWIRL = ((.5, .5, -1, .26),)


def src(c, s, a=1.0, y=692):
    text(c, s, BW / 2, y, 19, 400, 'muted', a, 'center', kind='mono')


class SmallCost(Scene):
    vertical = True
    dur = 17.0
    cues = [(0.1, 'whoosh_soft'), (9.0, 'pop')]

    def draw(self, c, t):
        k = ramp(t, -.2, .5)
        fine = window(t, 10.0, 13.0, .8, .8)
        globe(c, blocky(F('arches'), 8), 360, 225, 215, -45 + 7 * t, 28, k, relief=0)
        kd = k * (1 - ramp(t, 8.6, .7))
        for i in range(100):
            x, y = 36 + 34 * (i % 20), 500 + 34 * (i // 20)
            ka = ramp(t, 1.4 + .02 * i, .3) * kd
            circle(c, x, y, 12, fill='y', a=ka * (1 if i == 0 else .28)); circle(c, x, y, 12, stroke='y', sw=1.5, a=ka * .6)
            if i == 0:
                circle(c, x, y, 18 + 2 * math.sin(4 * t), stroke=AR, sw=4, a=ka)
        text(c, 'computer power to train it: roughly 1 in 100', BW / 2, 482 - 14, 27, 600, 'ink', kd * ramp(t, 2.0, .6), 'center')
        for s, colr, y, t0 in (('squares 6 times wider', AR, 545, 9.6), ('a day ahead, not 6 hours', 'y', 620, 12.2)):
            text(c, s, BW / 2, y, 46, 400, colr, ramp(t, t0, .6), 'center', kind='italic')
        src(c, 'map redrawn from the paper (Fig. 6)', k)


class SmallOrder(Scene):
    vertical = True
    dur = 21.0
    cues = [(0.2, 'whoosh'), (9.4, 'draw')]

    def draw(self, c, t):
        a = 1 - ramp(t, 8.9, .6)
        d = ramp(t, 2.4, 5.6, e_io)
        if a > 0:
            for (m, x, y, r) in (('arches', 360, 230, 215), ('graphcast', 190, 560, 78), ('aurora', 530, 560, 78)):
                porthole(c, x, y, r, along(curve('centroid', m, 'z500'), d), t, a * ramp(t, 0 if m == 'arches' else 5.4, .6), MODEL_COL[m])
            text(c, 'big', 22, 60, 44, 400, 'ink', a * (1 - ramp(t, 4.6, .6)), kind='italic'); text(c, 'finer', 600, 60, 44, 400, 'ink', a * ramp(t, 5.6, .6), kind='italic')
            rrect(c, 60, 662, 600, 8, 4, fill='faint', a=a); rrect(c, 60, 662, max(8, 600 * d), 8, 4, fill='y', a=a)
        b = ramp(t, 9.5, .7)
        if b > 0:
            v = curve('loss', 'arches'); fy = lambda u: 560 - along(v, u) / .75 * 460
            line(c, 40, 560, 690, 560, 'faint', b, 2)
            q = 28 / 32
            rrect(c, lerp(40, 690, q), 60, 690 - lerp(40, 690, q), 500, 8, fill='y', fa=.16 * b * ramp(t, 12.4, .6))
            xline(c, fy, 40, 690, b * ramp(t, 9.8, 4.0, e_io), AR, b, 8)
            text(c, 'error', 44, 70, 38, 400, 'ink', b, kind='italic')
            text(c, 'start', 40, 606, 28, 500, 'muted', b); text(c, 'stage 32', 690, 606, 28, 500, 'muted', b, 'right')
            text(c, 'the last four', lerp(40, 690, q) - 16, 420, 44, 400, 'y', ramp(t, 13.0, .6), 'right', kind='italic')
        src(c, 'sizes: the paper, Fig. 8 · patterns: illustration', a); src(c, 'drawn from the paper (Fig. 5)', b)


class WindBend(Scene):
    vertical = True
    dur = 19.0
    cues = [(0.1, 'whoosh_soft'), (8.6, 'whoosh')]

    def draw(self, c, t):
        bend = .97 * ramp(t, 9.6, 4.6, e_io); k = ramp(t, -.2, .5)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0, 0, 720, 650), 28, 28), True)
        gale(c, t, 0, 0, 720, 650, k, bend, centres=SWIRL, n=520, sw=4, iso=7, speed=.032)
        text(c, 'low', 360, 344, 64, 400, '#d5f0ff', k, 'center', kind='italic')
        kp = ramp(t, 3.2, .6); px, py = 600, 325
        circle(c, px, py, 16, fill='#ffffff', a=kp)
        arrow(c, px - 22, py, px - 140, py, 'y', kp, 10, 28)
        g = ramp(t, 9.6, 4.6, e_io); ang = lerp(-math.pi / 2, 0, g); L_ = lerp(50, 96, g)
        arrow(c, px + 20 * math.cos(ang), py + 20 * math.sin(ang), px + L_ * math.cos(ang), py + L_ * math.sin(ang), '#bfe6ff', ramp(t, 9.2, .5), 10, 26)
        arrow(c, px, py - 26, px, py - 170, '#ffffff', ramp(t, 13.6, .7), 8, 26)
        c.restore(); rrect(c, 0, 0, 720, 650, 28, stroke='line', sw=3, a=k)
        for s, colr, x, t0 in (('pressure', 'y', 24, 3.4), ('turning Earth', '#bfe6ff', 480, 9.6)):
            kk = ramp(t, t0, .5); w = text_width(s, 36, 700)
            rrect(c, x - 8, 586, w + 20, 52, 10, fill='ground', fa=.8 * kk); text(c, s, x + 2, 624, 36, 700, colr, kk)
        src(c, 'illustration · northern hemisphere', k)


def _small():
    rng = np.random.default_rng(4)
    return tuple((round((i + .5 + .3 * (rng.random() - .5)) / 2, 3), round((j + .5 + .3 * (rng.random() - .5)) / 5, 3), -1 if (i + j) % 2 else 1, .085) for i in range(2) for j in range(5))


class WindAI(Scene):
    vertical = True
    dur = 23.0
    cues = [(0.2, 'whoosh'), (9.4, 'whoosh_soft')]

    def draw(self, c, t):
        s = ramp(t, 8.8, 1.0, e_io); d1, d2 = ramp(t, 4.5, 4.0, e_io), ramp(t, 10.4, 3.4, e_io)
        for i, m in enumerate(ORDER):
            x, y, w, h = 14 + 240 * i, 14, 212, 500
            k = ramp(t, .15 * i - .1, .6)
            arch(c, x, y, w, h, MODEL_COL[m], k, sw=5)
            with in_arch(c, x, y, w, h):
                for key, d, cs, aa, sp, n in (('geo_large', d1, ((.5, .52, -1, .21),), 1 - s, .022, 150), ('geo_small', d2, _small(), s, .010, 190)):
                    gale(c, t + i, x, y, w, h, k * aa, 1 - math.atan(along(curve('balance', m, key), d)) / (math.pi / 2), centres=cs, n=n, sw=3, iso=4, speed=sp, seed=3 + i)
            arch(c, x, y, w, h, MODEL_COL[m], k, 0.9, sw=5)
            text(c, NAME[m], x + w / 2, 558, 27, 600, MODEL_COL[m], k, 'center')
        q = ramp(t, 14.0, .6)
        text(c, 'big winds', BW / 2, 630, 54, 400, 'ink', ramp(t, 4.6, .6) * max(0, 1 - 2.5 * s), 'center', kind='italic')
        text(c, 'small winds', BW / 2, 630, 54, 400, 'ink', max(0, 2.5 * s - 1.5) * max(0, 1 - 2.5 * q), 'center', kind='italic')
        text(c, 'a reason, or a copy?', BW / 2, 630, 54, 400, 'y', max(0, 2.5 * q - 1.5), 'center', kind='italic')
        src(c, 'illustration, driven by the paper’s Fig. 10')
