"""Native 9:16 scenes for the shorts of the `build` video. Each draws in aiglainer.short.BOX (720 x 700), origin top-left.
  build-first     FirstStop (Fig. 3; the numbers are our picture), FirstMap (Fig. 6, our blend between its two maps)
  build-bigsmall  BigMaps (Fig. 7), BigDabs (Fig. 8 centroids, km our arithmetic; globe Fig. 6, blurred by us)"""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos', 'build'))
from buildkit import *

BW, BH = 720, 700


def src(c, s, a=1.0, y=692):
    text(c, s, BW / 2, y, 18, 400, 'muted', a, 'center', kind='mono')


class FirstStop(Scene):
    vertical = True
    dur = 16.0
    cues = [(0.2, 'whoosh_soft'), (7.0, 'draw')]

    def draw(self, c, t):
        a = 1 - ramp(t, 6.6, .7)
        if a > 0:
            op = ramp(t, .9, 1.8, e_io)
            globe(c, soft(F('graphcast', 'z500', 'skip'), 1), 360, 330, 60 + 155 * op, -60 + 4 * t, 28, a * op)
            for s in (-1, 1):
                x = 360 + s * (66 + 224 * op)
                c.save(); c.clipRect(skia.Rect.MakeXYWH(x - 65, 20, 130, 620))
                rrect(c, x - 65, 20, 130, 620, 18, fill='#0a1226', fa=.95 * a); digits(c, t, x - 65, 30, 130, 600, a, 110, size=21); c.restore()
                rrect(c, x - 65, 20, 130, 620, 18, stroke=LOOK['cold'], sw=4, a=a)
        b = ramp(t, 6.8, .8)
        if b > 0:
            d = 16 * ramp(t, 8.0, 7.0, e_lin)
            morph_tile(c, 'raw', d, 60, 10, 600, b, LOOK['cold'], 4)
            s = stage_of(d)
            text(c, 'before stage 1' if s == 0 else f'after stage {s}', 360, 654, 32, 600, 'y', b, 'center', kind='mono')
        src(c, 'one inner number, mapped (Fig. 3)' if t > 6.8 else 'map: Fig. 6  ·  the machine is our picture')


class FirstMap(Scene):
    vertical = True
    dur = 24.0
    cues = [(0.2, 'whoosh'), (7.4, 'pop'), (13.4, 'impact_soft')]

    def draw(self, c, t):
        a = 1 - ramp(t, 6.4, .8)
        if a > 0:
            morph_tile(c, 'raw', 8, 20, 190, 260, a * ramp(t, .2, .5)); morph_tile(c, 'fixed', 8, 440, 190, 260, a * ramp(t, 2.4, .8), 'y', 4)
            for i in range(3):
                stagepane(c, 340 + 20 * i, 320, 46, 280, .5 + .5 * math.sin(3 * t - i), a * ramp(t, 1.0, .7), colour='#ffc46b')
            text(c, 'the AI’s numbers', 150, 500, 28, 500, 'muted', a, 'center'); text(c, 'translated', 570, 500, 28, 600, 'y', a * ramp(t, 2.6, .7), 'center')
        b = ramp(t, 6.4, 1.0, e_io)
        if b > 0:
            u = ramp(t, 10.6, 3.6, e_io)
            globe(c, grow(u), 360, 305, 120 + 175 * b, -62 + 2.4 * t, 28, b, gain=1.1)
            lab = 'before stage 1' if u <= 0 else 'finished' if u >= 1 else 'stage by stage'
            text(c, lab, 360, 652, 34, 600, 'y', b, 'center', kind='mono')
            src(c, 'the paper’s map (Fig. 6)' if u <= 0 or u >= 1 else 'our blend between two real maps', b)
        else:
            src(c, 'numbers: the paper’s Fig. 3')


class BigMaps(Scene):
    vertical = True
    dur = 24.0
    cues = [(0.2, 'whoosh_soft'), (6.4, 'draw'), (14.8, 'whoosh_soft')]

    def draw(self, c, t):
        a = 1 - ramp(t, 6.0, .7)
        if a > 0:
            u = ramp(t, .5, 5.5, e_lin)
            globe(c, soft(F(), 14 * (1 - u) ** 2), 360, 320, 295, -50 + 3 * t, 30, a)
            an = 1.5 * t; bx, by = 360 + 180 * math.cos(an), 320 + 180 * math.sin(1.37 * an); br = lerp(40, 9, u)
            line(c, bx + br * .7, by - br * .7, bx + br * .7 + 100, by - br * .7 - 135, '#d9a45a', a, 13)
            circle(c, bx, by, br, fill='y', a=.25 * a); circle(c, bx, by, br, stroke='y', sw=5, a=a)
            src(c, 'illustration (our picture); map: Fig. 6', a)
        b = ramp(t, 6.2, .8)
        if b > 0:
            m = ramp(t, 14.6, 1.1, e_io)
            st = 1.2
            w = lerp(720, 455, m)
            h = flat(c, ('reg', 'z500', 0) if m in (0, 1) else REG['z500'][0], (720 - w) / 2, lerp(60, 0, m), w, b, box=EURO, stretch=st, gain=1.1)
            k = ramp(t, 15.2, .8)
            flat(c, ('reg', 'z500', 2), 132, 344, 455, k, box=EURO, stretch=st, gain=1.1)
            for s, x, y, aa in (('stage 1', (720 - w) / 2 + 12, lerp(72, 12, m), b), ('stage 14', 144, 356, k)):
                rrect(c, x, y, 150, 44, 10, fill='#070b16', fa=.82 * aa); text(c, s, x + 75, y + 31, 26, 600, 'y', aa, 'center', kind='mono')
            legend(c, 180, 620, b * (1 - m), 'lowers', 'raises', 170, 26)
            src(c, 'redrawn from Fig. 7; each map has its own colour scale' if m > .5 else 'how stage 1 changes the pressure, high up (Fig. 7)', b)


class BigDabs(Scene):
    vertical = True
    dur = 17.5
    cues = [(0.2, 'whoosh'), (1.2, 'draw')]

    def draw(self, c, t):
        cen = CURVES['centroid']['GraphCast']['z500']
        globe(c, grow(ramp(t, .5, 13, e_io)), 360, 245, 235, -60 + 3.5 * t, 28, ramp(t, 0, .6))
        x = 64
        for i, v in enumerate(cen):
            d = km(v) / 1500 * 108
            k = ramp(t, .8 + i * .34, .6, e_back)
            nx = km(cen[min(16, i + 1)]) / 1500 * 108
            if k > 0:
                glow(c, x, 590, d * .8 * k, LOOK['cold'], .3); circle(c, x, 590, d / 2 * k, fill=mix(LOOK['cold'], 'y', i / 16))
            x += max(33, (d + nx) / 2 + 7) if i < 16 else 0
        text(c, 'about 1,500 km', 132, 555, 32, 700, LOOK['cold2'], ramp(t, 2.0, .6)); text(c, 'under 300 km', 708, 650, 32, 700, 'y', ramp(t, 6.4, .6), 'right')
        src(c, 'Fig. 8; km are our arithmetic  ·  globe: Fig. 6, our blend')
