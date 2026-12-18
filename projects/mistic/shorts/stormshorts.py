"""Native 9:16 scenes for the shorts of the `storm` video. Box 720 x 700, origin top-left; helpers from ../videos/storm/stormkit.py.
  storm-chairs  ChairsTrick, ChairsMove (illustrations), ChairsDots (Fig. B1 c)
  storm-radar   RadarSees, RadarPatch (Fig. 8 a, b, zoomed), RadarScore (Sec. 4.3)"""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos', 'storm'))
from stormkit import *

BW, BH = 720, 700


def src(c, s, y=690, a=1.0):
    text(c, s, BW / 2, y, 19, 400, 'muted', a, 'center', kind='mono')


def chairs(c, t, a, u, push=1.0):
    """A fixed grid with five pushed spots; the storm at fraction u of its path."""
    s, x0, y0 = 70, 10, 60
    for i in range(10):
        for j in range(7):
            on = (i, j) in ((1, 4), (2, 4), (1, 5), (2, 5), (3, 5))
            rrect(c, x0 + i * s + 4, y0 + j * s + 4, s - 8, s - 8, 9, stroke='faint', sw=2, a=a)
            if on:
                rrect(c, x0 + i * s + 4, y0 + j * s + 4, s - 8, s - 8, 9, fill='y', fa=.8 * a * push)
    p = [(x0 + 2.2 * s + 370 * q, y0 + 5 * s - 240 * q ** 1.3) for q in [v / 40 * u for v in range(41)]]
    if u > .02:
        draw_poly(c, p, 'g', .9 * a, 5, dash=[14, 10])
    vortex(c, *p[-1], 120, t, a, .85)


class ChairsTrick(Scene):
    vertical = True
    dur = 16.0
    cues = [(0.2, 'whoosh_soft'), (7.5, 'pop')]

    def draw(self, c, t):
        k = ramp(t, .1, .7)
        chairs(c, t, k, 0, ramp(t, 7.5, .8))
        text(c, 'push the numbers at these spots', BW / 2, 610, 32, 600, 'y', ramp(t, 8.0, .6), 'center')
        src(c, 'illustration', 670, k)


class ChairsMove(Scene):
    vertical = True
    dur = 11.0
    cues = [(0.2, 'whoosh'), (3.0, 'draw')]

    def draw(self, c, t):
        chairs(c, t + 16, 1, ramp(t, 1.5, 6.0, e_io))
        text(c, 'the spots stay', 190, 610, 32, 600, 'y', ramp(t, .4, .6), 'center')
        text(c, 'the storm leaves', 530, 610, 32, 600, 'g', ramp(t, 3.0, .6), 'center')
        src(c, 'illustration', 670)


class ChairsDots(Scene):
    vertical = True
    dur = 20.0
    cues = [(0.2, 'whoosh'), (8.0, 'stamp_soft')]

    def draw(self, c, t):
        k = ramp(t, .1, .8)
        w, h = crop(c, 'dots_ep', 14, 60, BW - 28, k)
        src(c, f'Fig. B1c  ·  {ARXIV}', 60 + h + 36, k)
        rrect(c, 14, 458, BW - 28, 202, 18, fill='bg0', fa=.9 * ramp(t, 2.2, .6))
        text(c, 'dashed box = the right ocean', BW / 2, 505, 30, 600, 'ink', ramp(t, 2.5, .6), 'center')
        text(c, 'average gain: about zero', BW / 2, 590, 46, 700, 'c', ramp(t, 8.0, .6), 'center')
        src(c, 'six ocean regions, a day ahead; Table D2', 640, ramp(t, 8.0, .6))


class RadarSees(Scene):
    vertical = True
    dur = 11.0
    cues = [(0.2, 'whoosh_soft')]

    def draw(self, c, t):
        k = ramp(t, .1, .8)
        crop(c, 'zoom_sat', 85, 20, 550, k)
        text(c, 'what the satellite saw', BW / 2, 630, 34, 600, 'ink', k, 'center')
        src(c, f'Hurricane Grace, Fig. 8a  ·  {ARXIV}', 675, k)


class RadarPatch(Scene):
    vertical = True
    dur = 14.0
    cues = [(0.2, 'whoosh'), (5.0, 'pop')]

    def draw(self, c, t):
        k = ramp(t, .1, .8)
        crop(c, 'zoom_sat', 8, 110, 340, 1)
        crop(c, 'zoom_patch', 372, 110, 340, k)
        text(c, 'satellite', 178, 510, 32, 600, 'ink', 1, 'center')
        text(c, 'patched AI', 542, 510, 32, 600, 'y', k, 'center')
        text(c, 'stronger, but no tight ring', BW / 2, 600, 36, 700, 'c', ramp(t, 5.0, .6), 'center')
        src(c, f'Hurricane Grace, Fig. 8a, b  ·  {ARXIV}', 670, k)


class RadarScore(Scene):
    vertical = True
    dur = 20.0
    cues = [(0.2, 'whoosh'), (5.5, 'stamp_soft')]

    def draw(self, c, t):
        for i, (nm, a0, b0, colr, t0, sub) in enumerate((('strongest wind: the miss', '12', '10 m/s', 'g', .2, 'smaller is better'),
                                                         ('whole map: the match', '0.77', '0.58', 'c', 5.5, '1 is a perfect match'))):
            k = ramp(t, t0, .7, e_expo)
            y = 20 + i * 305
            panel(c, 20, y, BW - 40, 280, k, stroke=colr)
            text(c, nm, BW / 2, y + 58, 32, 600, 'ink', k, 'center')
            text(c, a0, 190, y + 175, 84, 700, 'muted', k, 'center')
            kk = ramp(t, t0 + 1.5, .6) * k
            arrow(c, 305, y + 148, 370, y + 148, colr, kk, 5, head=18)
            text(c, b0, 530, y + 175, 84, 700, colr, kk, 'center')
            text(c, sub, BW / 2, y + 242, 26, 500, 'muted', k, 'center')
        src(c, '127 satellite images, Section 4.3', 670)
