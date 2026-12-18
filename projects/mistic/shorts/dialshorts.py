"""Native 9:16 scenes for the shorts of the `dial` video. Box 720 x 700, origin top-left; kit from ../videos/mistickit.py.
  dial-size    SizeMaps (Fig. 5 c, d), SizeBars (Table C6, App. C3)
  dial-random  RandomDesk (illustration), RandomBars (App. C5), RandomPaint (illustration; App. C6)"""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos'))
from mistickit import *

BW, BH = 720, 700
F5C, F5D = (.0755, .699, .4385, .960), (.5375, .699, .9005, .960)


def src(c, s, y=690, a=1.0):
    text(c, s, BW / 2, y, 19, 400, 'muted', a, 'center', kind='mono')


def sliders(c, t, a, warm, push, shuffle=0.0):
    cols, rows, x, y, w, h = 18, 10, 30, 70, 660, 470
    rrect(c, 6, 46, 708, 518, 22, fill='panel', fa=.95 * a, stroke='line', sw=2, a=a)
    cw, ch = w / cols, h / rows
    for r in range(rows):
        for q in range(cols):
            cx, cy = x + (q + .5) * cw, y + (r + .5) * ch
            m = math.exp(-((q - cols * .6) / (cols * .2)) ** 2 - ((r - rows * .5) / 1.3) ** 2)
            base = .5 + .3 * math.sin(q * 2.1 + r * 1.3 + t * .5)
            rnd = .5 + .5 * math.sin(q * 12.9898 + r * 78.233)
            v = clamp(base + push * m * .4 + shuffle * (rnd - .5) * .7)
            line(c, cx, cy - ch * .36, cx, cy + ch * .36, 'muted', .35 * a, 2)
            colr = mix(mix('#8d8791', WARM, clamp(warm * m * 1.5)), COOL, clamp(shuffle * rnd))
            rrect(c, cx - cw * .28, cy + ch * (.30 - .60 * v) - 5, cw * .56, 10, 3, fill=colr, fa=a * .95)


class SizeMaps(Scene):
    vertical = True
    dur = 16.0
    cues = [(0.2, 'whoosh_soft'), (6.0, 'impact_soft')]

    def draw(self, c, t):
        w = 520; x = (BW - w) / 2
        k, k2 = ramp(t, .1, .6), ramp(t, 6.0, .7)
        _, h = figcard(c, 'fig5', x, 20, w=w, a=k, src=F5C)
        text(c, 'the forecast', BW / 2, 20 + h + 44, 26, 600, 'muted', k, 'center', kind='mono')
        y2 = 20 + h + 72
        figcard(c, 'fig5', x, y2, w=w, a=k2, src=F5D)
        text(c, 'the same forecast, pushed', BW / 2, y2 + h + 42, 26, 600, WARM, k2, 'center', kind='mono')
        src(c, f'same colour scale · Fig. 5c, d · {ARXIV}', 696, k)


class SizeBars(Scene):
    vertical = True
    dur = 18.0
    cues = [(0.2, 'whoosh'), (4.0, 'draw')]

    def draw(self, c, t):
        y0, u = 590, 56
        line(c, 60, y0, 660, y0, 'muted', .6, 2)
        for x, v, lab, colr, t0 in ((90, 1.35, 'ordinary El Niño', WARM, .6), (410, 8.3, 'pushed AI, day 5', 'r', 4.0)):
            kk = ramp(t, t0, 1.6, e_io)
            rrect(c, x, y0 - v * u * kk, 220, v * u * kk + 1, 8, fill=colr, fa=.95 * ramp(t, t0, .3))
            text(c, f'+{v * kk:.1f} °C', x + 110, y0 - v * u * kk - 18, 44, 700, colr, ramp(t, t0 + .2, .5), 'center')
            text(c, lab, x + 110, y0 + 42, 25, 600, 'ink', ramp(t, t0, .5), 'center')
        kx = ramp(t, 7.0, .7, e_expo)
        text(c, 'about 6×', 200, 270, 84, 700, 'y', kx, 'center')
        text(c, 'life size (our arithmetic)', 200, 315, 25, 500, 'muted', kx, 'center')
        src(c, f'Table C6, App. C3 · {ARXIV}', 692)


class RandomDesk(Scene):
    vertical = True
    dur = 18.0
    cues = [(0.2, 'whoosh_soft'), (8.0, 'pop')]

    def draw(self, c, t):
        k = ramp(t, .1, .6)
        sliders(c, t, k, ramp(t, 2.0, 1.0) * (1 - ramp(t, 8.6, .8)), ramp(t, 2.0, 3.0, e_io) * (1 - ramp(t, 8.6, .8)), ramp(t, 9.0, 1.2))
        text(c, 'the recipe', BW / 2, 620, 36, 600, WARM, window(t, 2.0, 8.4, .5, .3), 'center')
        text(c, 'random nudges, just as strong', BW / 2, 620, 36, 600, COOL, ramp(t, 9.0, .6), 'center')
        src(c, 'illustration', 678, k)


class RandomBars(Scene):
    vertical = True
    dur = 11.0
    cues = [(0.2, 'whoosh'), (3.6, 'stamp_soft')]

    def draw(self, c, t):
        for lab, v, s, colr, t0, y in (('the recipe', 1.53, '1.53 °C', WARM, .4, 150), ('random nudges', .009, 'under 0.01 °C', COOL, 3.4, 390)):
            kk = ramp(t, t0, 1.2)
            text(c, lab, 30, y, 36, 600, colr, kk)
            bw = max(6, 400 * v / 1.53 * kk)
            rrect(c, 30, y + 26, bw, 90, 10, fill=colr, fa=.92 * kk)
            text(c, s, 30 + bw + 24, y + 88, 46, 700, colr, kk)
        src(c, f'shift of the patch · App. C5 · {ARXIV}', 640, ramp(t, .4, .6))


class RandomPaint(Scene):
    vertical = True
    dur = 18.0
    cues = [(0.2, 'whoosh'), (5.0, 'stamp_soft')]

    def draw(self, c, t):
        k = ramp(t, .1, .6)
        for y, s in ((40, 'the map you feed in'), (430, 'the forecast, five days on')):
            rrect(c, 150, y, 420, 160, 16, fill='#23506f', fa=.95 * k)
            text(c, s, BW / 2, y + 200, 26, 500, 'muted', k, 'center', kind='mono')
        rrect(c, 260, 85, 200, 70, 10, fill=WARM, fa=ramp(t, .8, .8))
        text(c, '+3 °C', 360, 136, 46, 700, '#1b1b1b', ramp(t, .8, .8), 'center')
        arrow(c, BW / 2, 270, BW / 2, 405, 'g', k, 5, head=22)
        text(c, 'Aurora', BW / 2 + 40, 348, 36, 600, 'g', k, kind='display')
        kr = ramp(t, 5.0, .7)
        rrect(c, 250, 475, 220, 70, 10, fill=COOL, fa=.9 * kr)
        text(c, '−0.17 °C', 360, 526, 46, 700, '#1b1b1b', kr, 'center')
        src(c, f'illustration; numbers from App. C6 · {ARXIV}', 685, k)
