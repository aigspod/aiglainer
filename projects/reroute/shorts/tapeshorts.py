"""Native 9:16 scenes for projects/reroute/shorts/{calendar,tape,dye,proof} (Bella; the long video is ../videos/tape).

Each scene has `vertical = True` and draws in aiglainer.short.BOX (720 x 700), origin top-left. Labels >= 19 px, numbers
>= 28 px. Drawing helpers come from ../videos/tape/tapekit.py and ../videos/earth/rrkit.py (both read-only here). Numbers:
the topic's data/paper_figs.json and projects/reroute/AGENTS.md. Pictures are illustrations and say so.

  calendar  CalMap (Fig. 4 left), CalPage (the calendar picture), CalBreak (the shortcut breaks)
  tape      TapeHide (the taped CO2 input), TapeHeat (heat added on top of the prediction), TapeIf (the "if")
  dye       DyeRun (our dye simulation + dials), DyeMaps (Fig. 6 b, d), DyeCurve (Fig. 2)
  proof     ProofLean (a machine-checked proof), ProofConds (two conditions), ProofLine (the line)
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, '..', 'videos', 'earth'), os.path.join(HERE, '..', 'videos', 'tape')):
    if _p not in sys.path:
        sys.path.insert(1, os.path.normpath(_p))
from tapekit import *


def foot(c, s, a=1.0, y=688):
    text(c, s, 20, y, 19, 400, 'muted', a, kind='mono')


# ---------------------------------------------------------------- a vertical emulator (illustration)
ROWS = [('the air now', 'ink'), ('sea temperature', SSTC), ('sea ice', '#9cc4f2'), ('CO₂', CO2C)]


def vemu(c, t, a=1.0, tape=0.0, heat=0.0, out=1.0, y0=40):
    if a <= 0:
        return
    with layer(c, a):
        nx, ny, nw, nh = 320, y0 + 60, 180, 250
        for i, (lab, cl) in enumerate(ROWS):
            yy = y0 + 20 + i * 88
            rrect(c, 10, yy, 250, 66, 14, fill='panel', fa=.92)
            rrect(c, 10, yy, 250, 66, 14, stroke=cl, sw=2.5)
            text(c, lab, 135, yy + 43, 26, 600, cl, 1, 'center')
            arrow(c, 266, yy + 33, nx - 8, ny + nh / 2 + (i - 1.5) * 40, cl if i < 3 or tape < .5 else 'muted', .8, 3, head=10)
            if i == 3 and tape > 0:
                with layer(c, tape):
                    with xform(c, 135, yy + 33, 1.0, -5):
                        rrect(c, -132 * tape, -26, 264 * tape, 52, 5, fill='#d8c79a', fa=.97)
                        text(c, 'fixed: 363 ppm', 0, 9, 26, 700, '#3a3530', ramp(tape, .6, .4), 'center', kind='mono')
        rrect(c, nx, ny, nw, nh, 24, fill='panel2', fa=.95)
        rrect(c, nx, ny, nw, nh, 24, stroke=BASE, sw=3)
        for j in range(3):
            for i in range(4):
                circle(c, nx + 40 + j * 50, ny + 50 + i * 50, 8, fill=BASE, a=.75 + .25 * math.sin(t * 2 + i + j))
        text(c, 'the network', nx + nw / 2, ny + nh + 34, 21, 500, 'muted', 1, 'center', kind='mono')
        if out > 0:
            ox, oy = 560, ny + nh / 2
            arrow(c, nx + nw + 6, oy, ox - 30, oy, 'ink', out, 4, head=14)
            rrect(c, ox - 20, oy - 60, 170, 120, 16, fill='panel', fa=.9 * out)
            rrect(c, ox - 20, oy - 60, 170, 120, 16, stroke='ink', sw=2.5, a=out)
            text(c, 'the air', ox + 65, oy - 8, 27, 600, 'ink', out, 'center')
            text(c, '6 h later', ox + 65, oy + 30, 22, 500, 'muted', out, 'center', kind='mono')
        if heat > 0:
            yy = y0 + 20 + 3 * 88 + 66
            hy = yy + 70
            pts = [(135, yy + 6), (135, hy - 20), (155, hy), (510, hy), (530, hy - 20), (530, ny + nh / 2 + 24)]
            draw_poly(c, pts, RR, heat, 6, prog=heat, glow=8)
            k = ramp(heat, .55, .45)
            circle(c, 530, ny + nh / 2, 24, fill='bg0', stroke=RR, sw=4, a=k)
            text(c, '+', 530, ny + nh / 2 + 12, 34, 700, RR, k, 'center')
            rrect(c, 210, hy - 32, 260, 64, 14, fill='panel', fa=.95 * k)
            rrect(c, 210, hy - 32, 260, 64, 14, stroke=RR, sw=2.5, a=k)
            text(c, 'known heating', 340, hy + 10, 26, 650, RR, k, 'center')


# ---------------------------------------------------------------- calendar
class CalMap(Scene):
    """Fig. 4 left: ACE2-ERA5 baseline, 1940-2020 mean 2 m temperature, CO2 held at 1940 minus historical; same SST, ice."""
    vertical = True
    dur = 12.0
    cues = [(0.3, 'pop')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .5)
        text(c, 'CO₂ held at 1940', 360, 50, 36, 700, 'ink', k, 'center')
        text(c, 'oceans exactly as they were', 360, 96, 30, 500, SSTC, k, 'center')
        fw, fh = figcard(c, 'fig4', 20, 150, w=680, a=k, src=(0, .08, .44, 1))
        kb = ramp(t, 4.0, .6)
        text(c, 'blue = colder land', 360, 150 + fh + 70, 40, 700, '#6c9fe0', kb, 'center')
        foot(c, 'Fig. 4 (left), one AI model, 1940-2020 average', ramp(t, .5, .5))


class CalPage(Scene):
    """The calendar is our picture; ppm values rounded historical (≈310 in 1940, ≈410 around 2019)."""
    vertical = True
    dur = 18.0
    cues = [(0.3, 'draw'), (8.0, 'pop')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .3)
        rising(c, 60, 60, 440, 220, k, .3 + .7 * ramp(t, 0.0, 3.5, e_io), ramp(t, 2.0, .6))
        tag(c, 'illustration: both rose together', 60, 340, k, size=19)
        kc = ramp(t, 7.8, .7, e_back)
        if kc > 0:
            flip = clamp((t - 9.5) / 2.5)
            calpage(c, 230, 380, 230, 'CO₂', f'{int(round(lerp(310, 410, e_io(flip))))}', f'≈ {int(round(lerp(1940, 2019, e_io(flip))))}', kc, -4)
            text(c, 'big number', 400, 450, 30, 700, 'y', kc * ramp(t, 11.0, .5))
            text(c, '= late', 400, 500, 30, 700, 'y', kc * ramp(t, 12.0, .5))
            text(c, '= warmer', 400, 550, 30, 700, 'y', kc * ramp(t, 13.0, .5))
            tag(c, 'our picture: CO₂ read as a calendar', 20, 688, kc, size=19)


class CalBreak(Scene):
    """Our picture of the shortcut breaking (illustration)."""
    vertical = True
    dur = 18.0
    cues = [(0.3, 'pop'), (6.0, 'impact')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .6)
        text(c, 'ordinary tests: CO₂ and oceans', 360, 50, 28, 600, 'ink', k, 'center')
        text(c, 'still rise together  ✓', 360, 92, 28, 600, 'f', k, 'center')
        kc = ramp(t, 5.8, .7, e_back)
        if kc > 0:
            calpage(c, 200, 160, 230, 'CO₂', '310', '≈ 1940', kc, -6)
            panel(c, 360, 190, 340, 120, kc, stroke=SSTC)
            text(c, 'the oceans:', 380, 240, 26, 600, 'muted', kc)
            text(c, 'still warm', 380, 286, 32, 700, SSTC, kc)
            kk = ramp(t, 9.0, .7)
            panel(c, 360, 340, 340, 120, kk, stroke='c')
            text(c, 'the calendar:', 380, 390, 26, 600, 'muted', kk)
            text(c, '“it’s 1940”', 380, 436, 32, 700, 'c', kk)
            text(c, 'so it takes back warmth', 360, 560, 32, 600, 'ink', ramp(t, 11.0, .6), 'center')
            text(c, 'the oceans should keep', 360, 604, 32, 600, 'ink', ramp(t, 11.0, .6), 'center')
        tag(c, 'illustration (our picture)', 20, 688, k, size=19)


# ---------------------------------------------------------------- tape
class TapeHide(Scene):
    """Eq. 3.3: the backbone always sees the reference s0 (363.43 ppm for SHiELD). Diagram: illustration."""
    vertical = True
    dur = 14.0
    cues = [(0.3, 'pop'), (3.0, 'draw')]

    def draw(self, c, t):
        vemu(c, t, ramp(t, 0.0, .5), tape=ramp(t, 3.0, 1.2), out=1, y0=90)
        text(c, 'whatever the real number is', 360, 590, 30, 600, 'y', ramp(t, 6.5, .6), 'center', kind='italic')
        foot(c, 'illustration of Eq. 3.3  ·  arXiv:2610.02252', ramp(t, .4, .5))


class TapeHeat(Scene):
    """Eq. 3.3-3.4, App. E.1: CO2's heating per layer from RRTMG, added on top of the network's output; fine-tune on the same
    factual data."""
    vertical = True
    dur = 20.0
    cues = [(0.3, 'draw'), (11.0, 'pop')]

    def draw(self, c, t):
        vemu(c, t, 1.0, tape=1.0, heat=ramp(t, .5, 2.5, e_io), out=1, y0=10)
        kr = ramp(t, 11.0, .7, e_back)
        if kr > 0:
            rrect(c, 60, 560, 600, 96, 16, fill='panel2', stroke='f', sw=3, fa=.95 * min(1, kr), a=min(1, kr))
            text(c, 'retrain on the same old records', 360, 600, 28, 700, 'f', kr, 'center')
            text(c, 'no new training runs', 360, 638, 24, 500, 'muted', kr, 'center')
        foot(c, 'illustration of Eq. 3.3  ·  App. E.1', 1.0, 690)


class TapeIf(Scene):
    """Sec. 3.4 intuition; App. E.1 (one climatological-mean atmosphere)."""
    vertical = True
    dur = 22.0
    cues = [(0.3, 'pop'), (11.0, 'stamp_soft')]

    def draw(self, c, t):
        for i, (a_, b_, cl, ti) in enumerate((('the record', 'what happened', ERA, 0.2), ('− heat handed in', 'from the calculation', RR, 1.4),
                                               ('= what’s left', 'nothing moves with CO₂', 'f', 2.8))):
            ki = ramp(t, ti, .6, e_expo)
            if ki > 0:
                panel(c, 60, 20 + i * 130, 600, 110, ki, stroke=cl)
                text(c, a_, 90, 20 + i * 130 + 52, 32, 700, cl, ki)
                text(c, b_, 90, 20 + i * 130 + 90, 24, 500, 'muted', ki, kind='italic')
        kf = ramp(t, 10.8, .6, e_back)
        if kf > 0:
            with xform(c, 360, 470, .9 + .1 * kf, -3):
                rrect(c, -300, -50, 600, 100, 14, stroke='y', sw=4, a=kf)
                text(c, '…if the heating is right', 0, 14, 36, 700, 'y', kf, 'center', kind='italic')
        kk = ramp(t, 14.5, .6)
        text(c, 'worked out once,', 360, 590, 30, 600, 'ink', kk, 'center')
        text(c, 'on one average atmosphere', 360, 634, 30, 600, 'ink', kk, 'center')
        foot(c, 'Sec. 3.4, App. E.1', ramp(t, .4, .5), 690)


# ---------------------------------------------------------------- dye
class DyeRun(Scene):
    """Our exact Fourier solution of the advection-diffusion equation (illustration); training pairs correlated 0.989."""
    vertical = True
    dur = 16.0
    cues = [(0.3, 'whoosh_soft'), (7.0, 'pop')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .5)
        dye(c, 150, 20, 420, 2.0 + t * .5, k, cspeed=1.0, diff=0.012)
        tag(c, 'our simulation of the same equation', 150, 470, k, size=19)
        kd = ramp(t, 7.0, .6)
        if kd > 0:
            u = .5 + .42 * math.sin(max(0, t - 8.0) * .8)
            dial(c, 200, 560, 62, u, 'current', BASE, kd)
            dial(c, 520, 560, 62, clamp(u + .04 * math.sin(t * 3)), 'spreading', SSTC, kd)
            text(c, 'moved together', 360, 572, 26, 700, 'y', kd * ramp(t, 9.0, .5), 'center', kind='italic')


class DyeMaps(Scene):
    """Fig. 6 (b) baseline and (d) ReRoute(c, D): error at each (c, D) setting, 100 steps ahead."""
    vertical = True
    dur = 18.0
    cues = [(0.3, 'pop'), (8.0, 'pop')]

    def draw(self, c, t):
        for i, (src_, lab, cl, ti) in enumerate((((.47, 0, .86, .49), 'original network', BASE, 0.0), ((.47, .48, .86, .95), 'rerouted', RR, 8.0))):
            ki = ramp(t, ti, .6)
            fw, fh = figcard(c, 'fig6', 20 + i * 360, 70, w=320, a=ki, src=src_)
            text(c, lab, 20 + i * 360 + 160, 70 + fh + 50, 30, 700, cl, ki, 'center')
        kf = ramp(t, 2.5, .6)
        text(c, 'fast current, slow spreading ↘', 20, 46, 22, 600, 'c', kf, kind='mono')
        circle(c, 292, 278, 28, stroke='c', sw=4, a=kf)
        text(c, 'darker red = bigger error', 360, 520, 28, 600, 'muted', ramp(t, 1.0, .6), 'center')
        foot(c, 'Fig. 6 (b, d)  ·  arXiv:2610.02252', 1.0, 690)


class DyeCurve(Scene):
    """Fig. 2 vector paths (data/paper_figs.json 'fig2'): mean error over 380 far-from-diagonal settings; printed step-100
    values 0.0784 / 0.0130 / 0.0082."""
    vertical = True
    dur = 22.0
    cues = [(0.3, 'draw'), (12.0, 'impact')]

    def draw(self, c, t):
        F = pdata()['fig2']
        k = ramp(t, 0.0, .5)
        ax = Axes(110, 80, 440, 330, (0, 100), (0, .085))
        ax.draw(c, k, [0, 50, 100], [0, .04, .08], grid=False)
        text(c, 'steps ahead', 550, 470, 22, 500, 'muted', k, 'right')
        text(c, 'error, far from training', 20, 40, 24, 600, 'muted', k)
        for key, cl, ti, lab, dy in (('baseline', BASE, .2, 'original', 8), ('reroute_cD', RR, 1.4, 'rerouted', 8)):
            P = np.array([[0, 0]] + F[key]); p = ramp(t, ti, 2.0, e_io)
            pts = ax.pts(P[:, 0], P[:, 1])
            draw_poly(c, pts, cl, k, 6, prog=p, glow=3)
            ex, ey = end_point(pts, p)
            text(c, f"{F['printed_step100'][key]:.4f}", ex + 12, ey + dy, 28, 700, cl, k * ramp(p, .9, .1), kind='mono')
            text(c, lab, ex + 12, ey + dy + 32, 22, 600, cl, k * ramp(p, .9, .1))
        kt = ramp(t, 4.0, .6)
        text(c, 'about a tenth', 360, 540, 40, 700, RR, kt, 'center')
        kc = ramp(t, 12.0, .7, e_back)
        if kc > 0:
            rrect(c, 40, 570, 640, 100, 14, fill='panel2', stroke='y', sw=3, fa=.95 * min(1, kc), a=min(1, kc))
            text(c, 'but it was handed', 360, 610, 26, 600, 'ink', kc, 'center')
            text(c, 'the dials’ exact effect', 360, 650, 30, 700, 'y', kc, 'center')
        foot(c, 'Fig. 2', k, 694)


# ---------------------------------------------------------------- proof
class ProofLean(Scene):
    """App. A.5: the core argument checked in Lean (about 900 lines). The scrolling lines are an illustration, not the code."""
    vertical = True
    dur = 14.0
    cues = [(0.3, 'tick'), (6.0, 'stamp_soft')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .5)
        rrect(c, 60, 20, 600, 420, 18, fill='#141621', stroke='line', sw=2, a=k, fa=k)
        for i in range(9):
            w = (180, 420, 300, 380, 240, 460, 200, 340, 280)[(i + int(t * 2)) % 9]
            ki = k * ramp(t, .2 + i * .25, .3)
            rrect(c, 100 + (i % 3) * 24, 60 + i * 40, w, 18, 6, fill=('g', 'f', 'y')[i % 3], a=ki, fa=.55 * ki)
        tag(c, 'illustration, not the real code', 70, 470, k, size=19)
        kf = ramp(t, 6.0, .6, e_back)
        if kf > 0:
            with xform(c, 360, 560, .9 + .1 * kf, -3):
                rrect(c, -290, -56, 580, 112, 14, stroke='f', sw=4, a=kf)
                text(c, 'checked by computer  ✓', 0, 14, 36, 700, 'f', kf, 'center')
        foot(c, 'App. A.5 (Lean)  ·  arXiv:2610.02252', k, 690)


class ProofConds(Scene):
    """Thm. 3.1 / A.1: condition 1 = Asm. A.2-A.3 (state-independent pathway), condition 2 = A.5 (Remark A.2)."""
    vertical = True
    dur = 28.0
    cues = [(0.3, 'pop'), (9.0, 'stamp_soft'), (15.0, 'pop'), (22.0, 'stamp_soft')]

    def draw(self, c, t):
        for i, (n, body, ti, flag, tf) in enumerate((('1', 'the same push in every situation', 0.3, 'real CO₂ heating: clouds, moisture', 9.0),
                                                      ('2', 'the records pin down the answer', 15.0, 'new combinations: unchecked', 22.0))):
            ki = ramp(t, ti, .6, e_expo)
            if ki <= 0:
                continue
            y = 20 + i * 330
            panel(c, 40, y, 640, 140, ki, stroke='y')
            text(c, n, 80, y + 92, 64, 300, 'y', ki, kind='italic')
            text(c, 'if', 150, y + 56, 26, 600, 'muted', ki)
            text(c, body, 150, y + 100, 30, 700, 'ink', ki)
            kf = ramp(t, tf, .6, e_back)
            if kf > 0:
                with xform(c, 360, y + 210, .9 + .1 * kf, -3):
                    rrect(c, -310, -44, 620, 88, 12, stroke='c', sw=4, a=kf)
                    text(c, flag, 0, 10, 27, 700, 'c', kf, 'center')
        foot(c, 'Thm. 3.1 / A.1, Asm. A.2-A.3, A.5; wording ours', ramp(t, .3, .5), 690)


class ProofLine(Scene):
    vertical = True
    dur = 12.0
    cues = [(0.3, 'impact')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .6)
        rich(c, 'A proof checked by machine', 360, 200, 40, 680, t, .2, .04, .4, k, 'center')
        rich(c, 'is not a {y:climate model}', 360, 270, 40, 680, t, 1.2, .04, .4, k, 'center')
        rich(c, 'checked by machine.', 360, 340, 40, 680, t, 2.2, .04, .4, k, 'center')
        text(c, 'full video: the trick, step by step', 360, 520, 28, 600, 'y', ramp(t, 4.0, .6), 'center', kind='italic')
