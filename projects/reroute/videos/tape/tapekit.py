"""tapekit: drawing pieces for "Tape Over the Dial" (reroute topic; Yao et al., arXiv:2610.02252), on top of rrkit
(../earth/rrkit.py, read-only here). Shorts can use it with SOURCES = ['reroute/videos/tape', 'reroute/videos/earth'].

dye(c, x, y, size, t, a, cspeed, diff, puffs)   our own exact (Fourier) solution of the advection-diffusion equation
dial(c, x, y, r, v, label, color, a)            a round dial, v in 0..1
batt(c, x, y, w, h, a)                           one insulation batt (illustration)
calc(c, x, y, s, a)                              a little calculator (illustration)
die(c, x, y, w, n, a, rot)                       a die
"""
import functools, math
import numpy as np
import skia
from rrkit import *

N = 96
DYE_LABEL = 'our simulation of the same equation (illustration)'


@functools.lru_cache(maxsize=4)
def _u0(puffs=3, seed=5):
    """A smooth starting field on [0, 2pi)^2: a few Gaussian puffs (periodic)."""
    rng = np.random.default_rng(seed)
    x = np.linspace(0, 2 * np.pi, N, endpoint=False)
    X, Y = np.meshgrid(x, x)
    u = np.zeros((N, N))
    for _ in range(puffs):
        cx, cy, s = rng.uniform(0, 2 * np.pi), rng.uniform(0, 2 * np.pi), rng.uniform(.35, .6)
        dx = np.angle(np.exp(1j * (X - cx))); dy = np.angle(np.exp(1j * (Y - cy)))
        u += np.exp(-(dx ** 2 + dy ** 2) / (2 * s * s))
    return np.fft.fft2(u)


@functools.lru_cache(maxsize=2)
def _k():
    k = np.fft.fftfreq(N, 1.0 / N)
    KX, KY = np.meshgrid(k, k)
    return KX, KY


def dye_field(t, cspeed=1.0, diff=0.01, puffs=3):
    """u(x, y, t) for du/dt + c du/dx = D lap u, exact in Fourier space."""
    KX, KY = _k()
    U = _u0(puffs) * np.exp(-diff * (KX ** 2 + KY ** 2) * t - 1j * cspeed * KX * t)
    return np.real(np.fft.ifft2(U))


def dye(c, x, y, size, t, a=1.0, cspeed=1.0, diff=0.01, puffs=3, vmax=1.05):
    if a <= 0:
        return
    u = dye_field(t, cspeed, diff, puffs)
    im = array_image(u, vmin=0.0, vmax=vmax)
    with layer(c, a):
        rrect(c, x - 8, y - 8, size + 16, size + 16, 14, fill='panel2')
        draw_image(c, im, x, y, size, size)
        rrect(c, x - 8, y - 8, size + 16, size + 16, 14, stroke='line', sw=2)


def dial(c, x, y, r, v, label, color='y', a=1.0, sub=None):
    if a <= 0:
        return
    with layer(c, a):
        circle(c, x, y, r, fill='panel2', stroke='line', sw=3)
        for i in range(11):
            an = math.pi * (0.75 + 1.5 * i / 10)
            line(c, x + .78 * r * math.cos(an), y + .78 * r * math.sin(an), x + .9 * r * math.cos(an), y + .9 * r * math.sin(an), 'muted', .8, 3)
        an = math.pi * (0.75 + 1.5 * clamp(v))
        line(c, x, y, x + .7 * r * math.cos(an), y + .7 * r * math.sin(an), color, 1, 7)
        circle(c, x, y, r * .14, fill=color)
        text(c, label, x, y + r + 44, 28, 600, color, 1, 'center')
        if sub:
            text(c, sub, x, y + r + 80, 22, 500, 'muted', 1, 'center', kind='mono')


def batt(c, x, y, w=120, h=70, a=1.0):
    rrect(c, x, y, w, h, 22, fill='#e3a75a', a=a, fa=.92 * a)
    line(c, x + 16, y + h / 2, x + w - 16, y + h / 2, '#b97d3c', .9 * a, 4)


def calc(c, x, y, s=1.0, a=1.0):
    if a <= 0:
        return
    with layer(c, a):
        with xform(c, x, y, s):
            rrect(c, 0, 0, 150, 200, 18, fill='#3a4454')
            rrect(c, 16, 16, 118, 46, 8, fill='#cfe3c4')
            text(c, '+ heat', 124, 50, 24, 700, '#2b3a26', 1, 'right', kind='mono')
            for i in range(3):
                for j in range(3):
                    rrect(c, 16 + j * 42, 78 + i * 38, 34, 28, 6, fill='#556074')


def die(c, x, y, w, n, a=1.0, rot=0.0):
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)],
         5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}[n]
    with xform(c, x, y, 1.0, rot):
        rrect(c, -w / 2, -w / 2, w, w, w * .2, fill='#efe5d6', a=a)
        for px, py in P:
            circle(c, px * w * .26, py * w * .26, w * .085, fill='#1b1c2b', a=a)


def card(c, x, y, w, h, a, title, body=None, color='y', size=34, bsize=26):
    if a <= 0:
        return
    with layer(c, a):
        panel(c, x, y, w, h, 1, stroke=color)
        text(c, title, x + 30, y + 54, size, 650, color)
        if body:
            rich(c, body, x + 30, y + 100, bsize, w - 60, 1e9, 0, 0, 0.01)


def calpage(c, x, y, w, top, big, sub, a=1.0, rot=0.0, color='#c0392b', ink='#2a2420'):
    """A tear-off calendar page, centre-top (x, y), width w (height 1.2 w): a red band with `top`, a big word, a sub line."""
    if a <= 0:
        return
    h = 1.2 * w
    with layer(c, a):
        with xform(c, x, y, 1.0, rot):
            rrect(c, -w / 2 + 8, 10, w, h, w * .06, fill='#000000', fa=.35)
            rrect(c, -w / 2, 0, w, h, w * .06, fill=CARD)
            rrect(c, -w / 2, 0, w, h * .24, w * .06, fill=color)
            c.drawRect(skia.Rect.MakeXYWH(-w / 2, h * .14, w, h * .1), paint(color))
            for k in range(5):
                circle(c, -w * .32 + k * w * .16, h * .05, w * .025, fill='#efe5d6')
            text(c, top, 0, h * .19, w * .11, 700, '#fbf1d8', 1, 'center', kind='mono')
            text(c, big, 0, h * .62, w * .34, 800, ink, 1, 'center')
            text(c, sub, 0, h * .86, w * .1, 600, '#6a5f55', 1, 'center', kind='mono')


def sumstrip(c, x, y, a, t, pred, hand, rec=None, k_hand=1.0, k_sum=1.0, k_rec=0.0, hand_label='calculator', note_=None):
    """The thermometer's prediction + the calculator's heat = the sum (compared with the record). Illustration.
    Boxes 230 wide; whole strip ~1000 x 190 from (x, y)."""
    if a <= 0:
        return
    with layer(c, a):
        def box(bx, top, val, colr, kk, sub):
            if kk <= 0:
                return
            with layer(c, kk):
                panel(c, bx, y, 230, 150, 1, stroke=colr)
                text(c, top, bx + 115, y + 40, 22, 600, 'muted', 1, 'center', kind='mono')
                text(c, val, bx + 115, y + 112, 58, 700, colr, 1, 'center')
                if sub:
                    text(c, sub, bx + 115, y + 186, 20, 500, 'muted', 1, 'center', kind='mono')
        box(x, 'thermometer', f'{pred:.0f}°', BASE, 1.0, 'its prediction')
        text(c, '+', x + 262, y + 98, 60, 300, 'ink', k_hand, 'center')
        box(x + 295, hand_label, f'{hand:+.0f}°'.replace('-', '−'), RR, k_hand, 'heat vs. ordinary attic')
        text(c, '=', x + 557, y + 98, 60, 300, 'ink', k_sum, 'center')
        box(x + 590, 'sum', f'{pred + hand:.0f}°', 'ink', k_sum, 'what gets graded')
        if rec is not None and k_rec > 0:
            text(c, '⟷', x + 870, y + 96, 44, 400, 'ink', k_rec, 'center')
            box(x + 905, 'the record', f'{rec:.0f}°', ERA, k_rec, 'real house, real attic')
