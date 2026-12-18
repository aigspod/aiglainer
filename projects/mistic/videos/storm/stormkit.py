"""stormkit: drawing pieces for the mistic `storm` video and the storm-* shorts. Shorts put ../videos/storm on sys.path.
vortex(c, x, y, r, t, a, power, blocky): a turning storm, our picture;  radar(c, x, y, r, t, a): scope rings and a sweep
crop(c, key, x, y, w, a, label): a square panel of Fig. 7 / Fig. 8 / Fig. B1 without its axes;  scorecard(c, t, items, x, y): report card"""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mistickit import *
import numpy as np

CROPS = {   # panel interiors as fractions of the figure image
    'florence0': ('fig7', (.069, .559, .437, .968)), 'florence1': ('fig7', (.538, .559, .906, .968)), 'bar7': ('fig7', (.914, .556, 1.0, .972)),
    'grace_sat': ('fig8', (.084, .044, .458, .425)), 'grace1': ('fig8', (.543, .044, .918, .425)), 'grace0': ('fig8', (.543, .538, .918, .920)),
    'zoom_sat': ('fig8', (.140, .125, .365, .354)), 'zoom_patch': ('fig8', (.599, .125, .824, .354)),
    'dots_ep': ('figB1', (.0415, .3745, .5115, .625)), 'dots_ni': ('figB1', (.0415, .699, .5115, .949)),
}
BETTER, WORSE, SAME = 'g', 'c', 'y'


def crop(c, key, x, y, w, a=1.0, label=None, pad=6):
    name, src = CROPS[key]
    return figcard(c, name, x, y, w=w, a=a, src=src, label=label, pad=pad)


def radar(c, x, y, r, t, a=1.0):
    if a <= 0:
        return
    for k in range(1, 5):
        circle(c, x, y, r * k / 4, stroke='g', sw=1.2, a=.22 * a)
    line(c, x - r, y, x + r, y, 'g', .14 * a, 1)
    line(c, x, y - r, x, y + r, 'g', .14 * a, 1)
    ang = t * .9
    for k in range(70):
        b = ang - k * .012
        line(c, x, y, x + r * math.cos(b), y + r * math.sin(b), 'g', .075 * a * (1 - k / 70), max(3, r * .016))


_rng = np.random.RandomState(4)
_P = np.stack([_rng.rand(900), _rng.rand(900), _rng.rand(900)], 1)


def vortex(c, x, y, r, t, a=1.0, power=.5):
    """A turning spiral of specks with a calm eye. power 0-1: how fierce (colour and how tight the bright ring is)."""
    if a <= 0:
        return
    for u, v, w in _P:
        rad = .13 + .87 * u ** .8
        arm = round(v * 3) * 2 * math.pi / 3
        ang = arm - 2.6 * math.log(rad + .08) + (w - .5) * 1.15 - 3.6 / (rad + .15) - t * (.45 + .12 * power)
        px, py = x + r * rad * math.cos(ang), y + r * rad * math.sin(ang) * .92
        hot = max(0, 1 - abs(rad - .24) / .22) * power
        circle(c, px, py, (1.6 + 2.6 * (1 - rad) + 2.2 * hot) * r / 260, fill=mix('#5fb9b0', '#ffe27a', hot), a=a * (.28 + .55 * (1 - rad) + .3 * hot) * min(1, (1.02 - rad) * 6))


def scorecard(c, t, items, x=MX, y=872, w=None, h=92, size=25):
    """items: [(label, verdict, colour, t0)]; each fills in at t0, as a row of cards along the bottom."""
    n = 5
    w = w or (W - 2 * MX - (n - 1) * 18) / n
    for i in range(n):
        xx = x + i * (w + 18)
        rrect(c, xx, y, w, h, 14, stroke='line', sw=1.5, a=.8)
        if i < len(items):
            lab, verdict, colr, t0 = items[i]
            k = ramp(t, t0, .8, e_expo)
            if k <= 0:
                continue
            rrect(c, xx, y, w, h, 14, fill='panel', fa=.95 * k)
            rrect(c, xx, y, w, h, 14, stroke=colr, sw=2.5, a=k)
            text(c, lab, xx + 18, y + 35, 19, 500, 'muted', k, kind='mono')
            text(c, verdict, xx + 18, y + 73, size, 700, colr, k)
