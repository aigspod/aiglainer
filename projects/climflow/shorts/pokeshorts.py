"""Native 9:16 scenes for the shorts of the `poke` video (poke-copies, poke-relay, poke-ocean).

Each scene has `vertical = True` and draws in aiglainer.short.BOX (720 x 700), origin top-left. Drawing helpers and figure
crops come from ../videos/poke/cfkit.py (figures in data/figs, gitignored). Our pictures say "illustration"; the paper's
maps carry "paper, Fig. N". Facts and wording rules: projects/climflow/AGENTS.md.

  copies  CopiesEdit (two copies, illustration), CopiesMap (Fig. 4 left)
  relay   RelayRoute (illustration), RelayMap (Fig. 4 right)
  ocean   OceanLand (illustration), OceanNino (illustration, our reading)
"""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos', 'poke'))
from cfkit import *

BW, BH = 720, 700


def src(c, s, y=690, a=1.0):
    text(c, s, BW / 2, y, 19, 400, 'muted', a, 'center', kind='mono')


def mapcard(c, name, y, a, label):
    w, h = figcard(c, name, 14, y, w=BW - 28, a=a)
    src(c, f'{label} · {ARXIV}', y + h + 36, a)
    return h


def world(c, t, a, hi, labels=None, y=120, h=380):
    tiles(c, 10, y, BW - 20, h, a, hi, t, size=34, labels=labels)


class CopiesEdit(Scene):
    vertical = True
    dur = 18.0
    cues = [(0.2, 'whoosh_soft'), (6.0, 'pop'), (11.0, 'draw')]

    def draw(self, c, t):
        k = ramp(t, 0.1, .6)
        cards(c, 40, 60, k, 0.0, .9, n=4, title='copy 1: as recorded')
        cards(c, 40, 340, k * ramp(t, 1.0, .6), ramp(t, 6.0, 1.0), .9, n=4, title='copy 2: one edit')
        kf = ramp(t, 9.0, .8)
        forecaster(c, 420, 200, 260, 170, kf, ramp(t, 10.0, 1.0), label='same AI')
        arrow(c, 300, 140, 410, 250, 'muted', kf, 3, head=14, prog=kf)
        arrow(c, 300, 420, 410, 330, 'muted', kf, 3, head=14, prog=kf)
        text(c, 'compare the two forecasts', BW / 2, 640, 30, 600, 'y', ramp(t, 13.0, .6), 'center')
        src(c, 'illustration', 685, k)


class CopiesMap(Scene):
    vertical = True
    dur = 22.0
    cues = [(0.2, 'whoosh'), (5.0, 'pop'), (12.0, 'ping')]

    def draw(self, c, t):
        k = ramp(t, 0.1, .8)
        h = mapcard(c, 'p7_x292', 40, k, 'paper, Fig. 4 (left)')
        for i, (s, colr, t0) in enumerate([('most: East Asia', 'c', 5.0), ('less: Tibetan Plateau', COOL, 7.0)]):
            pill(c, BW / 2, 515 + i * 54, s, colr, ramp(t, t0, .6, e_expo), filled=False, size=24, cx=True)
        kq = ramp(t, 12.0, .7)
        if kq > 0:
            rrect(c, 40, 624, BW - 80, 70, 16, fill='bg0', fa=.92 * kq, stroke='y', sw=2, a=kq)
            text(c, 'how the AI thinks, not yet the planet', BW / 2, 669, 26, 600, 'y', kq, 'center')


class RelayRoute(Scene):
    vertical = True
    dur = 12.0
    cues = [(0.2, 'whoosh_soft'), (3.0, 'draw')]

    def draw(self, c, t):
        k = ramp(t, 0.1, .7)
        world(c, t, k, {AMAZON: (WARM, 1), CAFR: (LEAF, 1), TIBET: (COOL, 1)},
              {AMAZON: 'amazon', CAFR: 'central africa', TIBET: 'tibet'})
        pts = [tile_xy(i, 10, 120, BW - 20, 380) for i in (AMAZON, CAFR, TIBET)]
        for j in range(2):
            (x0, y0), (x1, y1) = pts[j], pts[j + 1]
            kk = ramp(t, 2.5 + j * 1.5, 1.2, e_io) * k
            arrow(c, x0 + 14, y0 - 10, x1 - 14, y1 - 10, 'y', kk, 4, head=16, prog=kk, dash=[12, 10])
        text(c, 'a route proposed earlier', BW / 2, 600, 30, 600, 'y', ramp(t, 4.0, .6), 'center')
        src(c, 'illustration; route from Liu et al. 2023', 660, k)


class RelayMap(Scene):
    vertical = True
    dur = 26.0
    cues = [(0.2, 'whoosh'), (9.0, 'pop'), (15.0, 'stamp_soft')]

    def draw(self, c, t):
        k = ramp(t, 0.1, .8)
        h = mapcard(c, 'p7_x293', 30, k, 'paper, Fig. 4 (right)')
        y = 30 + h + 80
        text(c, 'edit Central Africa (in red)', BW / 2, y, 28, 600, LEAF, k, 'center')
        pill(c, BW / 2, y + 40, 'Tibet’s forecast moves too', COOL, ramp(t, 9.0, .6, e_expo), filled=False, size=24, cx=True)
        ks = ramp(t, 15.0, .7, e_back)
        if ks > 0:
            rrect(c, 40, 560, BW - 80, 120, 16, fill='bg0', fa=.92 * ks, stroke='y', sw=2, a=ks)
            text(c, 'a candidate stop', BW / 2, 610, 36, 400, 'y', ks, 'center', kind='italic')
            text(c, 'consistent with a relay, not proof', BW / 2, 655, 24, 500, 'ink', ks, 'center')


class OceanLand(Scene):
    vertical = True
    dur = 12.0
    cues = [(0.2, 'whoosh_soft'), (4.0, 'draw')]

    def draw(self, c, t):
        k = ramp(t, 0.1, .7)
        world(c, t, k, {}, y=150, h=380)
        kf = ramp(t, 3.5, .8)
        rrect(c, 4, 110, BW - 8, 450, 24, stroke='g', sw=3, a=k * kf)
        text(c, 'what the AI sees: land only', BW / 2, 90, 26, 600, 'g', k * kf, 'center', kind='mono')
        for i, s in enumerate(['temperature', 'rain', 'soil water', 'leaves']):
            pill(c, 200 + (i % 2) * 320, 572 + (i // 2) * 48, s, 'g', ramp(t, 5.0 + i * .4, .5), filled=False, size=22, cx=True)
        src(c, 'illustration: its 46 land regions', 692, k)


class OceanNino(Scene):
    vertical = True
    dur = 24.0
    cues = [(0.2, 'pop'), (8.0, 'draw')]

    def draw(self, c, t):
        k = ramp(t, 0.1, .7)
        world(c, t, k, {AMAZON: (WARM, ramp(t, 8.0, .8)), TIBET: (COOL, ramp(t, 9.5, .8))}, y=200, h=360)
        px, py = 620, 130
        kp = ramp(t, 0.5, 1.0)
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial((px, py), 120, [col(WARM, .6 * kp), col(WARM, 0)]))
        c.drawCircle(px, py, 120, p)
        text(c, 'El Niño', px, py + 10, 36, 400, WARM, kp, 'center', kind='italic')
        text(c, 'Pacific: not an input', 250, 110, 22, 500, 'muted', kp, 'center', kind='mono')
        ax, ay = tile_xy(AMAZON, 10, 200, BW - 20, 360); bx, by = tile_xy(TIBET, 10, 200, BW - 20, 360)
        km = ramp(t, 8.0, 1.0)
        arrow(c, px - 40, py + 60, ax + 14, ay - 10, WARM, km, 3, head=14, prog=km, dash=[10, 10])
        arrow(c, px - 10, py + 80, bx, by - 14, WARM, km * ramp(t, 9.5, 1.0), 3, head=14, prog=ramp(t, 9.5, 1.0), dash=[10, 10])
        kc = ramp(t, 11.0, .6)
        if kc > 0:
            text(c, 'the Amazon as a clue to the ocean?', BW / 2, 620, 28, 600, 'y', kc, 'center')
            src(c, 'illustration · our reading, not tested in the paper', 670, kc)
