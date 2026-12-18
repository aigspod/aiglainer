"""Native 9:16 scenes for the shorts of the `understand` video (understand-slips, understand-thermometer).

Each scene has `vertical = True` and draws in aiglainer.short.BOX (720 x 700), origin top-left. Drawing helpers come from
../videos/understand/orchkit.py. The orchestra, slips, match and thermometer are ours (labelled); numbers: projects/mistic/AGENTS.md.

  slips        SlipsPush (illustration), SlipsShare (App. B1)
  thermometer  MatchInput (App. C6: +3 K at the start, 0.17 K cooler), MatchPush (illustration; Table 1, C7)
"""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos', 'understand'))
from orchkit import *

BW, BH = 720, 700


def src(c, s, y=690, a=1.0):
    text(c, s, BW / 2, y, 19, 400, 'muted', a, 'center', kind='mono')


class SlipsPush(Scene):
    vertical = True
    dur = 22.0
    cues = [(0.2, 'whoosh_soft'), (11.0, 'draw')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .5)
        lift = ramp(t, 8.5, 2.5, e_io)
        w = 540
        hit = ramp(t, 2.0, 2.0)
        sheets(c, 30, 430, w, k, {0: ('ocean', hit), 1: ('rain', ramp(t, 4.5, 1.5)), 2: ('wind', ramp(t, 4.5, 1.5) * .9)}, t * 1.6, gap=118, lift=max(.75 * ramp(t, 0, .1), lift), labels=False)
        rng = np.random.default_rng(6)
        for i in range(24):
            n = i % 4
            u, v = .42 + .34 * rng.random(), .3 + .42 * rng.random()
            x, y = sheet_xy(u, v, n, 30, 430, w, 118)
            t0 = 12.5 + i * .14
            kk = ramp(t, t0, .8, e_out)
            slip(c, x, y - 10 - 120 * (1 - kk), .72, (rng.random() - .5) * 26, ramp(t, t0, .3), rng.random() > .35)
        ka = window(t, .6, 8.0, .5, .5)
        text(c, 'ocean, moisture, winds', BW / 2, 630, 34, 600, HOT, ka, 'center')
        kb = ramp(t, 14.5, .6)
        slip(c, 150, 618, .9, -5, kb, True); text(c, 'louder', 186, 630, 32, 600, 'ink', kb)
        slip(c, 420, 618, .9, 4, kb, False); text(c, 'softer', 456, 630, 32, 600, 'ink', kb)
        src(c, 'illustration (our picture)', 690, k)


class SlipsShare(Scene):
    """App. B1: squared probe weight 38 % surface, 62 % air; 1 of 4 levels is the surface."""
    vertical = True
    dur = 26.0
    cues = [(0.2, 'whoosh'), (5.5, 'draw'), (11.0, 'pop')]

    def draw(self, c, t):
        for lab, frac, y, t0, s1, s2 in (('the chairs', .25, 70, 1.5, '1 in 4', '3 in 4'), ('the push', .38, 230, 5.5, '38%', '62%')):
            kk = ramp(t, t0, .9)
            kl = ramp(t, t0 - 1.2, .5)
            text(c, lab, 20, y - 18, 34, 600, 'ink', kl)
            bw = 680
            rrect(c, 20, y, bw, 88, 8, fill='faint', fa=.4 * kl)
            rrect(c, 20, y, bw * frac * kk, 88, 8, fill=HOT, fa=.95); rrect(c, 20 + bw * frac + 5, y, (bw * (1 - frac) - 5) * kk, 88, 8, fill=GUST, fa=.95)
            text(c, s1, 20 + bw * frac / 2, y + 57, 36, 700, '#ffffff', kk, 'center'); text(c, s2, 20 + bw * (1 + frac) / 2, y + 57, 36, 700, '#ffffff', kk, 'center')
        kl = ramp(t, .8, .5)
        circle(c, 200, 362, 12, fill=HOT, a=kl); text(c, 'surface', 222, 373, 30, 600, HOT, kl)
        circle(c, 420, 362, 12, fill=GUST, a=kl); text(c, 'air', 442, 373, 30, 600, GUST, kl)
        kr = ramp(t, 11.0, .6)
        if kr > 0:
            pill(c, BW / 2, 410, 'our reading', 'y', kr, size=22, cx=True)
            for s, colr, y, t0 in (('The AI knows warm water moves rain?', WET, 478, 12.5), ('Or the push changed the air directly?', GUST, 572, 16.0)):
                kk = ramp(t, t0, .6)
                rrect(c, 20, y, 680, 76, 14, fill='panel', fa=kk, stroke=colr, sw=3, a=kk)
                text(c, s, BW / 2, y + 49, 32, 600, colr, kk, 'center')
        src(c, 'push = squared probe weight, App. B1', 690, ramp(t, 5.5, .6))


def thermo(c, x, y, h, v, a=1.0):
    """A thermometer, bulb centre at (x, y); v 0-1 is how full the tube is."""
    if a <= 0:
        return
    rrect(c, x - 24, y - h, 48, h, 24, fill='#fffdf7', fa=a, stroke='muted', sw=4, a=a)
    circle(c, x, y, 46, fill='#fffdf7', a=a); circle(c, x, y, 46, stroke='muted', sw=4, a=a)
    circle(c, x, y, 34, fill=HOT, a=a)
    top = y - 30 - (h - 70) * clamp(v)
    rrect(c, x - 12, top, 24, y - top, 12, fill=HOT, fa=a)
    for i in range(1, 6):
        yy = y - 30 - (h - 70) * i / 6
        line(c, x + 30, yy, x + 46, yy, 'muted', a, 3)


def match(c, x, y, a, t):
    if a <= 0:
        return
    line(c, x + 8, y + 10, x + 130, y + 80, '#b08a4a', a, 10)
    f = 1 + .12 * math.sin(9 * t) + .06 * math.sin(17 * t)
    for r, colr, aa in ((34, 'y', .35), (24, HOT, .8), (12, '#f7c948', 1)):
        c.save(); c.translate(x, y - 8); c.scale(.75, 1.25 * f); circle(c, 0, 0, r, fill=colr, a=a * aa); c.restore()


class MatchInput(Scene):
    """App. C6: +3 K on the input's surface in the Nino 3.4 box, once at the start; the forecast comes out 0.17 K cooler."""
    vertical = True
    dur = 26.0
    cues = [(0.2, 'whoosh_soft'), (5.0, 'pop'), (10.0, 'ping'), (15.5, 'draw')]

    def draw(self, c, t):
        a1 = 1 - ramp(t, 15.2, .5)
        if a1 > 0:
            up = ramp(t, 1.0, 1.5) * (1 - ramp(t, 8.5, 1.5))
            text(c, 'the weather map it starts from', BW / 2, 36, 30, 600, 'ink', a1 * ramp(t, .1, .5), 'center')
            seats(c, 20, 66, 680, a1 * ramp(t, 0, .4), 'ocean', 1.1 * ramp(t, 1.0, 1.5) if t < 8.5 else 1.1 * up, t, sheet=True)
            kp = ramp(t, 4.0, .6, e_back)
            text(c, '+3 °C', BW / 2, 420, 92, 700, HOT, a1 * clamp(kp), 'center')
            text(c, 'warmed once, at the start', BW / 2, 466, 28, 500, 'muted', a1 * ramp(t, 4.6, .5), 'center')
            kr = ramp(t, 10.0, .7)
            rrect(c, 60, 500, 600, 150, 18, fill='panel', fa=a1 * kr, stroke=CHILL, sw=4, a=a1 * kr)
            text(c, '0.17 °C cooler', BW / 2, 574, 62, 700, CHILL, a1 * kr, 'center')
            text(c, 'the forecast that came out', BW / 2, 622, 28, 500, 'ink', a1 * kr, 'center')
            src(c, 'Appendix C6; map is an illustration', 690, a1 * ramp(t, 1, .5))
        k2 = ramp(t, 15.5, .7)
        if k2 > 0:
            v = .25 + .6 * window(t, 17.0, 21.5, 1.2, 2.0)
            thermo(c, 360, 540, 450, v, k2)
            match(c, 440, 470, k2 * window(t, 16.5, 21.5, .5, .8), t)
            kk = ramp(t, 19.0, .6)
            kj = k2 * ramp(t, 17.2, .5); text(c, 'the reading', 270, 250, 32, 600, HOT, kj, 'right'); text(c, 'jumps', 270, 290, 32, 600, HOT, kj, 'right'); text(c, 'the room', 480, 250, 32, 600, CHILL, kk); text(c, 'stays cold', 480, 290, 32, 600, CHILL, kk)
            src(c, 'illustration', 690, k2)


class MatchPush(Scene):
    vertical = True
    dur = 26.0
    cues = [(0.2, 'whoosh'), (9.0, 'tick'), (16.0, 'pop')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .5)
        n = 20 * ramp(t, 1.5, 6.0, e_lin)
        f = n / 20
        sheets(c, 30, 400, 540, k, {0: ('ocean', 1.1 * f), 1: ('rain', f), 2: ('wind', f)}, t * 1.6, gap=106, labels=False)
        rng = np.random.default_rng(6)
        for i in range(16):
            u, v = .42 + .34 * rng.random(), .3 + .42 * rng.random()
            x, y = sheet_xy(u, v, i % 4, 30, 400, 540, 106)
            kk = ramp(t, 1.0 + i * .1, .7, e_out)
            slip(c, x, y - 10 - 100 * (1 - kk), .66, (rng.random() - .5) * 26, ramp(t, 1.0 + i * .1, .3), rng.random() > .35)
        for r, (lab, m, y) in enumerate((('the match: 1 change', 1, 560), ('the push: 20 times', 20, 620))):
            kk = ramp(t, 8.5 + r * .9, .6)
            text(c, lab, 20, y + 20, 28, 600, 'ink', kk)
            for i in range(20):
                rrect(c, 318 + i * 19.6, y, 15, 26, 4, fill=(HOT if r else CHILL) if i < m else 'faint', fa=kk)
        src(c, 'illustration (our picture)', 690, k)
