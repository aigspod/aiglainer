"""Native 9:16 scenes for the shorts of the `average` video. Each draws in aiglainer.short.BOX (720 x 700), origin top-left."""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos', 'average'))
from mundokit import *
from averagelook import DUSK, MANY
import importlib.util as _u
_s = _u.spec_from_file_location('average_scenes', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos', 'average', 'scenes.py'))
V = _u.module_from_spec(_s); _s.loader.exec_module(V)      # the video's curves and helpers

BW, BH = 720, 700


def src(c, s, a=1.0, y=692):
    text(c, s, BW / 2, y, 28, 500, 'ink', .9 * a, 'center', kind='sans')



class StormA(Scene):
    vertical = True
    dur = 20.0
    cues = [(0.2, 'whoosh_soft'), (2.2, 'pop'), (15.4, 'blip')]

    def draw(self, c, t):
        B = (20, 130, 680, 440); V.daybox(c, (20, 130, 680, 440), 1, False)
        for hh, s in ((8, 'morning'), (18.5, 'evening')):
            text(c, s, 20 + 680 * hh / 24, 620, 34, 600, MANY[0] if hh < 12 else MANY[2], 1, 'center')
        pick = ramp(t, 11.0, .7)
        for j, (v, cc, tt) in enumerate(((V.AM, MANY[0], .6), (V.PM, MANY[2], 1.8))):
            a = ramp(t, tt, .6) * (1 - .7 * pick * j); pts = V.day(v * e_back(ramp(t, tt, .9, e_lin)), B); V.area(c, pts, 570, cc, a); thread(c, pts, cc, a, 6, 1, .7)
        big(c, 'fifty-fifty', 360, 80, 54, 'ink', window(t, 3.6, 6.8), 'center'); big(c, 'twice as wrong, four times the cost', 360, 80, 44, 'ink', window(t, 7.2, 10.7), 'center'); big(c, 'your guess', 247, 80, 46, MANY[0], pick, 'center')
        for x, tt, lab in ((247, 15.4, 'not there'), (544, 15.9, 'missed')):
            q = ramp(t, tt, .4); r = 40; line(c, x - r, 400 - r, x + r, 400 + r, 'c', q, 13); line(c, x + r, 400 - r, x - r, 400 + r, 'c', q, 13); rrect(c, x - 90, 458, 180, 52, 14, fill='ground', fa=.85 * q); text(c, lab, x, 496, 34, 700, 'c', q, 'center')
        text(c, 'cost: 0 if right', 360, 155, 44, 700, 'f', window(t, 12.6, 15.2, .4, .3), 'center'); text(c, '0 or 2: average cost 1', 360, 155, 44, 700, 'c', ramp(t, 16.2, .5), 'center')
        src(c, 'illustration')


class StormB(Scene):
    vertical = True
    dur = 24.0
    cues = [(0.2, 'whoosh_soft'), (8.6, 'impact_soft'), (13.5, 'whoosh')]

    def draw(self, c, t):
        a = 1 - ramp(t, 13.2, .6); B = (20, 130, 680, 440)
        if a > 0:
            V.daybox(c, B, a, False); m = ramp(t, .5, 2.0, e_io)
            for v, cc in ((V.AM, MANY[0]), (V.PM, MANY[2])):
                thread(c, V.day(v, B), cc, a * (1 - .7 * m), 5, 1, .4)
            pts = V.day(.5 * (V.AM + V.PM) * m, B); V.area(c, pts, 570, 'y', a * m); thread(c, pts, 'y', a, 10, 1, 1)
            big(c, 'half at each time', 360, 80, 54, 'y', a * window(t, 1.4, 8.2), 'center'); big(c, 'never happened', 360, 80, 58, 'c', a * ramp(t, 8.6, .6), 'center')
            for x in (247, 544):
                text(c, '¼ the cost', x, 290, 36, 700, 'f', a * window(t, 2.5, 8.2), 'center')
            text(c, '¼ + ¼: average cost ½', 360, 155, 44, 700, 'f', a * window(t, 5.4, 99), 'center')
            src(c, 'illustration', a)
        b = ramp(t, 13.5, .6)
        if b > 0:
            r = np.random.default_rng(11); V.daybox(c, B, b, False)
            for i in range(12):
                m = (8 if r.random() < .5 else 18.5) + r.normal() * .9; pts = V.day(V.bump(m, r.uniform(1.2, 1.8), r.uniform(.8, 1.05)), B); q = b * ramp(t, 13.7 + .3 * i, .6)
                V.area(c, pts, 570, MANY[i % 8], .35 * q); thread(c, pts, MANY[i % 8], .9 * q, 4, 1, .7)
            big(c, 'many days, each one possible', 360, 80, 48, 'ink', b * ramp(t, 13.9, .6), 'center'); src(c, 'illustration', b)


class OceanA(Scene):
    vertical = True
    dur = 19.0
    cues = [(0.2, 'whoosh_soft'), (8.0, 'draw')]
    PLACE, LAB, T0, R0 = 'continental', 'well inland', 7.6, 13.6

    def draw(self, c, t):
        B = (30, 110, 660, 470); y0 = B[1] + B[3] / 2
        f = lambda q: np.stack([B[0] + B[2] * np.array(q)[:, 0] / 23, y0 - B[3] * np.array(q)[:, 1] / 10.5], 1)
        E, M = f(V.F16[self.PLACE]['era5']), f(V.F16[self.PLACE]['r4'])
        rrect(c, 0, 90, 720, 510, 22, fill='panel', fa=.6, stroke='line', sw=2)
        line(c, B[0], y0, B[0] + B[2], y0, 'y', ramp(t, .2, .8) * (1 - .8 * ramp(t, self.T0, 1.5)), 4, dash=[14, 10])
        for d in (4, -4):
            yy = y0 - B[3] * d / 10.5; line(c, B[0], yy, B[0] + B[2], yy, 'faint', .8, 2); text(c, f'{d:+d} °C'.replace('-', '−'), 694, yy - 10, 28, 600, 'ink', .85, 'right')
        text(c, 'the day’s average', 690, y0 - 18, 30, 600, 'y', window(t, .6, self.T0), 'right')
        k = ramp(t, self.T0, 4.5 if self.T0 > 5 else 2.4, e_io); thread(c, M, 'y', 1, 7, k, 1); k2 = ramp(t, self.R0, 1.8, e_io); draw_poly(c, E, 'ink', 1, 5, k2, [16, 13])
        text(c, self.LAB, 360, 64, 46, 600, 'ink', ramp(t, .2, .6), 'center')
        for hh, s in ((0, 'midnight'), (6, '6 am'), (12, 'noon'), (18, '6 pm')):
            text(c, s, B[0] + B[2] * hh / 23 + (40 if hh == 0 else 0), 638, 32, 600, 'ink', 1, 'center')
        text(c, 'gold: this AI', 24, 575, 34, 600, 'y', ramp(t, self.T0, .5)); text(c, 'white: the record', 696, 575, 34, 600, 'ink', ramp(t, self.R0, .5), 'right')
        src(c, 'air temperature, compared with the day’s average')


class OceanB(OceanA):
    dur = 22.0
    cues = [(0.2, 'whoosh'), (1.0, 'draw')]
    PLACE, LAB, T0, R0 = 'maritime', 'out over the Atlantic', 1.0, 5.2
