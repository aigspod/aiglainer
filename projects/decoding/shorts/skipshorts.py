"""Native 9:16 scenes for the shorts of the `skip` video (skip-noon, skip-window). Each has `vertical = True` and draws in aiglainer.short.BOX
(720 x 700, origin top-left). Helpers: ../videos/skip/skipkit.py. Maps: the paper's Fig. 6; the machine and the observer are ours (labelled)."""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos', 'skip'))
from skipkit import *

BW, BH = 720, 700


def src(c, s, a=1.0):
    text(c, s, BW / 2, 694, 19, 400, 'muted', a, 'center', kind='mono')


def ring(c, x, y, s, a):
    if a > 0:
        circle(c, x, y, 72 * a, fill='panel', a=.96); circle(c, x, y, 72 * a, stroke='y', sw=4)
        text(c, s, x, y + 10, 50, 700, 'y', a, 'center'); text(c, '1 = perfect', x, y + 38, 19, 500, 'muted', a, 'center')


def t2m(c, key, x, y, r, lon, a, grow_=1.0, **kw):
    globe(c, F('graphcast', 't2m', key) * grow_, x, y, r, lon, 5, a, gain=1.15, **kw)


@functools.lru_cache(maxsize=4)
def _card(key):
    return flat_img(key if key else np.zeros((283, 496), np.float32), 600, coast=1.0)


class NoonFull(Scene):
    """Fig. 6, GraphCast 2 m temperature, full model; then the sixteen slabs slide away."""
    vertical = True
    dur = 20.0
    cues = [(0.2, 'whoosh_soft'), (14.0, 'whoosh')]

    def draw(self, c, t):
        k = 1 - ramp(t, 9.4, .8, e_io)
        if k > 0:
            sx, sy = 640, lerp(300, 70, ramp(t, .5, 9, e_smooth))
            circle(c, sx, sy, 44, fill='#ffe3a0', glow=90, a=k)
            t2m(c, 'full', 340, 330, 290, lerp(-5, 28, t / 10), k, .35 + .65 * ramp(t, .2, 2.4))
            legend(c, 190, 655, k * ramp(t, .8, .6), 'cools', 'warms', w=170, size=28)
        k = ramp(t, 9.9, .8)
        if k > 0:
            out = [ramp(t, 14.0 + i * .12, 1.6, e_io) for i in range(16)]
            o = (205, 520, .47)
            machine(c, t, o, k, out, lerp(-40, NS * STEP, ((t - 10) / 2.6) % 1) if t < 14 else None, _card(None), _card(('graphcast', 't2m', 'full')))
            text(c, '16 stages', 360, 655, 46, 400, 'y', k * (1 - ramp(t, 14.0, .4)), 'center', kind='italic'); text(c, 'skipped', 360, 655, 46, 400, 'y', ramp(t, 14.6, .5), 'center', kind='italic')
        src(c, 'map: paper, Fig. 6' if t < 9.8 else 'illustration (our picture)')


class NoonSkip(Scene):
    """Fig. 6 and Sec. 3c: no blocks vs full, pattern correlation 0.94 (48 runs); sunlight is an input (Sec. 3b)."""
    vertical = True
    dur = 24.0
    cues = [(0.2, 'whoosh_soft'), (4.2, 'pop'), (8.6, 'pop')]

    def draw(self, c, t):
        m = ramp(t, 3.4, 1.2, e_io) * (1 - ramp(t, 7.6, 1.2, e_io))
        lon = lerp(5, 45, t / 24)
        if m > 0:
            t2m(c, 'full', lerp(-200, 172, m), 320, 168, lon, m)
        t2m(c, 'skip', lerp(360, 548, m), 320, lerp(285, 168, m), lon, ramp(t, 0, .5), ramp(t, .2, 1.6))
        text(c, 'all sixteen', 172, 545, 34, 500, 'ink', m, 'center', kind='italic')
        text(c, 'none of them', lerp(360, 548, m), lerp(655, 545, m), lerp(46, 34, m), 400, 'y', ramp(t, .4, .6), 'center', kind='italic')
        ring(c, 360, 320, '0.94', window(t, 4.2, 7.4, .6, .4))
        kh = ramp(t, 9.2, .8)
        if kh > 0:
            circle(c, 650, 70, 44, fill='#ffe3a0', glow=90, a=kh)
            for i in range(5):
                u = (t * .5 + i / 5) % 1
                x0, y0 = lerp(620, 500, u) + (i - 2) * 22, lerp(110, 240, u) + (i - 2) * 22
                line(c, x0, y0, x0 - 24, y0 + 26, '#ffe3a0', kh * math.sin(math.pi * u), 5)
        src(c, 'maps: paper, Fig. 6; match: 48 forecasts')


class WindowAlone(Scene):
    """The observer with two pictures, a place, a clock and a calendar (illustration of the authors' suggestion, Sec. 3c)."""
    vertical = True
    dur = 20.0
    cues = [(0.2, 'whoosh_soft'), (6.6, 'pop'), (13.2, 'pop')]

    def draw(self, c, t):
        k = ramp(t, 0, .4)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0, 0, BW, 665), 22, 22), True)
        sky(c, 0, 0, BW, 665, t, k, .08 + .4 * ramp(t, 13, 6, e_io), .02 * t, stars=80, glowx=.7)
        hill(c, 0, 0, BW, 665, k, .86)
        person(c, 330, 604, .98, k)
        c.restore()
        kp = window(t, 3.0, 6.4)
        with layer(c, kp):
            with xform(c, 440, 400, 1, 8):
                rrect(c, 0, 0, 92, 160, 14, fill='#0b0610', stroke=GLASS, sw=3); rrect(c, 10, 14, 72, 130, 6, fill='#20142a')
                text(c, 'no', 46, 74, 28, 700, 'muted', 1, 'center'); text(c, 'signal', 46, 104, 22, 600, 'muted', 1, 'center')
        s = ramp(t, 12.6, .9, e_io)
        for i, (lab, x0, sh, t0, rot) in enumerate((('six hours ago', 186, .0, 8.8, -5), ('now', 534, .16, 6.8, 4))):
            kk = ramp(t, t0, .9, e_back)
            photo(c, x0, lerp(215, 143, s) + 40 * (1 - kk), lerp(280, 205, s), lab, 3.0, clamp(kk), rot, sh, .1, 34)
        for i, fn in enumerate((lambda a: pin(c, 180, 368, 92, a), lambda a: clock(c, 360, 366, 60, 5.2 + .4 * (t - 14), a), lambda a: calendar(c, 545, 366, 108, a))):
            fn(clamp(ramp(t, 13.2 + i * 1.1, .7, e_back)))
        src(c, 'illustration (our picture)')


class WindowMap(Scene):
    """Fig. 6, GraphCast 500 hPa height, no blocks; then beside the full map."""
    vertical = True
    dur = 24.0
    cues = [(0.2, 'whoosh_soft'), (6.0, 'draw'), (12.0, 'pop')]

    def draw(self, c, t):
        k = 1 - ramp(t, 5.2, .7, e_io)
        if k > 0:
            out = [ramp(t, 1.4 + i * .1, 1.5, e_io) for i in range(16)]
            machine(c, t, (205, 520, .47), k * ramp(t, 0, .4), out, None, _card(None), _card(('graphcast', 'z500', 'skip')), res_a=ramp(t, 3.8, .7))
        k = ramp(t, 5.6, .8)
        m = ramp(t, 11.2, 1.1, e_io)
        lon, lat = -50 + 5 * t, lerp(-20, -38, ramp(t, 5, 5, e_io))
        globe(c, F(col='skip') * ramp(t, 5.8, 1.5), lerp(360, 548, m), 320, lerp(285, 168, m), lon, lat, k)
        if m > 0:
            globe(c, F(), lerp(-200, 172, m), 320, 168, lon, lat, m)
        text(c, 'all sixteen', 172, 545, 34, 500, 'ink', m, 'center', kind='italic')
        text(c, 'no teamwork', lerp(360, 548, m), lerp(655, 545, m), lerp(46, 34, m), 400, 'y', k, 'center', kind='italic')
        legend(c, 190, 630, m, 'falls', 'rises', w=170, size=28)
        src(c, 'illustration (our picture)' if t < 5.4 else 'maps: paper, Fig. 6')
