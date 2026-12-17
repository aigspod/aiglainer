"""Native 9:16 scenes for the shorts of the `room` video (room-notebook, room-yardstick, room-checks).

Each scene has `vertical = True` and draws in aiglainer.short.BOX (720 x 700), origin top-left. Drawing helpers and figure
crops come from ../videos/room/roomkit.py (figures in data/figs, gitignored). The briefing room is our picture and says so;
the paper's maps carry "paper, Fig. N". Facts and wording rules: projects/climflow/AGENTS.md.

  notebook   NbRow (the row, notebook one way), NbOrder (reversed: 0.89 -> 0.70), NbFan (early vs late seats)
  yardstick  YdScore (0.89 vs 0.83), YdMissing (copy this month: not reported), YdNormal (normal fitted on all years)
  checks     CkReset (Fig. 2 a/b), CkJoint (rankings held), CkModest (modest agreement; "hypotheses")
"""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos', 'room'))
from roomkit import *

BW, BH = 720, 700
PER = 23          # two lines of 23 delegates in the vertical box


def src(c, s, y=690, a=1.0):
    text(c, s, BW / 2, y, 19, 400, 'muted', a, 'center', kind='mono')


def vpos(i, y0=250, dx=29.0, dy=150):
    return 41 + (i % PER) * dx, y0 + (i // PER) * dy


def vrow(c, t, a=1.0, y0=250, named=None, hl=None, dim=0.0):
    """The 46 delegates on two lines (most connected first: larger), reading order left to right, top line first."""
    if a <= 0:
        return
    named = NAMED if named is None else named
    hl = hl or {}
    for i in range(N):
        x, y = vpos(i, y0)
        nm = named.get(i)
        colr = nm[1] if nm else 'ink'
        da = a * (1 if (nm or i in hl) else 1 - dim)
        delegate(c, x, y, .62 + .35 * (1 - i / (N - 1)), colr, da * (1 if nm else .8), 1, hl.get(i, 0.0), fa=.75 if nm else .5)
        if nm:
            text(c, nm[0], x, y + 56, 21, 600, colr, a, 'center')


def vnotebook(c, prog, a=1.0, y0=250):
    """The notebook going one way: along the top line, then the bottom line."""
    if a <= 0 or prog <= 0:
        return
    f = clamp(prog) * (N - 1)
    i = int(f)
    x, y = vpos(min(i, N - 1), y0)
    if i < N - 1 and (i + 1) % PER != 0:
        x += (f - i) * 29.0
    for line_ in range(2):
        last = min(f, line_ * PER + PER - 1)
        if last >= line_ * PER:
            xa, ya = vpos(line_ * PER, y0)
            xb, _ = vpos(int(last), y0)
            line(c, xa, ya - 36, xb, ya - 36, 'y', a * .55, 3)
    notebook(c, x, y - 36, .8, a)


# ---------------------------------------------------------------- room-notebook
class NbRow(Scene):
    vertical = True
    dur = 13.0

    def draw(self, c, t):
        k = ramp(t, 0, .6)
        text(c, 'our picture: the briefing room', BW / 2, 60, 24, 600, 'y', k, 'center', kind='italic')
        text(c, '46 land regions, read in order', BW / 2, 100, 22, 500, 'muted', k, 'center')
        vrow(c, t, k)
        vnotebook(c, ramp(t, 1.0, 9.0, e_io), k)
        text(c, 'most connected first', 40, 520, 24, 700, 'y', ramp(t, 6.5, .6))
        arrow(c, 300, 512, 480, 512, 'y', ramp(t, 6.5, .6), 3, head=12)
        src(c, 'illustration; seat order illustrative · ' + ARXIV, a=k)


class NbOrder(Scene):
    vertical = True
    dur = 10.0

    def draw(self, c, t):
        k = ramp(t, 0, .6)
        text(c, 'average forecast score (R²)', BW / 2, 110, 24, 600, 'muted', k, 'center', kind='mono')
        for i, (lab, v, colr, t0) in enumerate((('trained hubs first', .892, 'y', .3), ('trained hubs last', .701, 'c', 3.5))):
            kk = ramp(t, t0, 1.0, e_out)
            x = 150 + i * 280
            h = 440 * v * kk
            rrect(c, x, 600 - h, 140, h, 10, fill=colr, a=k, fa=k * .9)
            text(c, f'{v:.2f}', x + 70, 600 - h - 22, 44, 700, colr, k * kk, 'center')
            text(c, lab, x + 70, 640, 22, 600, 'ink', k * kk, 'center')
        src(c, 'paper, Table 2 (reverse order, retrained) · ' + ARXIV, a=k)


class NbFan(Scene):
    vertical = True
    dur = 20.0

    def draw(self, c, t):
        k = ramp(t, 0, .6)
        vrow(c, t, k, named={}, dim=.4 * ramp(t, .5, .8))
        x0, y0 = vpos(1)
        kf = ramp(t, .8, 1.0)
        for j in range(3, N, 4):
            x1, y1 = vpos(j)
            hand_arrow(c, x0, y0 - 40, x1, y1 - 40, 'f', kf * .65, bend=-.18 if y1 == y0 else -.05)
        text(c, 'an early seat: many chances', 40, 110, 26, 700, 'f', kf)
        kb = ramp(t, 3.0, .8)
        xb, yb = vpos(41)
        for j in range(42, N):
            x1, y1 = vpos(j)
            hand_arrow(c, xb, yb + 40, x1, y1 + 40, 'c', kb * .9, bend=.35)
        text(c, 'a late seat: few', BW - 40, 520, 26, 700, 'c', kb, 'right')
        kq = ramp(t, 9.5, .8)
        if kq > 0:
            rrect(c, 40, 560, BW - 80, 90, 14, fill='panel', a=kq, fa=kq * .95)
            text(c, 'scored for forecasts: yes', 70, 600, 24, 600, 'f', kq)
            text(c, 'arrows compared across orders: no', 70, 635, 24, 600, 'c', ramp(t, 11, .6))
        src(c, 'illustration; one-way as far as we can tell (Eq. 9, App. E)', a=k)


# ---------------------------------------------------------------- room-yardstick
def vbars(c, t, k, bars, x0=90, dx=200, base=560, hmax=420):
    for i, (lab, v, colr, t0) in enumerate(bars):
        kk = ramp(t, t0, 1.0, e_out)
        x = x0 + i * dx
        if v is None:
            p = skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(x, base - hmax * .5, 140, hmax * .5), 10, 10)
            c.drawPath(p, paint('ink', k * kk * .8, stroke=3, effect=skia.DashPathEffect.Make([10, 8], 0)))
            text(c, '?', x + 70, base - hmax * .25 + 18, 56, 700, 'ink', k * kk, 'center')
            text(c, 'not reported', x + 70, base - hmax * .5 - 20, 22, 700, 'c', k * kk, 'center', kind='italic')
        else:
            h = hmax * v * kk
            rrect(c, x, base - h, 140, h, 10, fill=colr, a=k, fa=k * .9)
            text(c, f'{v:.2f}', x + 70, base - h - 20, 40, 700, colr, k * kk, 'center')
        for li, s in enumerate(lab.split('\n')):
            text(c, s, x + 70, base + 40 + li * 28, 22, 600, 'ink', k * kk, 'center')


class YdScore(Scene):
    vertical = True
    dur = 12.0

    def draw(self, c, t):
        k = ramp(t, 0, .6)
        text(c, 'share of next month’s swings explained (R²)', BW / 2, 60, 22, 600, 'muted', k, 'center', kind='mono')
        vbars(c, t, k, [('this AI', .892, 'y', .3), ('best rival', .829, 'muted', 1.2)], x0=170, dx=240)
        src(c, 'paper, Table 1; five test years, 2017-2021', a=k)


class YdMissing(Scene):
    vertical = True
    dur = 11.0

    def draw(self, c, t):
        k = ramp(t, 0, .6)
        text(c, 'share of next month’s swings explained (R²)', BW / 2, 60, 22, 600, 'muted', k, 'center', kind='mono')
        vbars(c, t, k, [('this AI', .892, 'y', -1), ('best rival', .829, 'muted', -1),
                        ('copy this\nmonth', None, 'ink', 1.0)], x0=60, dx=220)
        src(c, 'no such baseline in Tables 1 or 3 · ' + ARXIV, a=k)


class YdNormal(Scene):
    vertical = True
    dur = 18.0

    def draw(self, c, t):
        k = ramp(t, 0, .6)
        x0, x1, y = 40, 680, 380
        u = lambda yr: x0 + (yr - 1981) / 41 * (x1 - x0)
        line(c, x0, y, x1, y, 'ink', k, 3)
        for lab, a0, a1, colr in (('training', 1981, 2009, 'g'), ('tuning', 2010, 2016, 'muted'), ('test', 2017, 2021, 'c')):
            rrect(c, u(a0), y - 26, u(a1 + 1) - u(a0) - 4, 52, 8, fill=colr, a=k, fa=k * .8)
            text(c, lab, (u(a0) + u(a1 + 1)) / 2, y + 70, 24, 600, 'ink', k, 'center')
        text(c, '1981', x0, y + 110, 22, 500, 'muted', k, kind='mono')
        text(c, '2021', x1, y + 110, 22, 500, 'muted', k, 'right', kind='mono')
        kd = ramp(t, 1.5, .9)
        line(c, x0, y - 80, x1, y - 80, 'y', kd, 3)
        line(c, x0, y - 80, x0, y - 50, 'y', kd, 3); line(c, x1, y - 80, x1, y - 50, 'y', kd, 3)
        text(c, '“normal” and the trend:', BW / 2, y - 170, 28, 700, 'y', kd, 'center')
        text(c, 'worked out from all of it', BW / 2, y - 128, 28, 700, 'y', kd, 'center')
        kq = ramp(t, 9.0, .8)
        text(c, 'test years included', 500, y + 200, 28, 700, 'c', kq, 'center', kind='italic')
        hand_arrow(c, 560, y + 165, u(2019) + 10, y + 36, 'c', kq, bend=.15)
        src(c, 'paper, App. M (the authors say so) · ' + ARXIV, a=k)


# ---------------------------------------------------------------- room-checks
class CkReset(Scene):
    vertical = True
    dur = 15.0

    def draw(self, c, t):
        k = ramp(t, 0, .6)
        k2 = ramp(t, 5.5, .9)
        text(c, 'as trained', BW / 2, 70, 30, 700, 'ink', k * (1 - k2), 'center')
        text(c, 'part of what it learned, randomized', BW / 2, 70, 30, 700, 'y', k2, 'center')
        figcard(c, 'p6_x291', 14, 120, w=BW - 28, a=k * (1 - k2))
        h = figcard(c, 'p6_x290', 14, 120, w=BW - 28, a=k2)[1]
        text(c, 'far patterns largely fade; one region still lights up', BW / 2, 120 + h + 50, 22, 600, 'y', ramp(t, 8, .7), 'center')
        src(c, 'paper, Fig. 2 (a, b) · each map has its own colour scale', a=k)


class CkJoint(Scene):
    vertical = True
    dur = 9.0

    def draw(self, c, t):
        k = ramp(t, 0, .6)
        text(c, 'top regions still on top', BW / 2, 120, 30, 700, 'f', k, 'center')
        text(c, 'when related records are nudged together', BW / 2, 160, 22, 500, 'muted', k, 'center')
        text(c, '94-96%', BW / 2, 330, 110, 700, 'f', k * ramp(t, .6, .8), 'center')
        text(c, 'response sizes: about a third different', BW / 2, 470, 26, 600, 'y', ramp(t, 3.5, .7), 'center')
        src(c, 'paper, App. I, Table 7 · ' + ARXIV, a=k)


class CkModest(Scene):
    vertical = True
    dur = 18.0

    def draw(self, c, t):
        k = ramp(t, 0, .6)
        text(c, 'against two statistical', BW / 2, 110, 30, 700, 'ink', k, 'center')
        text(c, 'checks on climate records:', BW / 2, 150, 30, 700, 'ink', k, 'center')
        text(c, '“modest”', BW / 2, 300, 110, 400, 'y', ramp(t, 1.0, .8), 'center', kind='italic')
        text(c, 'the authors’ own word', BW / 2, 360, 24, 500, 'muted', ramp(t, 1.6, .7), 'center')
        kh = ramp(t, 6.0, .8)
        rrect(c, 60, 430, BW - 120, 110, 16, stroke='y', sw=3, a=kh)
        text(c, 'they call the links', BW / 2, 475, 26, 500, 'ink', kh, 'center')
        text(c, 'hypotheses', BW / 2, 518, 34, 700, 'y', kh, 'center', kind='italic')
        src(c, 'paper, App. J, Table 8 · ' + ARXIV, a=k)
