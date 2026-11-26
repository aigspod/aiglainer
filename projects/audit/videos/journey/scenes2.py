"""Scenes 2: dials on storms, a fair score, what it means (Gu & Last, arXiv:2611.25119v1). Facts and accuracy rules:
projects/audit/AGENTS.md. Charts: Fig. 2a and Fig. 4 from the vector figures (data/), Tables 1-3 typed in auditkit."""
import math
import numpy as np
from auditkit import *

# ======================================================================= DIALS ON STORMS
class StormProblem(Scene):
    """Under-deepening (illustration curves), hedging toward the average of possible futures (illustration), and the
    two ingredients with features: convection and low-level vorticity."""
    dur = 24.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (0.8, 'draw'), (6.5, 'draw'), (14.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '08', 'question two', 'Storms that stop *short*')
        ax = Axes(MX + 80, 330, 700, 440, (0, 96), (940, 1010))
        k = ramp(t, 0.6, 0.8)
        ax.draw(c, k, [0, 24, 48, 72, 96], [950, 970, 990, 1010], prog=k, fmt='{:.0f}', xfmt='{:g} h')
        xs = np.linspace(0, 96, 60)
        real = 1005 - 55 * (1 / (1 + np.exp(-(xs - 55) / 9)))
        fc = 1005 - 24 * (1 / (1 + np.exp(-(xs - 55) / 12)))
        curve(c, ax, xs, real, 'ink', k, ramp(t, 0.8, 2.0, e_io), 3.5)
        curve(c, ax, xs, fc, GC, k, ramp(t, 1.6, 2.0, e_io), 3.5)
        legend_item(c, ax.x + 420, ax.y + 30, 'ink', 'a real rapid deepener', k, size=20)
        legend_item(c, ax.x + 420, ax.y + 62, GC, 'the forecast, too shallow', k, size=20)
        tag(c, ILLUS + '  ·  the failure: DeMaria et al. 2025, cited in §3.2', ax.x, ax.y + ax.h + 80, k)
        # hedging: possible futures and their average
        kh = ramp(t, 6.5, 0.9)
        if kh > 0:
            bx = Axes(1080, 330, 620, 440, (0, 1), (0, 1))
            xs2 = np.linspace(0, 1, 40)
            ends = [0.08, 0.3, 0.55, 0.85]
            fut = [0.9 - (0.9 - e) * xs2 ** 1.6 for e in ends]
            for j, f_ in enumerate(fut):
                curve(c, bx, xs2, f_, 'v', kh * 0.7, ramp(t, 6.6 + 0.25 * j, 1.2, e_io), 2.2)
            curve(c, bx, xs2, np.mean(fut, 0), 'y', kh, ramp(t, 8.5, 1.5, e_io), 4.5)
            text(c, 'possible futures', bx.x + bx.w, bx.y + bx.h * 0.95, 22, 500, 'v', kh, 'right')
            text(c, 'their average: shallower', bx.x + bx.w, bx.y + bx.h * 0.46, 24, 600, 'y', ramp(t, 9.5, 0.8), 'right')
            tag(c, ILLUS + ': a common explanation, not tested here', bx.x, bx.y + bx.h + 80, kh)
        kp = ramp(t, 14.0, 0.8, e_expo)
        if kp > 0:
            pill(c, MX + 80, 905, 'deep convection: feature 2401', CONV, kp, size=24)
            pill(c, MX + 80, 965, 'spin near the surface (low-level vorticity): feature 3316', VORT, ramp(t, 14.6, 0.8, e_expo), size=24)

class Dial(Scene):
    """Eq. 1 with a bar picture (illustration): normal level, excess, alpha = 0 / 1 / 2; the fixed 1,500 km disk while the
    storm moves on (illustration)."""
    dur = 24.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (0.8, 'chime'), (8.0, 'pop'), (9.5, 'pop'), (11.0, 'pop'), (12.5, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '09', 'the dial', 'Multiply the *excess*')
        tex(c, 'dial', 560, 330, 58, ramp(t, 0.6, 0.8), reveal=ramp(t, 0.6, 1.4, e_io), glow=5)
        src(c, 'Eq. 1', 560, 400, ramp(t, 1.2, 0.8), 'center')
        base, y_bot, sc = 180, 860, 1.6
        normal, excess = 150, 120
        for i, (a_, lab, ti) in enumerate([(0, 'α = 0: excess removed', 8.0), (1, 'α = 1: unchanged', 9.0), (2, 'α = 2: doubled', 10.0)]):
            k = ramp(t, ti if i != 1 else 2.0, 0.8, e_expo)
            if k <= 0:
                continue
            x = MX + 60 + i * 260
            hn = normal * sc * 0.6
            he = excess * a_ * sc * 0.6 * k
            with layer(c, k):
                rrect(c, x, y_bot - hn, 120, hn, 6, fill='v', fa=0.55)
                if he > 0:
                    rrect(c, x, y_bot - hn - he, 120, he, 6, fill='y', fa=0.9)
                line(c, x - 14, y_bot - hn, x + 134, y_bot - hn, 'muted', 1, 2, dash=[6, 5])
                text(c, lab, x + 60, y_bot + 40, 21, 600, 'y' if a_ != 1 else 'ink', 1, 'center')
        note(c, 'normal level for that place and season (storm-free days)', MX + 60, 470, ramp(t, 2.0, 0.8), 17)
        legend_item(c, MX + 60, 505, 'y', 'the storm’s excess', ramp(t, 2.5, 0.8), size=20)
        tag(c, ILLUS, MX + 60, 950, ramp(t, 2.0, 0.8))
        # the fixed disk
        kd = ramp(t, 12.5, 0.9)
        if kd > 0:
            cx, cy, R = 1360, 670, 180
            with layer(c, kd):
                panel(c, 1080, 430, 640, 450)
                circle(c, cx, cy, R, fill='y', a=0.10)
                circle(c, cx, cy, R, stroke='y', sw=2.5)
                line(c, cx, cy, cx - R, cy, 'y', 1, 2, dash=[5, 4])
                text(c, '1,500 km', cx - R / 2, cy + 28, 20, 600, 'y', 1, 'center', kind='mono')
                pr = ramp(t, 13.5, 6.0, e_io)
                track = np.array([[cx, cy], [cx + 50, cy - 40], [cx + 120, cy - 100], [cx + 200, cy - 140], [cx + 300, cy - 160]])
                draw_poly(c, track, 'c', 1, 3, prog=pr, dash=[7, 6])
                px, py = end_point(track, max(pr, 0.001))
                circle(c, px, py, 13, fill='c', glow=8)
                text(c, 'centred where the storm was at the start; every 6 h for 96 h; never moved', 1100, 868, 18, 500, 'muted')
                tag(c, ILLUS + ' (App. B: "not recentered")', 1100, 468, 1)

class Removal(Scene):
    """Fig. 2a redrawn from data/fig2a.json: deepening removed at alpha = 0, convection / vorticity / controls."""
    dur = 27.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (1.0, 'draw'), (10.0, 'pop'), (18.5, 'stamp_soft')]
    ORDER = ['Ida', 'Wilma', 'Goni', 'Michael', 'Patricia', 'Haiyan', 'Haishen']

    def draw(self, c, t):
        hdr(self, c, t, '10', 'turned to zero', 'Storms deepen *less*')
        d = tdata('fig2a.json')
        ax = Axes(MX + 260, 300, 820, 560, (-1, 8), (0, 7))
        k = ramp(t, 0.6, 0.8)
        ax.draw(c, k, [0, 2, 4, 6, 8], [], prog=k, xfmt='{:g}', grid=True)
        text(c, 'deepening removed (hPa)', ax.x + ax.w / 2, ax.y + ax.h + 74, 22, 500, 'muted', k, 'center')
        for i, s in enumerate(self.ORDER):
            yv = 6.5 - i
            _, Y = ax.px(0, yv)
            text(c, s, ax.x - 20, Y + 8, 24, 500, 'ink', k, 'right')
            kk = ramp(t, 1.0 + 0.25 * i, 0.7, e_expo)
            X0, _ = ax.px(0, yv)
            for key, colr, dy in (('conv_2401', CONV, -9), ('vort_3316', VORT, 9)):
                v = d[key][s]
                Xv, _ = ax.px(v * kk, yv)
                line(c, X0, Y + dy, Xv, Y + dy, 'line', kk, 1.5)
                circle(c, Xv, Y + dy, 9, fill=colr, a=kk)
            circle(c, X0 + 2, Y, 7, stroke=CTRL, sw=2, a=ramp(t, 4.0, 0.8))
        legend_item(c, 1290, 330, CONV, 'convection (2401): median 2.5', k, size=20)
        legend_item(c, 1290, 362, VORT, 'vorticity (3316): median 3.0', k, size=20)
        legend_item(c, 1290, 394, CTRL, 'matched controls: typically < 0.1', ramp(t, 4.0, 0.8), size=20)
        src(c, 'Fig. 2a (read from the vector figure)', ax.x, ax.y + ax.h + 110, k)
        k10 = ramp(t, 10.0, 0.9, e_expo)
        if k10 > 0:
            card(c, 1290, 450, 480, 270, 'the catch', 'Inside the storm, the controls fire at about {c:2%} of the convection features’ level (App. B).', 'c', t, 10.0, size=28)
        k18 = ramp(t, 18.5, 0.9, e_expo)
        if k18 > 0:
            card(c, 1290, 745, 480, 210, 'not reported', 'Random-direction controls were run (convection only); {y:no results} are shown.', 'v', t, 18.5, size=28)

class Dose(Scene):
    """Table 1 dose-response: MSLP error vs alpha for all seven storms, convection (left) and vorticity (right)."""
    dur = 32.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (0.8, 'draw'), (8.5, 'stamp_soft'), (14.0, 'pop'), (22.0, 'draw')]
    HI = {'Ida': 'y', 'Haishen': 'c', 'Haiyan': 'r'}

    def panel_(self, c, t, key, x, t0, title, colr):
        ax = Axes(x, 340, 640, 460, (1, 3), (0, 17))
        k = ramp(t, t0, 0.8)
        ax.draw(c, k, ALPHAS, [0, 4, 8, 12, 16], prog=k, fmt='{:.0f}', xfmt='×{:g}')
        text(c, title, x, 310, 28, 600, colr, k)
        text(c, 'scaling factor α', x + 320, ax.y + ax.h + 72, 20, 500, 'muted', k, 'center')
        for j, s in enumerate(STORMS):
            ys = [T1[key][i][j] for i in range(len(ALPHAS))]
            hl = self.HI.get(s)
            emph = hl is not None and (s == 'Ida' or key == 'conv' and t > 14.0)
            cc = hl if emph else 'v'
            pr = ramp(t, t0 + 0.4 + 0.15 * j, 1.6, e_io)
            curve(c, ax, ALPHAS, ys, cc, k * (1.0 if emph else 0.55), pr, 3.6 if emph else 2.2, dots=emph, r=5)
            if emph and pr > 0.9:
                X, Y = ax.px(ALPHAS[-1], ys[-1])
                text(c, s, X + 14, Y + 8, 20, 600, cc, k)
        return ax

    def draw(self, c, t):
        hdr(self, c, t, '11', 'turned up', 'The *dose* matters')
        self.panel_(c, t, 'conv', MX + 80, 0.6, 'convection (2401)', CONV)
        self.panel_(c, t, 'vort', 1080, 22.0, 'vorticity (3316)', VORT)
        note(c, 'minimum-pressure error vs ERA5 (hPa), Table 1', 960, 1000, ramp(t, 0.6, 0.8), 17)
        k8 = ramp(t, 8.5, 0.9, e_back)
        if k8 > 0:
            stamp(c, '−51%: typical storm, best α each', 1380, 560, 'y', 1 - ramp(t, 20.5, 0.8), k8, rot=-4, size=26)
            note(c, 'each storm’s best α, picked after the fact', 1380, 630, k8 * (1 - ramp(t, 20.5, 0.8)), 17, 'muted', 'center')
        k14 = ramp(t, 14.0, 0.9)
        if k14 > 0 and t < 21.5:
            note(c, 'at ×3: Haishen 4.87 → 16.10, Haiyan 1.81 → 9.58', MX + 80, 935, k14 * (1 - ramp(t, 20.5, 0.8)), 20, 'c')
        k22 = ramp(t, 24.5, 0.9)
        if k22 > 0:
            note(c, 'at ×3 all seven improve (median −42%); six still falling', 1080, 935, k22, 18, VORT)
        src(c, 'Table 1', MX + 80, 1000, ramp(t, 0.6, 0.8))

# ======================================================================= A FAIR SCORE
class FairScore(Scene):
    """Table 3 medians (leave-one-out) and our arithmetic on why convection's held-out pick goes wrong."""
    dur = 30.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (3.0, 'draw'), (8.5, 'pop'), (13.5, 'pop'), (22.0, 'pop')]
    BARS = [('unmodified GraphCast', 'unmod', GC, 3.0), ('convection dial', 'conv', CONV, 8.5),
            ('vorticity dial', 'vort', VORT, 13.5), ('bias correction', 'bias', 'f', 15.0)]
    PICKS = [('Ida', '2.5', '1.5'), ('Michael', '3', '1.5'), ('Haishen', '1.5', '2.5'), ('Haiyan', '1.25', '2.5')]

    def draw(self, c, t):
        hdr(self, c, t, '12', 'a fair score', 'Leave one *out*')
        k = ramp(t, 0.6, 0.8)
        rich(c, 'Choose the setting on {y:six} storms; test it on the {y:seventh}.', MX + 20, 320, 36, 1500, t, 0.6, 0.03, 0.5)
        for i, (lab, key, colr, ti) in enumerate(self.BARS):
            kk = ramp(t, ti, 0.8, e_expo)
            hbar(c, MX + 20, 420 + i * 82, 520, 8.0, T3_MED[key], lab, colr, kk, ramp(t, ti, 1.3, e_io), h=48, fs=26,
                 lab_w=330, unit=' hPa')
        note(c, 'median minimum-pressure error over seven storms (lower is better)', MX + 20, 770, k, 17)
        note(c, 'the paper: this comparison favours the correction (tuned on rapid deepeners;', MX + 20, 860, ramp(t, 15.0, 0.8), 17, 'muted')
        note(c, 'it changes only the reported pressure, not the model\u2019s state)', MX + 20, 886, ramp(t, 15.0, 0.8), 17, 'muted')
        src(c, 'Table 3 (α and the correction fitted on the other six)', MX + 20, 800, k)
        kw = ramp(t, 10.0, 0.8, e_back)
        if kw > 0:
            stamp(c, 'typical error: worse', 1300, 470, 'c', 1, kw, rot=-5, size=26)
        # our arithmetic
        ko = ramp(t, 22.0, 0.9)
        if ko > 0:
            x0, y0 = 1180, 600
            with layer(c, ko):
                panel(c, x0, y0, 600, 330)
                text(c, 'storm', x0 + 30, y0 + 50, 22, 600, 'muted')
                text(c, 'wants', x0 + 300, y0 + 50, 22, 600, 'muted', 1, 'center')
                text(c, 'gets', x0 + 470, y0 + 50, 22, 600, 'muted', 1, 'center')
                for i, (s, want, got) in enumerate(self.PICKS):
                    yy = y0 + 100 + i * 52
                    text(c, s, x0 + 30, yy, 26, 500, 'ink')
                    text(c, '×' + want, x0 + 300, yy, 26, 600, 'f', 1, 'center', kind='mono')
                    text(c, '×' + got, x0 + 470, yy, 26, 600, 'c', 1, 'center', kind='mono')
                tag(c, OURS + ' on Table 1: the held-out pick', x0 + 30, y0 + 312, 1)
                note(c, 'helps five a little; wrecks two: Haishen +164%, Haiyan +317%', x0, y0 + 360, 1, 18, 'c')

class Fig4(Scene):
    """Fig. 4 redrawn (data/fig4_mslp.json): Ida, and Goni after the scored window (grey band = Fig. 4's window)."""
    dur = 22.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (0.8, 'draw'), (8.5, 'draw')]

    def storm(self, c, t, name, x, lo, hi, t0, ticks):
        d = tdata('fig4_mslp.json')[name]
        ax = Axes(x, 360, 680, 460, (0, 96), (lo, hi))
        k = ramp(t, t0, 0.8)
        w0, w1 = WINDOWS[name]
        X0, _ = ax.px(w0, lo)
        X1, _ = ax.px(w1, lo)
        rrect(c, X0, ax.y, X1 - X0, ax.h, 0, fill='faint', fa=0.35 * k)
        ax.draw(c, k, [0, 24, 48, 72, 96], ticks, prog=k, fmt='{:.0f}', xfmt='{:g} h')
        text(c, f'{name} {YEARS[name]}', x, 320, 30, 600, 'ink', k)
        for key, colr, dash, w_, dt in (('era5', ERA5, None, 4.0, 0.2), ('graphcast', GC, None, 3.0, 0.6),
                                        ('conv', CONV, [10, 6], 3.4, 1.0), ('vort', VORT, [4, 5], 3.4, 1.4)):
            xs = [p[0] for p in d[key]]
            ys = [p[1] for p in d[key]]
            curve(c, ax, xs, ys, colr, k, ramp(t, t0 + dt, 2.0, e_io), w_, dash=dash)
        note(c, f'scored window (grey): {w0}-{w1} h', x, ax.y + ax.h + 70, k * 0.9, 17)
        return ax

    def draw(self, c, t):
        hdr(self, c, t, '13', 'four days', 'Closing the *gap*')
        self.storm(c, t, 'Ida', MX + 80, 976, 1010, 0.6, [980, 990, 1000, 1010])
        ax = self.storm(c, t, 'Goni', 1060, 976, 1010, 8.5, [980, 990, 1000, 1010])
        k = ramp(t, 0.6, 0.8)
        for i, (colr, lab, dash) in enumerate([(ERA5, 'ERA5', False), (GC, 'GraphCast', False),
                                               (CONV, 'convection dial', True), (VORT, 'vorticity dial', True)]):
            legend_item(c, MX + 80 + i * 300, 950, colr, lab, k, dash=dash, size=20)
        kg = ramp(t, 11.0, 0.9)
        if kg > 0:
            X, Y = ax.px(78, 981.4)
            circle(c, X, Y, 26, stroke='c', sw=3, a=kg)
            line(c, X, Y + 26, X, ax.y + ax.h + 96, 'c', kg * 0.6, 1.4, dash=[4, 4])
            text(c, 'still deepening after the window', ax.x + ax.w, ax.y + ax.h + 118, 20, 600, 'c', kg, 'right')
            tag(c, READ + ' of Fig. 4', ax.x + ax.w, ax.y + ax.h + 142, kg, 'right')
        src(c, 'Fig. 4 (read from the vector figure; each storm’s best α)', MX + 80, 1000, k)

class AnswerKey(Scene):
    """The three numbers again with the paper's >40 hPa statement; Fig. 3 crop (115 / 163 / 190 / 213) and the second
    storm in its box (our identification)."""
    dur = 27.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (0.8, 'draw'), (10.5, 'pop'), (21.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '14', 'the answer key', 'A *blurry* answer key')
        x = 330
        k = ramp(t, 0.6, 0.8)
        f = pressure_axis(c, x, 330, 900, 860, 1015, k, ticks=(875, 900, 925, 950, 975, 1000))
        for p, lab, colr in ((872, 'on record', 'y'), (988, 'ERA5: the key', ERA5), (1002, 'GraphCast', GC)):
            yy = f(p)
            with layer(c, k):
                line(c, x, yy, x + 70, yy, colr, 1, 4)
                text(c, f'{p:,}', x + 86, yy + 10, 30, 700, colr, 1, kind='mono')
                text(c, lab, x + 200, yy + 9, 22, 500, 'muted')
        kb = ramp(t, 3.0, 1.0)
        if kb > 0:
            y0, y1 = f(988), f(872)
            line(c, x + 380, y0 + 20, x + 380, y0 + 20 + (y1 - y0 - 20) * kb, 'c', 1, 3)
            text(c, '~116 hPa', x + 400, (y0 + y1) / 2, 30, 600, 'c', kb)
            note(c, 'Patricia: our reading', x + 400, (y0 + y1) / 2 + 30, kb, 16, 'y')
            note(c, 'of Fig. 4 + NHC', x + 400, (y0 + y1) / 2 + 52, kb, 16, 'y')
            note(c, 'the paper: "more than 40 hPa" too shallow for these seven storms (§5)', MX - 20, 960, kb, 16, 'muted')
        # Fig. 3
        k3 = ramp(t, 10.5, 0.9, e_expo)
        fx, fy, fw = 1040, 300, 800
        w, h = figcard(c, 'fig3', fx, fy, w=fw, a=k3, k=k3, label='Fig. 3: Ida 2021, cyclone-feature strength at +48 h')
        if k3 > 0:
            note(c, '115 → 163 with convection doubled: about halfway back', fx, fy - 44, ramp(t, 14.0, 0.8), 17, CONV)
            note(c, '115 → 190 with vorticity doubled: most of the way (record-fed: 213)', fx, fy - 20, ramp(t, 14.0, 0.8), 17, VORT)
        k21 = ramp(t, 21.0, 0.9)
        if k21 > 0:
            sc = fw / 1716
            for yv in (185, 470, 757, 1043):
                circle(c, fx + 1405 * sc, fy + yv * sc, 24, stroke='c', sw=3, a=k21)
            text(c, 'a second storm, eastern Pacific', fx, fy + h + 70, 22, 600, 'c', k21)
            tag(c, READ + ': likely Hurricane Nora; the box sums both', fx, fy + h + 98, k21)

# ======================================================================= WHAT IT MEANS
class ThreeStories(Scene):
    """Three readings that fit the data (ours) and the paper's inconclusive activation-space test (§6)."""
    dur = 22.0
    chapter = 5
    cues = [(0.2, 'whoosh'), (0.8, 'pop'), (3.0, 'pop'), (5.2, 'pop'), (9.5, 'pop')]
    CARDS = [(0.8, 'a mechanism', 'The model’s version of how storms {y:really} grow.', 'f'),
             (3.0, 'a shortcut', 'Something that merely {y:goes along} with storms.', 'x'),
             (5.2, 'undoing blur', 'A push back against the {y:smoothing}, in a stormy direction.', 'c')]

    def draw(self, c, t):
        hdr(self, c, t, '15', 'what is it touching?', 'Three *stories*')
        for i, (ti, title, body, colr) in enumerate(self.CARDS):
            card(c, MX + i * 560, 320, 520, 300, title, body, colr, t, ti, size=30)
        k = ramp(t, 9.5, 0.9, e_expo)
        if k > 0:
            with layer(c, k):
                panel(c, MX, 680, W - 2 * MX, 230)
                text(c, 'a test that bears on blur (our reading): add the average gap between record-fed and free-running activations', MX + 30, 730, 26, 500, 'ink')
                stat(c, MX + 30, 840, '5 of 7', 'improve, using the other storms’ average', 'f', k, 52)
                stat(c, MX + 650, 840, '4 of 7', 'improve, using each storm’s own', 'c', k, 52)
                stamp(c, 'inconclusive (§6)', 1560, 800, 'v', 1, ramp(t, 13.0, 0.8, e_back), rot=-4, size=24)

class Hint(Scene):
    """Our reading: Fig. 2a removal (convection) vs Table 1's best convection alpha; Table 2's five SH storms."""
    dur = 26.0
    chapter = 5
    cues = [(0.2, 'whoosh'), (0.8, 'draw'), (11.0, 'pop'), (19.5, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '16', 'a hint', 'Can we predict the *dose*?')
        d = tdata('fig2a.json')['conv_2401']
        best = {s: ALPHAS[int(np.argmin([T1['conv'][i][j] for i in range(len(ALPHAS))]))] for j, s in enumerate(STORMS)}
        ax = Axes(MX + 120, 330, 720, 470, (-0.5, 7.5), (1, 3.2))
        k = ramp(t, 0.6, 0.8)
        ax.draw(c, k, [0, 2, 4, 6], [1, 1.5, 2, 2.5, 3], prog=k, fmt='×{:g}', xfmt='{:g}')
        text(c, 'deepening removed at zero (hPa, Fig. 2a)', ax.x + ax.w / 2, ax.y + ax.h + 72, 20, 500, 'muted', k, 'center')
        text(c, 'best convection setting (Table 1)', ax.x, ax.y - 20, 20, 500, 'muted', k)
        for i, s in enumerate(STORMS):
            kk = ramp(t, 1.0 + 0.3 * i, 0.7, e_expo)
            X, Y = ax.px(d[s], best[s])
            hot = s in ('Haishen', 'Haiyan')
            flat = s == 'Patricia'
            colr = 'c' if hot else ('v' if flat else CONV)
            circle(c, X, Y, 11, fill=colr, a=kk, glow=6 if hot else 0)
            lab = s + (' (barely responds)' if flat else '')
            dx, dy, al = {'Michael': (-16, -14, 'right'), 'Goni': (-16, 30, 'right'), 'Wilma': (18, -14, 'left'),
                          'Ida': (18, -14, 'left'), 'Patricia': (0, 38, 'left'), 'Haishen': (-18, -12, 'right'),
                          'Haiyan': (-18, 18, 'right')}[s]
            text(c, lab, X + dx, Y + dy, 20, 600, colr, kk, al)
        tag(c, READ + ': seven storms, a pattern, not a result', ax.x, ax.y + ax.h + 110, k)
        note(c, 'simpler reading: Haiyan was already nearly right (1.81 hPa), so any push overshoots', ax.x, ax.y + ax.h + 138, ramp(t, 14.0, 0.8), 17, 'muted')
        k11 = ramp(t, 11.0, 0.9, e_expo)
        if k11 > 0:
            rich(c, 'Removal is measured {y:at forecast time}, without the answer.', ax.x, 1000, 30, 900, t, 11.1, 0.03, 0.5)
        # Table 2
        k2 = ramp(t, 19.5, 0.9)
        if k2 > 0:
            x0, y0 = 1160, 330
            with layer(c, k2):
                text(c, 'Southern Hemisphere, convection group at ×2', x0, y0, 22, 600, 'ink')
                for i, (s, u, a2) in enumerate(T2):
                    yy = y0 + 40 + i * 78
                    text(c, s, x0, yy + 24, 20, 500, 'ink')
                    pr = ramp(t, 19.8 + 0.2 * i, 1.0, e_io)
                    rrect(c, x0 + 170, yy + 4, 40 * u * pr, 22, 4, fill=GC, fa=0.8)
                    rrect(c, x0 + 170, yy + 30, 40 * a2 * pr, 22, 4, fill=CONV, fa=0.9)
                    text(c, f'{u:.2f} → {a2:.2f}', x0 + 170 + 40 * max(u, a2) + 12, yy + 36, 18, 600, 'f' if a2 < u else 'c', pr, kind='mono')
                legend_item(c, x0, y0 + 450, GC, 'unmodified', 1, size=18)
                legend_item(c, x0 + 200, y0 + 450, CONV, 'α = 2', 1, size=18)
                src(c, 'Table 2 (4 of 5 improve)', x0, y0 + 490, 1)
                tag(c, OURS + ': ×2 is the best single setting on the seven', x0, y0 + 518, 1)

class AuditNeeds(Scene):
    """Our checklist for an audit, then credit (pre-registration, code, candour)."""
    dur = 26.0
    chapter = 5
    cues = [(0.2, 'whoosh'), (0.8, 'pop'), (10.0, 'pop'), (17.0, 'chime')]
    ITEMS = [(0.8, 'comparison features {y:as active} in the storm'), (3.0, '{y:usual values} instead of zero'),
             (5.5, 'one nudge, then let the model {y:run free}'), (10.0, 'scores against {y:measured} storms (also the paper\u2019s plan)'),
             (12.5, 'false alarms: does it {y:invent} a hurricane?')]

    def draw(self, c, t):
        hdr(self, c, t, '17', 'an audit', 'What an audit would *need*')
        for i, (ti, s) in enumerate(self.ITEMS):
            k = ramp(t, ti, 0.7, e_expo)
            if k <= 0:
                continue
            yy = 320 + i * 96
            with layer(c, k):
                rrect(c, MX + 20, yy - 30, 40, 40, 8, stroke='y', sw=2.5)
                rich(c, s, MX + 90, yy, 34, 1000, t, ti + 0.1, 0.02, 0.4)
        tag(c, 'our list', MX + 20, 820, ramp(t, 1.0, 0.8))
        card(c, 1240, 330, 540, 380, 'credit', 'A plan {f:registered in advance}, {f:public code}, and the inconvenient numbers reported by the authors themselves.', 'f', t, 17.0, size=30)

class Questions(Scene):
    dur = 22.0
    chapter = 5
    cues = [(0.2, 'whoosh'), (2.0, 'pop'), (8.5, 'pop'), (14.5, 'pop')]
    QS = [('If a part of a model matters but {y:means nothing} to us, should an auditor care more, or less?', 2.0),
          ('What experiment would tell a dial that {y:undoes blur} from one that touches how storms grow?', 8.5),
          ('If the answer key is {y:blurry}, what should we score these models against?', 14.5)]

    def draw(self, c, t):
        hdr(self, c, t, '18', 'to think about', 'Questions to *sit* with')
        question_cards(c, t, self.QS, y0=360, dy=190, h=150, size=36)

class End(EndCard):
    TAKE = ('Features can be {y:handles} that move a forecast. Moving a forecast isn’t the same as '
            '{y:understanding} the storm.')
    STATS = [('+19%', 'one mesh feature at zero (Fig. 1)', 'y'),
             ('7.43 vs 6.40', 'convection vs none, fair (Table 3)', CONV),
             ('2.54 vs 2.28', 'vorticity vs bias fix (Table 3)', VORT)]
