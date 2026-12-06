"""Native 9:16 scenes for the shorts of the `earth` video (zero, mild, storms, missing). Bella's `tape` shorts use their
own module.

Each scene has `vertical = True` and draws in aiglainer.short.BOX (720 x 700), origin top-left. Self-contained (engine
helpers only, no SOURCES). Charted numbers come from the topic's data/paper_figs.json (printed values of arXiv:2610.02252v1;
see ../extract_paper.py); map crops come from data/figs (gitignored, rendered by extract_paper.py). Illustrations say so.
Facts and wording rules: projects/reroute/AGENTS.md.

  zero     ZeroMaps (Fig. 4 crops), ZeroBars (illustration: expected / original / rerouted / CO2 covered, nothing handed in)
  mild     MildIdea (the trick, a card), MildBars (Fig. 3 printed values)
  storms   StormMaps (Fig. 8 crop), StormBars (Fig. 8 counts)
  missing  MissingBars (Fig. 3 random-CO2 group plus two empty "?" bars)
"""
import functools, json, os
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.timeline import Scene

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.normpath(os.path.join(HERE, '..'))
BASE, RR, ERA, CO2C, CARD = '#5aa6ec', '#f0c75e', '#efe5d6', '#c3a6d8', '#f6f1e7'


@functools.lru_cache(None)
def figs():
    with open(os.path.join(TOPIC, 'data', 'paper_figs.json')) as f:
        return json.load(f)


@functools.lru_cache(None)
def img(name):
    path = os.path.join(TOPIC, 'data', 'figs', name + '.png')
    if not os.path.exists(path):
        raise SystemExit(f'missing {path}: run .pixi/envs/default/bin/python -I projects/reroute/extract_paper.py')
    return skia.Image.open(path)


def src(c, s, x=360, y=690, a=1.0, align='center'):
    text(c, s, x, y, 19, 400, 'muted', a, align, kind='mono')


def crop(c, name, box, x, y, w, a=1.0, pad=8):
    """Draw part of a figure crop (box in 0..1) on a light card at (x, y), width w. Returns the height."""
    im = img(name)
    x0, y0, x1, y1 = box
    h = w * (im.height() * (y1 - y0)) / (im.width() * (x1 - x0))
    if a > 0:
        with layer(c, a):
            rrect(c, x - pad, y - pad, w + 2 * pad, h + 2 * pad, 10, fill=CARD)
            r = skia.Rect.MakeLTRB(x0 * im.width(), y0 * im.height(), x1 * im.width(), y1 * im.height())
            c.drawImageRect(im, r, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True))
    return h


def bar(c, y, name, v, vmax, colr, k, x=30, w=470, h=50, fmt='{:.3f}', size=32, sub=None):
    if k <= 0:
        return
    text(c, name, x, y, 25, 600, 'ink', min(1, k * 2))
    if sub:
        text(c, sub, x + w, y, 19, 500, 'muted', min(1, k * 2), 'right', kind='mono')
    rrect(c, x, y + 14, max(4, w * v / vmax * k), h, 8, fill=colr, fa=.9)
    text(c, fmt.format(v), x + w * v / vmax * k + 14, y + 14 + h * .74, size, 700, colr, min(1, k * 2), kind='mono')


# =============================================================== zero
class ZeroMaps(Scene):
    """Fig. 4: time-mean 2 m temperature, CO2 held at 1940 minus historical CO2, 1940-2020, ACE2-ERA5."""
    vertical = True
    dur = 16.0
    cues = [(0.3, 'whoosh_soft'), (7.5, 'pop')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .5)
        text(c, 'CO₂ held at 1940, same oceans', 360, 34, 27, 600, 'ink', k, 'center')
        text(c, 'original model', 40, 92, 25, 600, BASE, ramp(t, 7.0, .5))
        crop(c, 'fig4', (0.02, 0.17, 0.43, 1.0), 40, 108, 600, ramp(t, 7.0, .6))
        text(c, 'after the fix', 40, 420, 25, 600, RR, ramp(t, 11.0, .5))
        crop(c, 'fig4', (0.45, 0.17, 0.86, 1.0), 40, 436, 600, ramp(t, 11.0, .6))
        text(c, 'blue = colder', 690, 92, 21, 500, '#7fb2ee', ramp(t, 8.0, .5), 'right', kind='mono')
        src(c, 'Fig. 4, arXiv:2610.02252 · mean of 1940-2020', 360, 692, k)


class ZeroBars(Scene):
    """Our reasoning and our AI reviewers' (topic AGENTS.md); an illustration with no numbers."""
    vertical = True
    dur = 24.0
    cues = [(0.3, 'draw'), (8.5, 'pop'), (14.0, 'pop')]

    def draw(self, c, t):
        Z = 600
        k = ramp(t, 0.0, .5)
        line(c, Z, 40, Z, 540, 'line', k, 2)
        text(c, '0', Z, 28, 21, 500, 'muted', k, 'center', kind='mono')
        text(c, '← colder', Z - 10, 580, 21, 500, '#7fb2ee', k, 'right', kind='mono')
        rows = [('expected', 'land a little cooler', .25, ERA, 1.0), ('original model', 'much colder', 1.0, BASE, 1.6),
                ('after the fix', 'almost no change', .02, RR, 2.2), ('CO₂ ignored', 'exactly zero', 0, 'muted', 8.5)]
        for i, (nm, s2, v, cl, ti) in enumerate(rows):
            kk = ramp(t, ti, .6)
            if kk <= 0:
                continue
            y = 70 + i * 120
            text(c, nm, 30, y + 26, 27, 700, 'ink' if cl == 'muted' else cl, kk)
            text(c, s2, 30, y + 60, 22, 500, 'muted', kk, kind='italic')
            wv = 330 * v * ramp(t, ti, .9, e_out)
            if wv > 3:
                rrect(c, Z - wv, y + 82, wv, 26, 6, fill=cl, fa=.85 * kk)
            else:
                circle(c, Z, y + 95, 9, fill=cl, a=kk)
        ks = ramp(t, 14.0, .6)
        if ks > 0:
            rrect(c, 16, 310, 690, 236, 12, stroke='y', sw=3, a=ks)
            text(c, 'the map can’t tell these apart', 360, 630, 30, 400, 'y', ks, 'center', kind='italic')
        src(c, 'illustration, no numbers: our reasoning', 360, 692, k)


# =============================================================== mild
class MildIdea(Scene):
    vertical = True
    dur = 14.0
    cues = [(0.3, 'whoosh_soft'), (7.0, 'pop')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .5)
        rows = [('the air now', 'ink'), ('sea temperature', '#f07a4f'), ('CO₂', CO2C)]
        for i, (s, cl) in enumerate(rows):
            y = 120 + i * 110
            rrect(c, 40, y, 260, 72, 14, fill='panel', fa=.9 * k)
            rrect(c, 40, y, 260, 72, 14, stroke=cl, sw=2.5, a=k)
            text(c, s, 170, y + 46, 25, 600, cl, k, 'center')
            arrow(c, 310, y + 36, 420, 260, cl, k * .8, 3, head=12)
        rrect(c, 430, 170, 240, 180, 24, fill='panel2', fa=.95 * k)
        rrect(c, 430, 170, 240, 180, 24, stroke=BASE, sw=3, a=k)
        text(c, 'the AI', 550, 272, 30, 600, BASE, k, 'center')
        kt = ramp(t, 7.0, .8)
        if kt > 0:
            with xform(c, 170, 376, 1.0, -5):
                rrect(c, -135 * kt, -24, 270 * kt, 48, 5, fill='#d8c79a', fa=.97)
                text(c, 'hidden', 0, 9, 24, 700, '#3a3530', ramp(kt, .6, .4), 'center', kind='mono')
            kh = ramp(t, 8.5, 1.0, e_io)
            draw_poly(c, [(170, 420), (170, 520), (550, 520), (550, 360)], RR, kh, 6, prog=kh, glow=6)
            text(c, '+ its known heating', 360, 580, 30, 600, RR, ramp(t, 9.4, .5), 'center')
        src(c, 'illustration of the method (Eq. 3.3)', 360, 692, k)


class MildBars(Scene):
    """Fig. 3 / App. F.1 printed values: alpha, lower is better."""
    vertical = True
    dur = 24.0
    cues = [(0.3, 'draw'), (11.0, 'pop')]

    def draw(self, c, t):
        f = figs()['fig3']
        text(c, 'error vs a physics model (lower is better)', 360, 30, 23, 600, 'ink', ramp(t, 0, .5), 'center')
        order = [(3, 'CO₂ set at random', .3), (2, 'after quadrupling CO₂', 4.5), (1, 'CO₂ held fixed', 11.0)]
        for j, (i, nm, ti) in enumerate(order):
            kk = ramp(t, ti, .8, e_out)
            if kk <= 0:
                continue
            y = 70 + j * 200
            b, r = f['baseline'][i], f['reroute'][i]
            text(c, nm, 30, y + 10, 27, 700, 'ink', kk)
            ch = (r - b) / b * 100
            text(c, f'{ch:+.0f}%', 690, y + 10, 34, 700, 'c' if ch > 0 else 'g', ramp(t, ti + 1.0, .5), 'right')
            for m, (v, cl, lab) in enumerate(((b, BASE, 'original'), (r, RR, 'fixed'))):
                yy = y + 34 + m * 66
                text(c, lab, 30, yy + 36, 21, 500, cl, kk, kind='mono')
                rrect(c, 140, yy, max(4, 420 * v / .17 * kk), 50, 8, fill=cl, fa=.9)
                text(c, f'{v:.3f}', 140 + 420 * v / .17 * kk + 12, yy + 37, 26, 700, cl, kk, kind='mono')
        src(c, 'Fig. 3, arXiv:2610.02252 · averaged over 51 quantities', 360, 692, ramp(t, 0, .5))


# =============================================================== storms
class StormMaps(Scene):
    """Fig. 8: tropical cyclone tracks, 2001-2010, factual runs."""
    vertical = True
    dur = 15.0
    cues = [(0.3, 'whoosh_soft')]

    def draw(self, c, t):
        k = ramp(t, 0.0, .5)
        for i, (box, nm, cl, ti) in enumerate((((0.0, 0.0, 0.34, 1.0), 'the real record', ERA, 0.2),
                                                ((0.335, 0.0, 0.67, 1.0), 'the original AI', BASE, 3.0))):
            kk = ramp(t, ti, .6)
            y = 40 + i * 330
            text(c, nm, 40, y, 26, 700, cl, kk)
            crop(c, 'fig8', box, 40, y + 18, 600, kk)
        src(c, 'Fig. 8, arXiv:2610.02252 · storm tracks 2001-2010', 360, 692, k)


class StormBars(Scene):
    vertical = True
    dur = 22.0
    cues = [(0.3, 'draw'), (12.0, 'pop')]

    def draw(self, c, t):
        f = figs()['fig8']
        text(c, 'tropical cyclones a year', 360, 40, 28, 600, 'ink', ramp(t, 0, .5), 'center')
        for i, (nm, v, cl, ti) in enumerate((('the original AI', f['baseline'], BASE, .3), ('the real record', f['era5'], ERA, .9),
                                              ('after the fix', f['reroute'], RR, 4.0))):
            bar(c, 100 + i * 130, nm, v, 60, cl, ramp(t, ti, .9, e_out), w=480, h=60, fmt='{:.1f}', size=36)
        kq = ramp(t, 12.0, .6)
        if kq > 0:
            rrect(c, 30, 500, 660, 130, 14, stroke='y', sw=3, a=kq)
            text(c, 'missing: the same retraining', 360, 552, 28, 600, 'y', kq, 'center')
            text(c, 'without the fix', 360, 598, 28, 400, 'y', kq, 'center', kind='italic')
        src(c, 'Fig. 8, arXiv:2610.02252 · 2001-2010', 360, 692, ramp(t, 0, .5))


# =============================================================== missing
class MissingBars(Scene):
    """Fig. 3 random-CO2 group (printed values) and two comparisons the paper doesn't show."""
    vertical = True
    dur = 34.0
    cues = [(0.3, 'draw'), (7.0, 'pop'), (17.0, 'pop')]

    def draw(self, c, t):
        f = figs()['fig3']
        b, r = f['baseline'][3], f['reroute'][3]
        text(c, 'hardest test: CO₂ set at random', 360, 34, 26, 700, 'ink', ramp(t, 0, .5), 'center')
        text(c, 'error (lower is better)', 360, 66, 21, 500, 'muted', ramp(t, 0, .5), 'center', kind='mono')
        base, hh, vmax = 520, 380, .12
        line(c, 40, base, 680, base, 'line', ramp(t, 0, .5), 2)
        cols = [('original', b, BASE, .3), ('the fix', r, RR, 1.2), ('trained on\nrandom runs', None, 'y', 7.0), ('same retraining,\nno fix', None, 'y', 17.0)]
        for i, (nm, v, cl, ti) in enumerate(cols):
            kk = ramp(t, ti, .8, e_out)
            if kk <= 0:
                continue
            x = 60 + i * 160
            for j, part in enumerate(nm.split('\n')):
                text(c, part, x + 50, base + 36 + j * 28, 21, 600, cl if v is None else 'ink', kk, 'center')
            if v is not None:
                h = hh * v / vmax * kk
                rrect(c, x, base - h, 100, h, 8, fill=cl, fa=.9)
                text(c, f'{v:.3f}', x + 50, base - h - 14, 24, 700, cl, kk, 'center', kind='mono')
            else:
                h = hh * .6
                rrect(c, x, base - h, 100, h, 8, stroke='y', sw=3, a=kk)
                text(c, '?', x + 50, base - h / 2 + 22, 64, 700, 'y', kk, 'center')
        kn = ramp(t, 2.5, .6) * (1 - ramp(t, 7.0, .4))
        text(c, '−32%', 220, 140, 40, 700, 'g', kn, 'center')
        kz = ramp(t, 24.0, .7)
        if kz > 0:
            text(c, 'all the way there, or extra practice?', 360, 640, 29, 400, 'y', kz, 'center', kind='italic')
        src(c, 'Fig. 3, arXiv:2610.02252 · “?” = not in the paper', 360, 692, ramp(t, 0, .5))
