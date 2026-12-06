"""The dye toy (Figs. 2, 6), the promise (Thm. 3.1 / A.1), the leak (our reading), what it bought (Fig. 3), questions, end."""
from tapekit import *


def hdr(scene, c, t, num, kick, title, sub=None):
    header(c, t, num, kick, title, sub=sub)


class DyeToy(Scene):
    """Sec. 4.1, App. B. Moving dye: our exact Fourier solution of the same equation (illustration). Error maps: Fig. 6
    crops (a, b, d). Curves: Fig. 2 vector paths (data/paper_figs.json 'fig2'), mean over 380 far-from-diagonal settings."""
    dur = 62.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (11.5, 'pop'), (20.0, 'whoosh_soft'), (29.0, 'pop'), (39.0, 'draw'), (49.5, 'impact')]

    def draw(self, c, t):
        hdr(self, c, t, '06', 'the toy', 'A puff of *dye*')
        k = window(t, .4, 19.6, .8, .6)
        if k > 0:
            dye(c, MX + 60, 330, 600, 2.0 + t * .45, k, cspeed=1.0, diff=0.012)
            tag(c, DYE_LABEL, MX + 60, 975, k)
            text(c, 'current  →', MX + 60 + 600, 310, 26, 600, 'muted', k * ramp(t, 4.0, .6), 'right', kind='mono')
            kd = k * ramp(t, 11.5, .7)
            if kd > 0:
                u = .5 + .42 * math.sin(max(0, t - 12.5) * .7)
                v = clamp(u + .04 * math.sin(t * 3.1))
                dial(c, 1120, 500, 130, u, 'current speed', BASE, kd, 'c')
                dial(c, 1520, 500, 130, v, 'spreading', SSTC, kd, 'D')
                rich(c, 'in training: they moved {y:together}', 1320, 820, 36, 760, t, 15.5, .03, .4, kd * ramp(t, 15.5, .6), 'center')
                text(c, 'correlation 0.989', 1320, 870, 26, 500, 'muted', kd * ramp(t, 16.5, .6), 'center', kind='mono')
        k = window(t, 20.0, 38.6, .8, .6)
        if k > 0:
            y0, w = 340, 500
            crops = ((.05, 0, .47, .49, 'training pairs', 'muted', 20.2), (.47, 0, .86, .49, 'original network', BASE, 20.8),
                     (.47, .48, .86, 1.0, 'rerouted', RR, 29.2))
            for i, (a0, b0, a1, b1, lab, cl, ti) in enumerate(crops):
                ki = k * ramp(t, ti, .8)
                x = MX + 20 + i * (w + 60)
                fw, fh = figcard(c, 'fig6', x, y0, w=w, a=ki, src=(a0, b0, a1, b1))
                text(c, lab, x + w / 2, y0 + fh + 60, 34, 650, cl, ki, 'center')
            text(c, 'darker red = bigger error', MX + 20 + 1.5 * (w + 60) + w / 2, 960, 26, 500, 'muted', k * ramp(t, 22.0, .6), 'center', kind='mono')
            kf = k * ramp(t, 24.0, .6)
            if kf > 0:
                bx = MX + 20 + (w + 60)
                circle(c, bx + .88 * w, y0 + .84 * w * .77, 40, stroke='c', sw=5, a=kf)
                text(c, 'fast current, slow spreading ↘', bx + w, y0 - 24, 24, 600, 'c', kf, 'right', kind='mono')
            note(c, 'Fig. 6 (a, b, d): error 100 steps ahead at each pair of dial settings  ·  ' + ARXIV, MX, 1010, k, 17)
        k = ramp(t, 39.0, .8)
        if k > 0:
            F = pdata()['fig2']
            ax = Axes(MX + 90, 360, 820, 520, (0, 100), (0, .085))
            ax.draw(c, k, [0, 25, 50, 75, 100], [0, .02, .04, .06, .08], grid=False)
            text(c, 'steps ahead', ax.x + ax.w, ax.y + ax.h + 76, 26, 500, 'muted', k, 'right')
            text(c, 'average error, far from training', ax.x, ax.y - 22, 26, 500, 'muted', k)
            for key, cl, ti, lab in (('baseline', BASE, 39.4, 'original'), ('reroute_D', RRD, 40.6, 'one dial rerouted'), ('reroute_cD', RR, 41.4, 'both rerouted')):
                P = np.array([[0, 0]] + F[key])
                p = ramp(t, ti, 2.0, e_io)
                draw_poly(c, ax.pts(P[:, 0], P[:, 1]), cl, k, 6, prog=p, glow=3)
                ex, ey = end_point(ax.pts(P[:, 0], P[:, 1]), p)
                v = F['printed_step100'][key]
                text(c, f'{v:.4f}', ex + 16, ey + (10 if key == 'baseline' else (-6 if key == 'reroute_D' else 26)), 26, 700, cl, k * ramp(p, .9, .1), kind='mono')
                legend_item(c, ax.x + 40, ax.y + 30 + ('baseline', 'reroute_D', 'reroute_cD').index(key) * 44, cl, lab, k * ramp(t, ti, .5), size=26)
            kt = ramp(t, 43.0, .7)
            text(c, 'about a tenth', 1180, 470, 60, 700, RR, kt)
            text(c, 'of the original’s error', 1180, 520, 30, 500, 'ink', kt)
            text(c, 'still growing, far more slowly', 1180, 580, 28, 500, 'muted', ramp(t, 46.0, .6), kind='italic')
            kc = ramp(t, 49.5, .8, e_expo)
            if kc > 0:
                panel(c, 1200, 650, 600, 280, kc, stroke='y')
                text(c, 'it was given the dials’ exact effect', 1230, 705, 28, 650, 'y', kc)
                text(c, '✓  the plumbing works', 1230, 775, 30, 600, 'f', ramp(t, 53.0, .6))
                text(c, '?  partial physics enough: not shown', 1230, 835, 30, 600, 'c', ramp(t, 56.0, .6))
            src(c, 'Fig. 2, redrawn from the paper’s vector paths; numbers printed in the paper', MX, 1010, k)


class ThePromise(Scene):
    """Sec. 3.4, Thm. 3.1 / A.1; condition 1 = Asm. A.2-A.3, condition 2 = A.5 (Remark A.2). A.4 is in the show notes.
    App. A.5: the Lean check."""
    dur = 52.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (13.5, 'pop'), (22.0, 'stamp_soft'), (25.5, 'pop'), (33.0, 'stamp_soft'), (38.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '07', 'the promise', 'Under which *conditions*?')
        k = ramp(t, .5, .8)
        rich(c, 'records + the known path {y:pin down} a what-if answer, if…', MX, 330, 38, 1600, t, 1.0, .03, .4, k)
        for i, (title, body, ti, flag, tf, fc) in enumerate((
                ('1', 'one door, the same push everywhere', 13.5, 'the bitter night strains it', 22.0, 'c'),
                ('2', 'the records pin down the answer you ask about', 25.5, 'new combinations: data can’t check it', 33.0, 'c'))):
            ki = ramp(t, ti, .7, e_expo)
            if ki <= 0:
                continue
            y = 400 + i * 190
            panel(c, MX, y, 1100, 160, ki, stroke='y')
            text(c, title, MX + 50, y + 106, 80, 300, 'y', ki, kind='italic')
            text(c, body, MX + 140, y + 92, 36, 600, 'ink', ki)
            kf = ramp(t, tf, .6, e_back)
            if kf > 0:
                with xform(c, MX + 1160, y + 40, .9 + .1 * kf, -4):
                    rrect(c, 0, 0, 540, 90, 12, stroke=fc, sw=4, a=kf)
                    text(c, flag, 270, 56, 25, 700, fc, kf, 'center')
        kl = ramp(t, 38.0, .8)
        if kl > 0:
            panel(c, MX, 800, W - 2 * MX, 170, kl, stroke='g')
            text(c, 'Lean (a proof language): the logic checked by computer', MX + 40, 860, 32, 600, 'ink', kl)
            text(c, '✓ the conclusion follows from the conditions', MX + 40, 920, 30, 600, 'f', ramp(t, 41.0, .6))
            text(c, '× whether the climate meets them', MX + 900, 920, 30, 600, 'c', ramp(t, 45.5, .6))
        src(c, 'Thm. 3.1 / A.1, Asm. A.2-A.3 and A.5, Remark A.2, App. A.5; wording ours', MX, 1010, k)


class TheLeak(Scene):
    """Our reading (topic AGENTS.md "Our reading"); Sec. 5 limits; App. E.1. The aside: Barnes, Howard, McKinnon 2026,
    arXiv:2612.03601, Fig. 17."""
    dur = 44.0
    chapter = 5
    cues = [(0.2, 'whoosh'), (10.5, 'pop'), (17.0, 'draw'), (28.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '08', 'the catch', 'Where could it *leak*?')
        k = window(t, .5, 27.6, .8, .6)
        if k > 0:
            emulator(c, MX, 330, .95, k, t, tape=1, heat=1, glow_in=(1,) if t > 10.5 else None)
            kl = k * ramp(t, 3.0, .8)
            if kl > 0:
                rrect(c, 1270, 380, 520, 150, 16, fill='panel', fa=.9 * kl)
                rrect(c, 1270, 380, 520, 150, 16, stroke=CO2C, sw=3, a=kl)
                text(c, 'heating off a little?', 1300, 435, 32, 650, CO2C, kl)
                text(c, 'a leftover piece of CO₂’s effect', 1300, 490, 28, 500, 'ink', kl)
            kp = k * ramp(t, 17.0, 2.0, e_io)
            if kp > 0:
                pts = [(1262, 455), (1000, 300), (640, 300), (420, 492)]
                draw_poly(c, smooth_curve(pts[::-1], 80)[::-1], CO2C, k, 5, prog=kp, dash=[14, 10], glow=4)
                rich(c, 'pinned on the {c:seas}?', 1300, 650, 40, 520, t, 18.0, .03, .4, k * ramp(t, 18.0, .6))
                text(c, 'a smaller version of the same mistake', 1300, 710, 28, 500, 'muted', k * ramp(t, 20.0, .6), kind='italic')
                text(c, 'never tested: a deliberately wrong path', 1300, 880, 28, 600, 'y', k * ramp(t, 23.5, .6))
            tag(c, 'our reading, not a finding of the paper', MX, 1010, k * ramp(t, 17.0, .6))
        k2 = ramp(t, 28.0, .8)
        if k2 > 0:
            card(c, MX + 120, 360, 1440, 420, k2, 'another group’s toy planet', None, 'muted', 34)
            for i, (lab, res, cl, ti) in enumerate((('physics handed in, input still visible', 'it learned to cancel the physics', 'c', 29.5),
                                                    ('physics handed in, input hidden', 'the version ReRoute uses', 'f', 34.0))):
                ki = ramp(t, ti, .6)
                text(c, lab, MX + 160, 500 + i * 130, 32, 600, 'ink', ki)
                text(c, '→  ' + res, MX + 160, 548 + i * 130, 30, 500, cl, ki)
            note(c, 'Barnes, Howard, McKinnon 2026, arXiv:2612.03601 (Fig. 17)', MX + 120, 820, k2, 17)


class WhatItBought(Scene):
    """Fig. 3, Sec. 4.2.1, App. F.1 (data/paper_figs.json 'fig3'); App. D (cost). Change % is ours except 18.2 and 31.8."""
    dur = 50.0
    chapter = 5
    cues = [(0.2, 'whoosh'), (9.0, 'draw'), (22.0, 'pop'), (35.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '09', 'the climate exams', 'What it *bought*')
        F = pdata()['fig3']; k = ramp(t, .5, .8)
        x0, y0, bw, vmax = 640, 330, 760, .17
        order = (2, 3, 1, 0)
        times = {2: 9.5, 3: 12.5, 1: 22.5, 0: 4.0}
        legend_item(c, 1200, 300, BASE, 'original', k, size=26); legend_item(c, 1450, 300, RR, 'rerouted', k, size=26)
        for j, i in enumerate(order):
            y = y0 + j * 150
            ti = times[i]
            ki = k * ramp(t, ti, .6)
            text(c, F['tests'][i].replace('CO2 x4', 'CO\u2082 ×4').replace('CO2', 'CO\u2082'), x0 - 30, y + 34, 32, 650, 'ink', ki, 'right')
            text(c, F['sub'][i], x0 - 30, y + 72, 22, 500, 'muted', ki, 'right', kind='mono')
            hbar(c, x0, y, bw, 40, F['baseline'][i], vmax, BASE, t, ti, a=k, fmt='{:.4f}', size=26)
            hbar(c, x0, y + 50, bw, 40, F['reroute'][i], vmax, RR, t, ti + .5, a=k, fmt='{:.4f}', size=26)
            ch = (F['reroute'][i] / F['baseline'][i] - 1) * 100
            lab = {2: '−18%', 3: '−32%', 1: '+6% (worse)', 0: '−9%'}[i]
            cl = 'f' if ch < 0 else 'c'
            text(c, lab, 1800, y + 66, 40 if i in (1, 2, 3) else 30, 700, cl, ki * ramp(t, ti + 1.2, .5), 'right')
        kh = ramp(t, 22.0, .6) * (1 - ramp(t, 34.5, .5))
        if kh > 0:
            rrect(c, MX - 10, y0 + 2 * 150 - 18, W - 2 * MX + 20, 132, 14, stroke='y', sw=3, a=kh)
            text(c, 'the authors: “comparable”', 1800, y0 + 2 * 150 + 110, 22, 600, 'y', kh, 'right', kind='mono')
        text(c, 'error score, lower is better, one number across 51 quantities', x0, 940, 24, 500, 'muted', k, kind='mono')
        kc = ramp(t, 35.0, .8, e_expo)
        if kc > 0:
            with layer(c, kc):
                rrect(c, 0, 0, W, H, 0, fill='bg0', fa=.82)
                panel(c, 360, 380, 1200, 360, 1, stroke='y')
                text(c, '2 graphics chips, under a day', 400, 460, 44, 650, 'y')
                text(c, 'not shown: the model trained on the', 400, 560, 34, 500, 'ink', ramp(t, 39.0, .6))
                text(c, 'expensive random runs, on these exams', 400, 610, 34, 500, 'ink', ramp(t, 39.0, .6))
                text(c, 'so: how close does the cheap fix get?', 400, 690, 32, 500, 'c', ramp(t, 42.5, .6), kind='italic')
        src(c, 'Fig. 3 (α), App. F.1; App. D (cost); −9% and +6% our arithmetic', MX, 1010, k)


class Questions(Scene):
    dur = 28.0
    chapter = 6
    cues = [(0.2, 'whoosh'), (3.0, 'pop'), (11.5, 'pop'), (20.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '10', 'questions', 'To *think* about')
        question_cards(c, t, [('If you only know a cause’s first effect, {y:how wrong can it be} before the trick stops helping?', 3.0),
                              ('What test tells a model with the right answer from one that {y:stopped listening}?', 11.5),
                              ('Where else could you {y:hide a cause} and hand in what you know instead?', 20.0)],
                       y0=310, dy=225, h=195, size=36)


class End(Scene):
    dur = 20.0
    fade_out = 2.0
    cues = [(0.2, 'chime'), (16.0, 'outro')]

    def draw(self, c, t):
        k = ramp(t, .2, 1)
        house(c, 580, 150, .8, k, t, outside=.8, attic=.9, indoor=.75, tape=ramp(t, 1.0, .8))
        calc(c, 1300, 330, 1.0, ramp(t, 2.5, .7))
        tag(c, ILLUS, W / 2, 700, k, 'center')
        rich(c, 'Tape over the dial, and {y:hand in what you know}.', W / 2, 790, 46, 1600, t, .8, .05, .5, 1, 'center')
        rich(c, 'The world you’re asking about {y:never happened}.', W / 2, 855, 40, 1600, t, 7.0, .05, .5, 1, 'center')
        k = ramp(t, 4, .9)
        text(c, CITE, W / 2, 950, 21, 500, 'muted', k, 'center')
        text(c, ARXIV + '   ·   an unofficial explainer, not made by the authors', W / 2, 990, 21, 500, 'g', k, 'center', kind='mono')
