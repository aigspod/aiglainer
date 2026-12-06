"""Cold open (Fig. 4 left panel early), title, how emulators work, the calendar shortcut (our picture), the costly fix
(Clark et al. 2026), the trick (Eq. 3.3, Fig. 1, App. E.1)."""
from rrkit import *


def hdr(scene, c, t, num, kick, title, sub=None):
    header(c, t, num, kick, title, sub=sub)


def calendar(c, x, y, s, a, ppm, year, warm, label=1.0):
    """A tear-off calendar page that reads a CO2 number as a year (our picture; illustration). Top-left (x, y), 300 x 340."""
    if a <= 0:
        return
    with layer(c, a):
        with xform(c, x, y, s):
            rrect(c, 0, 0, 300, 340, 18, fill=CARD, fa=1)
            rrect(c, 0, 0, 300, 74, 18, fill=CO2C, fa=1)
            rrect(c, 0, 50, 300, 24, 0, fill=CO2C, fa=1)
            for k in range(5):
                circle(c, 40 + k * 55, 18, 7, fill='#3a3530', a=.8)
            text(c, f'CO₂ {ppm} ppm', 150, 60, 30, 700, '#2b2530', label, 'center')
            text(c, year, 150, 210, 110, 700, '#2b2530', 1, 'center')
            text(c, 'warm' if warm > .5 else 'cool', 150, 290, 36, 600, SSTC if warm > .5 else '#3f77bd', label, 'center', kind='italic')


class ColdOpen(Scene):
    """Rising together (illustration); then CO2 held at 1940 while the oceans follow history; Fig. 4's baseline panel."""
    dur = 40.0
    fade_in = 0.8
    cues = [(0.4, 'whoosh_soft'), (8.0, 'draw'), (18.5, 'pop'), (28.0, 'riser')]

    def draw(self, c, t):
        x0, y0, w, h = 160, 300, 760, 420
        k = window(t, 0.2, 19.0, 1.0, .7)
        rising(c, x0, y0, w, h, k, ramp(t, 0.6, 6.0, e_io), ramp(t, 4.0, .8))
        if k > 0:
            tag(c, 'illustration: both rose over the same decades', x0, y0 + h + 90, k * ramp(t, 3.0, .8))
            kf = ramp(t, 8.5, 2.0, e_io)
            if kf > 0:
                yy = y0 + h - h * .06
                line(c, x0, yy, x0 + w * kf, yy, CO2C, k, 5, dash=[16, 12], glow=4)
                text(c, 'CO₂ held at 1940?', x0 + w * kf + 16, yy + 8, 28, 600, CO2C, k * ramp(t, 10.0, .6))
            k1 = window(t, 1.0, 8.6, .8, .5)
            if k1 > 0:
                text(c, 'one Earth,', 1240, 470, 72, 700, 'ink', k1)
                text(c, 'one history', 1240, 560, 72, 400, 'y', k1 * ramp(t, 2.5, .7), kind='italic')
            kq = ramp(t, 9.0, .7)
            if kq > 0:
                panel(c, 1200, 330, 620, 330, k * kq, stroke='y')
                rich(c, 'What if CO₂ {y:stayed at 1940},', 1236, 420, 40, 560, t, 9.2, .04, .5, k * kq)
                rich(c, 'and the oceans warmed {y:anyway}?', 1236, 486, 40, 560, t, 11.0, .04, .5, k * kq)
                rich(c, 'what does the gas do to the air directly?', 1236, 570, 28, 540, t, 14.0, .03, .5, k * kq * .8)
        km = ramp(t, 19.0, .9)
        if km > 0:
            text(c, 'expected: a small change', 1260, 330, 34, 500, 'muted', km * window(t, 19.0, 23.2, .6, .5), kind='italic')
            wd, hd = figcard(c, 'fig4', 150, 250, w=1040, a=km, src=(0, 0, .43, 1), label='Fig. 4, left: CO₂ held at 1940 minus real CO₂, 1940-2020 mean')
            rich(c, 'One AI model:', 1260, 420, 44, 560, t, 22.0, .04, .5, km)
            rich(c, 'much of the land {c:colder}', 1260, 490, 44, 560, t, 23.0, .04, .5, km)
            text(c, 'blue = colder  ·  same oceans', 1260, 560, 26, 500, 'muted', km * ramp(t, 24.0, .6), kind='mono')
            kp = ramp(t, 29.5, .7)
            if kp > 0:
                text(c, '✓  passed its ordinary tests', 1260, 680, 34, 600, 'g', kp)
            kf = ramp(t, 32.5, .8)
            if kf > 0:
                rich(c, 'Fix it with {y:only the history} we have?', 1260, 800, 40, 560, t, 32.6, .04, .5, kf)


class Title(TitleCard):
    dur = 9.0


class HowTheyWork(Scene):
    """Autoregressive emulators like ACE2 (Sec. 4.2, App. C): state + forcings -> state 6 h later; rolled out for years."""
    dur = 36.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (11.0, 'pop'), (19.0, 'draw'), (24.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '01', 'the question', 'How an AI *atmosphere* works')
        k = ramp(t, .5, 1.0)
        em = window(t, .5, 24.0, 1.0, .7)
        emulator(c, 300, 330, 1.12, em, t, glow_in=None if t > 6 else (0,), out=ramp(t, 11.0, .8))
        kl = ramp(t, 19.0, 1.0)
        if kl > 0 and em > 0:
            pts = [(1490, 645), (1490, 900), (230, 900), (230, 415), (290, 415)]
            draw_poly(c, pts, 'y', em, 4, prog=kl, glow=4, dash=[14, 10])
            if kl > .97:
                arrow(c, 250, 415, 294, 415, 'y', em, 4, head=14)
            text(c, 'feed it back in, for years', 860, 950, 30, 600, 'y', em * kl, 'center', kind='italic')
        k2 = ramp(t, 24.5, .8)
        if k2 > 0:
            panel(c, 220, 380, 680, 380, k2, stroke='f')
            text(c, 'what it practiced', 260, 450, 30, 500, 'muted', k2, kind='mono')
            text(c, 'continue', 260, 560, 64, 400, 'f', k2, kind='italic')
            text(c, 'history', 260, 640, 64, 700, 'ink', k2)
            kw = ramp(t, 27.0, .8)
            panel(c, 1020, 380, 680, 380, kw, stroke='y')
            text(c, 'what we want to ask', 1060, 450, 30, 500, 'muted', kw, kind='mono')
            text(c, 'what if?', 1060, 560, 64, 400, 'y', kw, kind='italic')
            rich(c, 'change {y:one thing}, keep the rest', 1060, 640, 36, 600, t, 29.0, .04, .5, kw)


class Calendar(Scene):
    """Sec. 1-2: SST and CO2 co-vary in the record. The calendar is our picture (illustration)."""
    dur = 40.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (9.0, 'pop'), (18.5, 'pop'), (27.0, 'riser')]

    def draw(self, c, t):
        hdr(self, c, t, '01', 'the question', 'CO₂ as a *calendar*')
        x0, y0, w, h = 160, 350, 760, 500
        rising(c, x0, y0, w, h, ramp(t, .4, .8), ramp(t, .6, 4.0, e_io), ramp(t, 3.0, .8))
        tag(c, 'illustration (our picture)', x0, y0 + h + 90, ramp(t, 1.0, .8))
        kc = ramp(t, 9.0, .9)
        if kc > 0:
            hold = ramp(t, 28.0, 1.2, e_io)
            ppm = int(round(lerp(lerp(310, 412, ramp(t, 10.0, 6.0, e_io)), 310, hold)))
            yr = lerp(1940, 2020, (ppm - 310) / 102)
            calendar(c, 1140, 360, 1.0, kc, ppm, f'{int(yr)}' if hold < .5 else '1940', 1 if hold < .5 else 0)
            # a moving marker on the curves shows where the "calendar" points
            u = (ppm - 310) / 102
            mx = x0 + w * u
            line(c, mx, y0, mx, y0 + h, 'y', kc * .8, 2, dash=[8, 8])
            text(c, 'big number = late = warm', 1490, 420, 32, 600, 'ink', kc * window(t, 11.0, 27.5, .6, .5))
        kt = window(t, 18.5, 27.5, .7, .5)
        if kt > 0:
            text(c, '✓  usual tests: same history', 1490, 520, 32, 600, 'g', kt)
            text(c, 'the two still rise together', 1490, 566, 26, 500, 'muted', kt)
        kb = ramp(t, 27.0, .8)
        if kb > 0:
            rich(c, 'Hold the calendar at {y:1940},', 1490, 440, 36, 400, t, 27.2, .04, .5, kb)
            rich(c, 'and the model {c:takes back} warming the warm seas should keep', 1490, 520, 32, 380, t, 30.5, .03, .5, kb)


class CostlyFix(Scene):
    """Clark et al. 2026 (arXiv:2606.07928): random-CO2 runs of a physics model. Scatter is an illustration."""
    dur = 30.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (5.0, 'draw'), (12.0, 'pop'), (19.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '01', 'the question', 'The costly fix: an *experiment*')
        x0, y0, s = 220, 340, 560
        k = ramp(t, .5, .8)
        if k > 0:
            line(c, x0, y0 + s, x0 + s, y0 + s, 'line', k, 2); line(c, x0, y0, x0, y0 + s, 'line', k, 2)
            text(c, 'CO₂ →', x0 + s, y0 + s + 40, 24, 500, CO2C, k, 'right', kind='mono')
            text(c, 'ocean warmth →', x0 - 16, y0 - 16, 24, 500, SSTC, k, kind='mono')
            rng = np.random.default_rng(5)
            for i in range(60):
                u = i / 59
                px = x0 + 30 + u * (s - 60); py = y0 + s - 30 - u * (s - 60) + 14 * rng.standard_normal()
                circle(c, px, py, 7, fill='ink', a=k * .75 * ramp(t, .5 + u * 1.5, .3))
            text(c, 'history', x0 + s + 24, y0 + 50, 30, 600, 'ink', k * ramp(t, 2.5, .6), kind='italic')
            kr = ramp(t, 5.0, .6)
            for i in range(70):
                px = x0 + 30 + rng.random() * (s - 60); py = y0 + 30 + rng.random() * (s - 60)
                circle(c, px, py, 7, fill=RR, a=kr * .85 * ramp(t, 5.0 + i * .05, .3))
            text(c, 'random-CO₂ runs', x0 + 20, y0 + s + 90, 28, 600, RR, kr)
            tag(c, 'illustration', x0 + s, y0 + s + 130, k, 'right')
        x = 1000
        k1 = ramp(t, 1.0, .7)
        if k1 > 0:
            rich(c, 'Run a {y:physics} climate model with CO₂ {y:set at random}', x, 420, 38, 780, t, 1.2, .04, .5, k1)
        k2 = ramp(t, 12.0, .7)
        if k2 > 0:
            text(c, '✓  its AI separated the two much better', x, 560, 32, 600, 'g', k2)
            note(c, 'Clark et al. 2026, arXiv:2606.07928', x, 600, k2, 17, 'muted')
        k3 = ramp(t, 19.0, .7)
        if k3 > 0:
            text(c, '✗  expensive', x, 700, 34, 600, 'c', k3)
            text(c, '✗  the real record ran once', x, 770, 34, 600, 'c', ramp(t, 22.0, .7))


class TheTrick(Scene):
    """Eq. 3.3: f = G(x, s0, z) + Γ(s0, s); Γ from RRTMG on one climatological-mean state, log(s/s0), each 6 h (App. E.1)."""
    dur = 52.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (6.0, 'pop'), (15.0, 'draw'), (31.0, 'pop'), (44.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '02', 'the trick', 'Tape over the dial, hand in the *heat*', sub='ReRoute (Eq. 3.3)')
        ke = window(t, .4, 44.0, .9, .7)
        emulator(c, 180, 380, 1.0, ke, t, tape=ramp(t, 7.0, 1.0, e_io), heat=ramp(t, 17.0, 2.2, e_io))
        x = 1420
        steps = [('1', 'cover the CO₂ input', 6.0), ('2', 'add CO₂’s known heating', 15.0), ('3', 'retrain, same records', 31.0)]
        for i, (n, s, ti) in enumerate(steps):
            ki = ramp(t, ti, .7) * ke
            if ki > 0:
                yy = 420 + i * 150
                panel(c, x - 20, yy - 60, 440, 110, ki, stroke='y' if t < ti + 9 and t >= ti else 'line')
                text(c, n, x + 10, yy + 14, 54, 300, 'y', ki, kind='italic')
                text(c, s, x + 70, yy + 6, 28, 600, 'ink', ki)
        k2 = window(t, 20.0, 31.0, .7, .5) * ke
        if k2 > 0:
            text(c, 'radiation code, run once, on one average atmosphere', 180, 960, 26, 500, RR, k2, kind='mono')
            text(c, 'added every 6 hours, on top of the prediction', 180, 1000, 26, 500, 'muted', k2, kind='mono')
        k3 = window(t, 31.5, 36.0, .6, .5) * ke
        if k3 > 0:
            a = (t - 31.5) * 3
            for j in range(3):
                circle(c, 790 + 190 * math.cos(a + j * 2.09), 600 + 190 * math.sin(a + j * 2.09), 9, fill='y', a=k3 * .8)
            text(c, 'same old data', 180, 980, 28, 600, 'y', k3 * window(t, 31.5, 36.0, .5, .5), kind='italic')
        kf = ramp(t, 44.0, .9)
        if kf > 0:
            figcard(c, 'fig1', 260, 330, w=1400, a=kf, label='Fig. 1: (b) fine-tune with CO₂ fixed and the known pathway added; (c) a what-if changes only the pathway')
        k4 = window(t, 36.0, 44.0, .7, .5)
        if k4 > 0:
            text(c, 'ReRoute', 180, 980, 44, 400, 'y', k4, kind='italic')
            text(c, 'a what-if changes only the heating', 420, 980, 28, 500, 'ink', k4)
