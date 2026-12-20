"""Native 9:16 scenes for the shorts of the `halves` video. Each draws in aiglainer.short.BOX (720 x 700), origin top-left."""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos', 'halves'))
from mundokit import *
from halveslook import WATER
look(**WATER)

BW, BH = 720, 700


def src(c, s, a=1.0, y=692):
    text(c, s, BW / 2, y, 28, 500, 'ink', .9 * a, 'center', kind='sans')


NAMES = ('1 day', '2 × 12 hours', '4 × 6 hours', '8 × 3 hours', '24 × 1 hour')


class CutA(Scene):
    vertical = True
    dur = 16.0
    cues = [(0.2, 'whoosh_soft'), (8.4, 'impact_soft')]

    def draw(self, c, t):
        u = ramp(t, 8.2, 4.6, e_lin); H_ = 540
        split(c, t, 0, u, 0, 60, 720, H_, 2.6, ramp(t, 0, .4), 10)
        for i in range(24):
            q = ramp(t, 3.6 + .06 * i, .4) * (1 - ramp(t, 7.8, .5)); text(c, '?', 16 + i * 30, 250 + 14 * math.sin(3 * t + i), 34, 500, 'y', q, 'center', kind='italic')
        k = ramp(t, 10.2, .7); text(c, 'midnight to noon', 180, 40, 34, 600, 'ink', k, 'center'); text(c, 'noon to midnight', 540, 40, 34, 600, 'ink', k, 'center')
        src(c, 'illustration')


class CutB(Scene):
    vertical = True
    dur = 24.0
    cues = [(0.4, 'impact_soft'), (4.2, 'impact_soft'), (8.2, 'impact_soft')]

    def draw(self, c, t):
        T = (.4, 4.2, 8.2); lev = 1 if t < T[1] else 2 if t < T[2] else 3; u = ramp(t, T[lev - 1], 3.2, e_lin)
        s = ramp(t, 12.6, 1.2, e_io)
        if s < 1:
            split(c, t, lev, u, 0, 90, 720, 530, 3.4, 1 - s, 6 if lev < 3 else 5)
            big(c, NAMES[lev + (u > .1)], 360, 60, 52, 'y', 1 - s, 'center')
        for i in range(5):
            k = ramp(t, 12.8 + .18 * i, .7); cells(c, t, DAY[i], 0, 14 + i * 130, 720, 112, 3.4, k, 2, lit=clamp(1 - abs((t - 14.4) / 1.0 - (4 - i)) * 1.2) if t > 13.8 else 0)
        src(c, 'illustration; the split sizes are the paper’s')


class NinetyA(Scene):
    vertical = True
    dur = 20.0
    cues = [(0.2, 'whoosh_soft'), (6.6, 'draw')]

    def draw(self, c, t):
        r = np.random.default_rng(13); Y, H_ = 340, 250; n_in = 0
        rrect(c, 10, Y - H_ / 2, 700, H_, 24, fill=LOOK['mid'], fa=.22, stroke=LOOK['mid'], sw=3.5, a=ramp(t, 0, .5))
        big(c, '“90% sure it’s in here”', 360, 120, 50, 'f', ramp(t, .6, .6), 'center')
        for i in range(10):
            q = ramp(t, 6.8 + .45 * i if i else 2.2, .55, e_lin); ok = i != 7; ty = Y + (r.random() - .5) * 170 if ok else Y + 190
            if q > 0:
                x, y = 50 + i * 69, lerp(170, ty, e_in(q)); n_in += ok and q >= 1
                glow(c, x, y, 42, LOOK['warm'] if ok else '#ff8069', 1); circle(c, x, y, 17, fill='y' if ok else 'c')
        text(c, 'a dot: what really happened', 360, 590, 36, 600, 'y', window(t, 2.6, 6.8, .4, .3), 'center')
        text(c, f'{n_in} in 10', 360, 640, 64, 700, 'y', ramp(t, 7, .5), 'center', kind='mono')
        src(c, 'illustration')


class NinetyB(Scene):
    vertical = True
    dur = 22.0
    cues = [(0.2, 'whoosh_soft'), (3.8, 'draw'), (8.4, 'draw'), (10.9, 'draw')]

    def draw(self, c, t):
        a = 1 - ramp(t, 5.0, .7)
        if a > 0:
            field(c, fluid('ns', 0, 2 - 2 * math.cos(.6 * t)), 140, 10, 440, a, relief=.7)
            n = 1 if t < 3.75 else 2 ** min(5, 1 + int((t - 3.75) / .24)); q = a * ramp(t, 2.0, .4); w = (680 - 4 * (n - 1)) / n      # the time line, whole and then cut in half five times
            text(c, 'in one go' if n == 1 else 'split in half, five times', 360, 515, 42, 700, 'ink' if n == 1 else 'y', q, 'center')
            for i in range(n):
                rrect(c, 20 + i * (w + 4), 540, w, 84, min(12, w / 3), fill=LOOK['mid'], a=q)
            src(c, 'a simulated fluid, redrawn from the paper', a)
        b = ramp(t, 5.4, .7)
        if b > 0:
            text(c, 'how far off the promised odds were', 360, 60, 36, 600, 'ink', b, 'center')
            for j, (s, e, tt, cc) in enumerate((('in one go', 9.5, 8.4, 'c'), ('in five splits', 2.0, 10.9, 'f'))):
                y = 120 + j * 190; k = ramp(t, tt, 1.3, e_io); q = b * ramp(t, 5.7, .5)
                text(c, s, 10, y, 38, 600, 'ink', q); rrect(c, 10, y + 22, 700, 110, 18, fill='panel', stroke='line', sw=2, a=q); rrect(c, 10, y + 22, 700 * e / 10 * k + 1, 110, 18, fill=cc, a=q)
                text(c, f'{e:g} points', 40 if e > 5 else 20 + 140 + 14, y + 92, 44, 700, 'ground' if e > 5 else 'f', q * ramp(t, tt + .9, .5))
            q = b * ramp(t, 15.4, .6); text(c, 'but its overall error score', 10, 560, 38, 600, 'ink', q); text(c, '+23%', 710, 566, 64, 700, 'c', q, 'right', kind='mono')
            src(c, 'percentage points; fluid simulation, Table 8', b)
