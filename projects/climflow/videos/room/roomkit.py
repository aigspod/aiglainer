"""roomkit: the briefing room (our picture of ClimFlow, arXiv:2612.24319) and figure cards, for the `room` video and its
shorts (SOURCES = ['climflow/videos/room'], `from roomkit import *`). Keep signatures stable: the room-* shorts call them.

Data      fig(name): ../../data/figs/<name>.png (gitignored; extracted from the paper's embedded images, see topic AGENTS.md)
Labels    tag(c, s, x, y, a, align) ('our…' in amber), ROOM_TAG, ILLUS, figcard(...)
Room      delegate(c, x, y, s, color, a, folder, glow)      one delegate (a region): head, shoulders, a folder
          ROW(...) / row(c, x0, y, t, a, ...)                 46 delegates in a row; `big` hub-first sizing; named seats
          notebook(c, x, y, s, a, rot)                        the running summary
          ocean_seat(c, x, y, s, a, glow)                     the empty, dashed seat for the ocean
          seat_x(x0, i, dx)                                   where seat i sits
Colours   AMZ (Amazon green), TIB (Tibet blue), AFR (Central Africa coral), OCEAN (Pacific blue), NB (notebook paper)

Seat positions of the named regions are illustrative: the paper's actual orders depend on an unstated kernel width.
"""
import functools, math, os
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.timeline import Scene
from aiglainer.notes import swash, hand_arrow

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.join(HERE, '..', '..')
AMZ, TIB, AFR, OCEAN, NB, EAS = '#45c99a', '#5aa6ec', '#f07a4f', '#3f86d8', '#efe5d6', '#c3a6d8'
CARD = '#f6f1e7'
ARXIV = 'arXiv:2612.24319'
ROOM_TAG = 'our picture: the briefing room (not the paper’s)'
ILLUS = 'illustration'
CITE = ('Zhang, Huang, Frazzetto, Camps-Valls, Tang, Kurths.  From Prediction to Discovery: Learning Climate '
        'Teleconnections with Graph-Guided State Space Models.  arXiv:2612.24319v1.')
N = 46
# named seats (illustrative order, hub-first); index -> (label, colour)
NAMED = {3: ('C. Africa', AFR), 9: ('Amazon', AMZ), 27: ('Tibet', TIB), 14: ('E. Asia', EAS)}
NAMED2 = {5: ('Amazon', AMZ), 12: ('C. Africa', AFR), 20: ('E. Asia', EAS), 33: ('Tibet', TIB)}


@functools.lru_cache(maxsize=16)
def fig(name):
    path = os.path.join(TOPIC, 'data', 'figs', name + '.png')
    if not os.path.exists(path):
        raise SystemExit(f'missing {path}: figure images are not in git; extract them from the paper (topic AGENTS.md, "Figures")')
    return skia.Image.open(path)


def tag(c, s, x, y, a=1.0, align='left', size=17):
    note(c, s, x, y, a, size, 'y' if s.startswith('our') else 'muted', align)


def figcard(c, name, x, y, w=None, h=None, a=1.0, src=None, label=None, pad=10):
    """A crop of one of the paper's figures on a light card, top-left (x, y), width w (or height h). Returns (w, h)."""
    im = fig(name)
    sx0, sy0, sx1, sy1 = src or (0, 0, 1, 1)
    asp = (im.height() * (sy1 - sy0)) / (im.width() * (sx1 - sx0))
    if w is None:
        w = h / asp
    h = w * asp
    if a <= 0:
        return w, h
    with layer(c, a):
        with xform(c, 0, 0, 0.96 + 0.04 * a, 0, x + w / 2, y + h / 2):
            rrect(c, x - pad, y - pad, w + 2 * pad, h + 2 * pad, 10, fill=CARD)
            r = skia.Rect.MakeLTRB(sx0 * im.width(), sy0 * im.height(), sx1 * im.width(), sy1 * im.height())
            c.drawImageRect(im, r, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True))
    if label:
        note(c, f'{label}  ·  {ARXIV}', x - pad, y + h + pad + 24, a, 16, 'muted')
    return w, h


# ---------------------------------------------------------------- the room
def delegate(c, x, y, s=1.0, color='ink', a=1.0, folder=0.0, glow=0.0, fa=0.55):
    """A delegate seated at (x, y) = the centre of the head; s=1 is about 30 px wide."""
    if a <= 0:
        return
    if glow > 0:
        circle(c, x, y + 10 * s, 34 * s, fill=color, a=a * glow * .25)
    circle(c, x, y, 9 * s, fill=color, a=a)
    p = skia.Path()
    p.addRoundRect(skia.Rect.MakeXYWH(x - 14 * s, y + 12 * s, 28 * s, 20 * s), 10 * s, 10 * s)
    c.drawPath(p, paint(color, a * fa))
    if folder > 0:
        rrect(c, x - 9 * s, y + 18 * s, 18 * s, 13 * s, 2, fill=NB, a=a * folder, fa=a * folder)


def seat_x(x0, i, dx):
    return x0 + i * dx


def size_of(i, big=True):
    return (1.25 - 0.55 * i / (N - 1)) if big else 0.95


def row(c, x0, y, t, a=1.0, dx=36.0, big=True, named=None, hl=None, dim=0.0, label=None, label_a=None, folder=0.0,
        names_a=1.0, names_below=True):
    """46 delegates from x0, `big`: the most connected first (larger). named: {i: (name, colour)}; hl: {i: glow 0..1}."""
    if a <= 0:
        return
    named = NAMED if named is None else named
    hl = hl or {}
    for i in range(N):
        x = seat_x(x0, i, dx)
        s = size_of(i, big)
        name = named.get(i)
        colr = name[1] if name else 'ink'
        da = a * ((1 - dim) if not name and i not in hl else 1)
        delegate(c, x, y, s, colr, da * (1 if name else .8), folder, hl.get(i, 0.0), fa=.75 if name else .5)
        if name and names_a > 0:
            text(c, name[0], x, y + (66 if names_below else -30) * s + (0 if names_below else 0), 21, 600, colr, a * names_a, 'center')
    if label:
        text(c, label, x0 - 18, y - 78, 24, 500, 'muted', a * (1 if label_a is None else label_a), kind='mono')


def notebook(c, x, y, s=1.0, a=1.0, rot=-6):
    if a <= 0:
        return
    with layer(c, a):
        with xform(c, x, y, s, rot):
            rrect(c, -26, -18, 52, 36, 4, fill=NB, a=1, fa=1)
            line(c, 0, -17, 0, 17, '#b3a173', .9, 2)
            for k in range(3):
                line(c, -20, -8 + k * 8, -5, -8 + k * 8, '#8c8172', .8, 1.6)
                line(c, 5, -8 + k * 8, 20, -8 + k * 8, '#8c8172', .8, 1.6)


def notebook_run(c, x0, y, dx, prog, a=1.0, trail=True, color='y'):
    """The notebook travelling one way down a row: prog 0..1 from the first seat to the last, with the path behind it."""
    if a <= 0:
        return
    xe = seat_x(x0, (N - 1) * clamp(prog), dx)
    if trail and prog > 0:
        line(c, x0, y - 40, xe, y - 40, color, a * .55, 3)
        for k in range(int((xe - x0) // 120)):
            xx = x0 + 60 + k * 120
            arrow(c, xx - 10, y - 40, xx + 10, y - 40, color, a * .7, 2.5, head=9)
    notebook(c, xe, y - 40, 1.0, a)


def ocean_seat(c, x, y, s=1.0, a=1.0, glow=0.0, label=True):
    """The empty chair: a dashed outline where the ocean's delegate would sit."""
    if a <= 0:
        return
    if glow > 0:
        circle(c, x, y + 10 * s, 60 * s, fill=OCEAN, a=a * glow * .28)
    circle(c, x, y, 10 * s, stroke=OCEAN, sw=2.5, a=a)
    p = skia.Path()
    p.addRoundRect(skia.Rect.MakeXYWH(x - 15 * s, y + 13 * s, 30 * s, 21 * s), 10 * s, 10 * s)
    c.drawPath(p, paint(OCEAN, a, stroke=2.5, effect=skia.DashPathEffect.Make([7, 6], 0)))
    if label:
        text(c, 'ocean?', x, y + 72 * s, 24, 600, OCEAN, a, 'center', kind='italic')


def world_strip(c, x, y, w, h, a=1.0, pac=0.0, t=0.0):
    """A schematic world as a band, west to east: Pacific, S. America, Atlantic, Africa, Asia (an illustration)."""
    if a <= 0:
        return {}
    rrect(c, x, y, w, h, 18, fill='#16304f', a=a * .9, fa=a * .9)
    lands = [('S. America', .22, .34, AMZ), ('Africa', .46, .6, AFR), ('Asia', .68, .9, TIB)]
    pos = {}
    for name, u0, u1, colr in lands:
        rrect(c, x + w * u0, y + 16, w * (u1 - u0), h - 32, 14, fill='#2c3a2e', a=a, fa=a)
        text(c, name, x + w * (u0 + u1) / 2, y + h / 2 + 9, 26, 600, colr, a, 'center')
        pos[name] = (x + w * (u0 + u1) / 2, y + h / 2)
    px = x + w * .1
    if pac > 0:
        circle(c, px, y + h / 2, h * .34 * (1 + .06 * math.sin(t * 3)), fill='#f07a4f', a=a * pac * .55)
    text(c, 'Pacific', px, y + h / 2 + 9, 26, 600, '#9fc6f0', a, 'center', kind='italic')
    pos['Pacific'] = (px, y + h / 2)
    return pos


def check(c, x, y, s, a=1.0, ok=True, color='f'):
    if a <= 0:
        return
    if ok:
        draw_poly(c, [(x - 12 * s, y), (x - 3 * s, y + 10 * s), (x + 14 * s, y - 12 * s)], color, a, 4 * s)
    else:
        line(c, x - 10 * s, y - 10 * s, x + 10 * s, y + 10 * s, color, a, 4 * s)
        line(c, x - 10 * s, y + 10 * s, x + 10 * s, y - 10 * s, color, a, 4 * s)


def hbar(c, x, y, w, h, v, vmax, color, t, t0, label=None, a=1.0, fmt='{:.2f}', size=34, dur=1.0):
    k = ramp(t, t0, dur, e_out)
    if k <= 0 or a <= 0:
        return
    if label:
        text(c, label, x - 24, y + h * .66, 25, 500, 'ink', a * k, 'right')
    rrect(c, x, y, max(4, w * v / vmax * k), h, 6, fill=color, a=a, fa=a * .9)
    text(c, fmt.format(v), x + w * v / vmax * k + 16, y + h * .72, size, 700, color, a * k)


def question_cards(c, t, qs, y0=340, dy=240, h=200, size=38):
    for i, (q, ti) in enumerate(qs):
        k = ramp(t, ti, 0.9, e_expo)
        if k <= 0:
            continue
        yy = y0 + i * dy
        with layer(c, k):
            with xform(c, 0, (1 - k) * 30):
                panel(c, MX, yy, W - 2 * MX, h)
                line(c, MX + 36, yy + 1, MX + 156, yy + 1, 'y', 1, 4, cap='butt')
                text(c, f'{i + 1}', MX + 50, yy + h * 0.63, 72, 300, 'y', 1, kind='italic')
                rich(c, q, MX + 150, yy + h * 0.45, size, W - 2 * MX - 220, t, ti + 0.3, 0.03, 0.45)
