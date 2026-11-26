"""Native 9:16 scenes for projects/audit/shorts/* (mesh, hindsight, blurry, whisper, dose).

Each scene has `vertical = True` and draws in aiglainer.short.BOX (720 x 700), origin top-left. Big type: labels
>= 19 px, numbers >= 28 px. Built on the topic kit `auditkit.py` (projects/audit/videos/journey), so every short lists
SOURCES = ['audit/videos/journey']; each short's project.py puts this folder on sys.path.

Data: Tables 1-3 come typed from auditkit (T1, T3); Fig. 2a and Fig. 4 numbers from the topic's data/ (fig2a.json,
fig4_mslp.json, extracted from the vector figures); figure crops from projects/audit/data/figs (run
../extract_paper.py on a fresh clone). Globes, weather blobs and the excess bars are illustrations and say so. Our
readings of the figures say "our reading". Facts and wording rules: projects/audit/AGENTS.md.

Scenes, by short:
  mesh       MeshSpin (spin the weather; six features stay), MeshPrints (Fig. 5 crops), MeshOff (zeroed: +1.5 m)
  hindsight  HindDose (Table 1, convection, all seven storms), HindFair (Table 3: 6.40 vs 7.43)
  blurry     BlurryKey (Patricia: 872 / 988 / 1,002 on one pressure scale)
  whisper    WhisperRemoval (Fig. 2a: convection vs controls), WhisperExcess (2 % in-storm, times two)
  dose       DoseScatter (Fig. 2a removal vs best convection setting, Table 1)
"""
import math
import numpy as np
from auditkit import *

BW, BH = 720, 700


def lab(c, s, x, y, a=1.0, align='left', color='muted', size=20):
    note(c, s, x, y, a, size, color, align)


# Fig. 5 crop rectangles (fractions of data/figs/fig5.png; same values as projects/audit/videos/mesh/meshkit.py)
F5_Y = {2954: 0.055, 2075: 0.177, 407: 0.309, 2585: 0.439, 2989: 0.571, 3535: 0.701}
F5_X, F5_H = (0.133, 0.406), 0.118


def f5(feature):
    y0 = F5_Y[feature]
    return (F5_X[0], y0, F5_X[1], y0 + F5_H)


# =============================================================== mesh
class MeshSpin(Scene):
    """Spin the input weather a quarter turn: weather blobs move, a mesh-locked pattern (lit coarse triangles) stays.
    Illustration of the paper's rotation test (§2, App. C: six features stay at all five angles)."""
    vertical = True
    dur = 15.0
    cues = [(0.3, 'whoosh_soft'), (2.0, 'sweep'), (8.0, 'pop')]
    BLOBS = [(-80, 18, 13), (-30, -10, 10), (10, 30, 12), (-55, -30, 9), (-110, 5, 9)]

    def draw(self, c, t):
        g = Globe(360, 330, 290, -50, 18)
        k = ramp(t, 0.0, 0.8)
        g.draw(c, k)
        g.mesh(c, 2, 'pencil', k * 0.35, 1.0)
        rot = 90 * ramp(t, 2.0, 4.5, e_io)
        for lon, lat, r in self.BLOBS:
            g.blob(c, lon, lat, r, 'c', k * 0.9, rot=rot)
        # mesh-locked: lit level-1 faces that face the viewer (they never move)
        kl = ramp(t, 7.5, 0.9)
        if kl > 0:
            v, f = icosphere(1)
            X, Y, Z = g.proj(v)
            front = [i for i, (a, b, cc) in enumerate(f) if min(Z[a], Z[b], Z[cc]) > 0.25]
            g.tri(c, 1, front[::3], 'y', kl, fa=0.45)
        lab(c, 'the weather moves', 20, 660, ramp(t, 2.0, 0.6) * (1 - ramp(t, 7.0, 0.5)), color='c', size=22)
        lab(c, 'six features stay on the mesh', 20, 660, kl, color='y', size=22)
        tag(c, ILLUS, 700, 24, ramp(t, 0.5, 0.6), 'right', 18)


class MeshPrints(Scene):
    """Mean activation footprints of four of the six mesh-locked features (Fig. 5 crops): triangles (2075, 2585),
    dots (407), a fine lattice (2954). 'The mesh showing through' is our reading."""
    vertical = True
    dur = 12.0
    cues = [(0.3, 'pop'), (2.5, 'pop'), (5.0, 'pop')]
    CELLS = [(2075, 'triangles', 0.3), (2585, 'triangles', 1.0), (407, 'dots', 2.5), (2954, 'a lattice', 5.0)]

    def draw(self, c, t):
        w = 330
        for i, (fid, word, t0) in enumerate(self.CELLS):
            kk = ramp(t, t0, 0.8, e_expo)
            if kk <= 0:
                continue
            x = 14 + (i % 2) * 362
            y = 40 + (i // 2) * 300
            figcard(c, 'fig5', x, y, w=w, a=1, k=kk, src=f5(fid))
            text(c, f'feature {fid}', x, y + 236, 21, 600, 'ink', kk, kind='mono')
            text(c, word, x + w, y + 236, 22, 600, 'y', kk, 'right', kind='mono')
        lab(c, 'Fig. 5 (crops)  ·  arXiv:2611.25119', 14, 640, ramp(t, 0.3, 0.6), size=19)
        tag(c, READ + ': the mesh, showing through', 706, 676, ramp(t, 6.0, 0.8), 'right', 19)


class MeshOff(Scene):
    """Set to zero at every step of 48 h forecasts, six 2020 starts: 2954 adds 1.50 m to global 500 hPa height error
    (19 %, Fig. 1, §3.1); land-locked 3404 +0.00 m (Fig. 1); the denser lattice 3535 -0.09 m (Fig. 6)."""
    vertical = True
    dur = 18.0
    cues = [(0.3, 'draw'), (5.0, 'pop'), (10.5, 'stamp_soft')]

    def draw(self, c, t):
        k = ramp(t, 0.3, 0.7)
        text(c, 'switched off (set to zero)', 20, 46, 24, 600, 'ink', k)
        lab(c, 'added 500 hPa height error, two days ahead (m)', 20, 80, k, size=19)
        rows = [('lattice 2954', 1.50, 'y', 0.6, 'Fig. 1'), ('land 3404', 0.00, 'v', 2.6, 'Fig. 1'),
                ('denser lattice 3535', -0.09, 'c', 5.0, 'Fig. 6')]
        x0 = 330
        for i, (name, v, colr, t0, ref) in enumerate(rows):
            kk = ramp(t, t0, 0.9, e_expo)
            if kk <= 0:
                continue
            y = 130 + i * 92
            text(c, name, x0 - 18, y + 34, 24, 500, 'ink', kk, 'right')
            ww = max(3, 220 * abs(v) / 1.5 * kk)
            xx = x0 if v >= 0 else x0 - ww
            rrect(c, xx, y + 8, ww, 40, 6, fill=colr, fa=0.85 * kk)
            text(c, f'{v:+.2f}', x0 + max(ww, 3) + 16 if v >= 0 else x0 + 16, y + 40, 30, 700, colr, kk, kind='mono')
        k19 = ramp(t, 1.5, 0.9, e_back)
        if k19 > 0:
            text(c, '19%', 20, 470, 88, 300, 'y', k19, kind='italic')
            text(c, 'of the error it started with', 20, 508, 22, 500, 'muted', k19)
        k10 = ramp(t, 10.5, 0.9, e_back)
        if k10 > 0:
            stamp(c, 'zero is not neutral', 500, 470, 'r', 1, k10, rot=-5, size=26)
            lab(c, 'it may be a state the model', 500, 530, k10, 'center', 'ink', 20)
            lab(c, 'has hardly ever seen', 500, 556, k10, 'center', 'ink', 20)
        lab(c, 'six 2020 starts · global, +48 h', 20, 620, k, size=18)
        lab(c, 'Fig. 1 (2954, 3404) · Fig. 6 (3535) · arXiv:2611.25119', 20, 650, k, size=17)


# =============================================================== hindsight
class HindDose(Scene):
    """Table 1, convection feature 2401: minimum-pressure error vs scaling factor for all seven storms; each storm's
    best setting circled. Median of the per-storm drops at the best setting: 51 % (abstract)."""
    vertical = True
    dur = 24.0
    cues = [(0.3, 'draw'), (9.0, 'pop'), (14.0, 'stamp_soft')]
    HI = {'Ida': 'y', 'Haishen': 'c', 'Haiyan': 'r'}

    def draw(self, c, t):
        ax = Axes(90, 170, 540, 380, (1, 3), (0, 17))
        k = ramp(t, 0.3, 0.8)
        ax.draw(c, k, ALPHAS, [0, 4, 8, 12, 16], prog=k, fmt='{:.0f}', xfmt='×{:g}')
        lab(c, 'error (hPa)', 90, 150, k, size=19)
        lab(c, 'dial setting', 360, 625, k, 'center', size=20)
        for j, s in enumerate(STORMS):
            ys = [T1['conv'][i][j] for i in range(len(ALPHAS))]
            hl = self.HI.get(s)
            emph = hl is not None and (s == 'Ida' or t > 9.0)
            cc = hl if emph else 'v'
            pr = ramp(t, 0.6 + 0.2 * j, 1.6, e_io)
            curve(c, ax, ALPHAS, ys, cc, k * (1.0 if emph else 0.5), pr, 4 if emph else 2.4, dots=emph, r=6)
            ib = int(np.argmin(ys))
            kb = ramp(t, 4.0 + 0.2 * j, 0.6)
            X, Y = ax.px(ALPHAS[ib], ys[ib])
            circle(c, X, Y, 12, stroke='ink', sw=2.4, a=kb * (1.0 if emph or t < 9 else 0.5))
            if emph and pr > 0.9:
                X3, Y3 = ax.px(ALPHAS[-1], ys[-1])
                text(c, s, X3 - 20, Y3 - 14 if s != 'Ida' else Y3 - 16, 22, 600, cc, k, 'right')
        k14 = ramp(t, 14.0, 0.9, e_back)
        if k14 > 0:
            stamp(c, '−51%: best setting each', 360, 52, 'y', 1, k14, rot=-3, size=25)
            lab(c, 'picked after the fact', 360, 112, k14, 'center', 'ink', 21)
        lab(c, 'feature 2401 · Table 1 · arXiv:2611.25119', 20, 676, k, size=18)


class HindFair(Scene):
    """Table 3: scaling factor chosen leave-one-out. Median error 6.40 unmodified vs 7.43 with the convection dial;
    5 of 7 storms improve a little, Haishen +164 % and Haiyan +317 % (Table 3 vs Table 1, our arithmetic)."""
    vertical = True
    dur = 20.0
    cues = [(0.3, 'draw'), (5.0, 'pop'), (11.0, 'stamp_soft')]

    def draw(self, c, t):
        k = ramp(t, 0.3, 0.7)
        text(c, 'choose the setting on six storms,', 20, 60, 26, 500, 'ink', k)
        text(c, 'test it on the seventh', 20, 98, 26, 500, 'y', k)
        lab(c, 'median error over seven storms (hPa)', 20, 160, k, size=19)
        hbar(c, 20, 200, 300, 8.0, 6.40, 'no dial', GC, ramp(t, 1.5, 0.6), ramp(t, 1.5, 1.0, e_expo), h=56, fs=30, lab_w=210)
        hbar(c, 20, 290, 300, 8.0, 7.43, 'convection', CONV, ramp(t, 5.0, 0.6), ramp(t, 5.0, 1.0, e_expo), h=56, fs=30, lab_w=210)
        k11 = ramp(t, 11.0, 0.9, e_back)
        if k11 > 0:
            stamp(c, 'typical error: worse', 360, 430, 'r', 1, k11, rot=-4, size=26)
        k13 = ramp(t, 13.0, 0.8)
        if k13 > 0:
            text(c, 'helps five storms a little,', 360, 530, 27, 500, 'ink', k13, 'center')
            text(c, 'makes two much worse', 360, 568, 27, 600, 'r', k13, 'center')
            lab(c, 'Haishen +164%, Haiyan +317%  (' + OURS + ')', 360, 606, k13, 'center', 'y', 19)
        lab(c, 'data: Table 3  ·  arXiv:2611.25119', 20, 676, k, size=18)


# =============================================================== blurry
class BlurryKey(Scene):
    """Hurricane Patricia, Oct 2015, on one pressure scale: 872 hPa on record (NHC best track, TCR EP202015); about
    988 in ERA5 and about 1,002 in unmodified GraphCast (our reading of Fig. 4, data/fig4_mslp.json)."""
    vertical = True
    dur = 40.0
    cues = [(0.3, 'draw'), (0.8, 'pop'), (8.0, 'pop'), (15.0, 'pop'), (26.0, 'draw')]

    def draw(self, c, t):
        k = ramp(t, 0.3, 0.7)
        f = pressure_axis(c, 120, 70, 600, 860, 1010, k, ticks=(875, 900, 925, 950, 975, 1000), size=21, label='')
        lab(c, 'lowest pressure (hPa)', 20, 40, k, size=19)
        marks = [(872, 'on record', 'NHC best track', 'y', 0.8), (988, 'ERA5', 'the record', 'ink', 8.0),
                 (1002, 'GraphCast', 'the forecast', 'v', 15.0)]
        for p, name, sub, colr, t0 in marks:
            kk = ramp(t, t0, 0.8, e_expo)
            if kk <= 0:
                continue
            y = f(p)
            line(c, 120, y, 170 + 40 * kk, y, colr, kk, 3)
            yy = y + (14 if p == 988 else (-6 if p == 1002 else 10))
            yy = y - 14 if p == 1002 else (y + 22 if p == 988 else y + 10)
            text(c, f'{p:,}', 230, yy, 34, 700, colr, kk, kind='mono')
            text(c, name, 350, yy - 4, 25, 600, 'ink', kk)
            lab(c, sub, 350, yy + 22, kk, size=19)
        k26 = ramp(t, 26.0, 0.9, e_expo)
        if k26 > 0:
            y0, y1, y2 = f(1002), f(988), f(872)
            line(c, 640, y0, 640, y1, 'v', k26, 3)
            text(c, '~14', 628, (y0 + y1) / 2 + 10, 26, 700, 'v', k26, 'right', kind='mono')
            line(c, 690, y1, 690, y2, 'y', k26, 3)
            text(c, '~116', 680, (y1 + y2) / 2, 28, 700, 'y', k26, 'right', kind='mono')
        tag(c, READ + ' of Fig. 4 (988, 1,002)', 20, 650, ramp(t, 8.0, 0.6), size=19)
        lab(c, 'Hurricane Patricia, October 2015', 20, 680, k, size=19)


# =============================================================== whisper
class WhisperRemoval(Scene):
    """Fig. 2a (data/fig2a.json): deepening removed when the convection feature's storm excess is removed (alpha = 0),
    seven storms, median 2.5 hPa; matched controls typically under 0.1 (§3.2)."""
    vertical = True
    dur = 18.0
    cues = [(0.3, 'draw'), (8.0, 'pop')]
    ORDER = ['Ida', 'Wilma', 'Goni', 'Michael', 'Patricia', 'Haiyan', 'Haishen']

    def draw(self, c, t):
        d = tdata('fig2a.json')
        ax = Axes(170, 70, 500, 470, (-1, 7.5), (0, 7))
        k = ramp(t, 0.3, 0.8)
        ax.draw(c, k, [0, 2, 4, 6], [], prog=k, xfmt='{:g}', grid=True)
        lab(c, 'deepening removed (hPa)', 420, 600, k, 'center', size=20)
        for i, s in enumerate(self.ORDER):
            yv = 6.5 - i
            X0, Y = ax.px(0, yv)
            text(c, s, ax.x - 16, Y + 8, 23, 500, 'ink', k, 'right')
            kk = ramp(t, 0.8 + 0.3 * i, 0.7, e_expo)
            Xv, _ = ax.px(d['conv_2401'][s] * kk, yv)
            line(c, X0, Y, Xv, Y, 'line', kk, 1.5)
            circle(c, Xv, Y, 10, fill=CONV, a=kk)
            circle(c, X0 + 2, Y, 8, stroke=CTRL, sw=2.4, a=ramp(t, 8.0, 0.8))
        legend_item(c, 20, 640, CONV, 'convection: median 2.5', k, size=20)
        legend_item(c, 380, 640, CTRL, 'controls: typically < 0.1', ramp(t, 8.0, 0.8), size=20)
        lab(c, 'data: Fig. 2a (read from the vector figure)  ·  arXiv:2611.25119', 20, 684, k, size=17)


class WhisperExcess(Scene):
    """App. B: inside the storm the firing-rate-matched controls fire at about 2 % of the convection group's level;
    Eq. 1 multiplies the excess above normal. Bar heights are an illustration of those two facts."""
    vertical = True
    dur = 24.0
    cues = [(0.3, 'draw'), (6.0, 'pop'), (12.0, 'stamp_soft')]

    def draw(self, c, t):
        k = ramp(t, 0.3, 0.7)
        base = 520
        dbl = ramp(t, 6.0, 1.4, e_io)
        for x, name, v, colr in ((150, 'convection', 300, CONV), (470, 'a control', 6, CTRL)):
            h = v * (1 + dbl)
            hh = min(h, 360)
            rrect(c, x - 70, base - hh * k, 140, max(hh * k, 3), 8, fill=colr, fa=0.85)
            text(c, name, x, base + 44, 25, 600, 'ink', k, 'center')
        text(c, '~2%', 470, base - 40, 34, 700, 'v', ramp(t, 2.5, 0.6), 'center', kind='mono')
        lab(c, 'inside the storm (App. B)', 470, base + 76, ramp(t, 2.5, 0.6), 'center', size=19)
        k6 = ramp(t, 6.0, 0.6)
        text(c, '× 2', 480, 90, 44, 300, 'y', k6, 'center', kind='italic')
        lab(c, 'the dial multiplies', 480, 130, k6, 'center', 'ink', 21)
        lab(c, 'the excess', 480, 156, k6, 'center', 'ink', 21)
        k12 = ramp(t, 12.0, 0.9, e_back)
        if k12 > 0:
            stamp(c, 'still a whisper', 470, 380, 'r', 1, k12, rot=-6, size=24)
        tag(c, ILLUS + ' (heights)', 20, 650, k, size=18)
        lab(c, 'Eq. 1, App. B  ·  arXiv:2611.25119', 20, 680, k, size=18)


# =============================================================== dose
class DoseScatter(Scene):
    """Our reading: deepening removed by zeroing the convection feature's excess (Fig. 2a) against each storm's best
    convection setting (Table 1). Haishen and Haiyan: most removed, lowest best setting, and they overshoot."""
    vertical = True
    dur = 36.0
    cues = [(0.3, 'draw'), (12.0, 'pop'), (24.0, 'pop')]
    BEST = dict(Ida=2.5, Michael=3, Haishen=1.5, Goni=3, Haiyan=1.25, Patricia=2.5, Wilma=3)

    def draw(self, c, t):
        d = tdata('fig2a.json')['conv_2401']
        ax = Axes(130, 70, 540, 450, (-0.5, 7.5), (1, 3.2))
        k = ramp(t, 0.3, 0.8)
        ax.draw(c, k, [0, 2, 4, 6], [1.5, 2, 2.5, 3], prog=k, fmt='×{:g}', xfmt='{:g}', zero=False)
        lab(c, 'best dial setting', 130, 46, k, size=20)
        lab(c, 'deepening removed at zero (hPa)', 400, 585, k, 'center', size=20)
        hot = ramp(t, 12.0, 0.8)
        for i, s in enumerate(STORMS):
            kk = ramp(t, 1.0 + 0.4 * i, 0.6, e_expo)
            if kk <= 0:
                continue
            X, Y = ax.px(d[s], self.BEST[s])
            red = s in ('Haishen', 'Haiyan')
            colr = 'r' if red and hot > 0 else ('v' if s == 'Patricia' else CONV)
            circle(c, X, Y, 12 + 4 * (red * hot), fill=colr, a=kk)
            name = s if s != 'Patricia' else 'Patricia (barely responds)'
            dy, dx, al = {'Michael': (-20, -6, 'right'), 'Goni': (38, 0, 'center'), 'Wilma': (-20, 8, 'left'),
                          'Ida': (40, 0, 'center'), 'Haishen': (-22, -10, 'right'), 'Haiyan': (40, -10, 'right'),
                          'Patricia': (-24, -12, 'left')}[s]
            text(c, name, X + dx, Y + dy, 21, 600, colr, kk, al)
        tag(c, READ + ': seven storms, a hint, not a result', 20, 640, ramp(t, 12.0, 0.6), size=19)
        k24 = ramp(t, 24.0, 0.8)
        lab(c, 'simpler reading: Haiyan was already nearly right (1.81 hPa)', 20, 668, k24, color='ink', size=18)
        lab(c, 'data: Fig. 2a, Table 1  ·  arXiv:2611.25119', 20, 694, k, size=17)
