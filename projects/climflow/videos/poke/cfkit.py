"""cfkit: drawing pieces for the climflow `poke` video and its shorts (Zhang et al., arXiv:2612.24319). Shorts use it with
SOURCES = ['climflow/videos/poke'] and `from cfkit import *`. Keep signatures stable.

Figures   fig(name): ../../data/figs/<name>.png (gitignored; see topic AGENTS.md "Figures"); figcard(c, name, x, y, w, h, a, src, label)
Pictures  tiles(c, x, y, w, h, a, hi, t): the 46 IPCC AR6 land regions as tiles at rough centroids (illustration)
          forecaster(c, x, y, w, h, a, glow): the AI box;  cards(c, x, y, a, green, s): a stack of record cards
          ripple(c, x, y, t, t0, color, a, r): rings spreading from a point
Labels    tag(c, s, x, y, a, align): 'illustration…' notes;  ILLUS
Other     TitleCard (LINE1, LINE2), question_cards(c, t, qs)
"""
import functools, math, os
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.timeline import Scene
from aiglainer.notes import swash

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.join(HERE, '..', '..')
ARXIV = 'arXiv:2612.24319'
CARD = '#f6f1e7'
WARM, COOL, LEAF, SEA = '#f2a23a', '#5fb0f0', '#58c48a', '#4f98ee'
ILLUS = 'illustration (our picture)'

# IPCC AR6 land regions (Iturbide et al. 2020) in the paper's numbering 0-45 (the numbers on its maps); rough centroids
# (lon, lat) typed by hand for a schematic only, never for data.
AR6 = [('GIC', -40, 72), ('NWN', -125, 65), ('NEN', -80, 65), ('WNA', -120, 45), ('CNA', -97, 42), ('ENA', -78, 38),
       ('NCA', -105, 25), ('SCA', -88, 13), ('CAR', -70, 18), ('NWS', -76, 2), ('NSA', -60, 4), ('NES', -40, -8),
       ('SAM', -58, -12), ('SWS', -72, -30), ('SES', -55, -30), ('SSA', -70, -48), ('NEU', 10, 62), ('WCE', 8, 48),
       ('EEU', 40, 52), ('MED', 15, 38), ('SAH', 10, 23), ('WAF', -3, 8), ('CAF', 18, 0), ('NEAF', 40, 8), ('SEAF', 35, -8),
       ('WSAF', 18, -25), ('ESAF', 30, -25), ('MDG', 47, -20), ('RAR', 100, 72), ('WSB', 75, 60), ('ESB', 120, 60),
       ('RFE', 160, 60), ('WCA', 65, 40), ('ECA', 100, 42), ('TIB', 88, 33), ('EAS', 115, 30), ('ARP', 45, 22),
       ('SAS', 78, 20), ('SEA', 110, 5), ('NAU', 135, -15), ('CAU', 135, -25), ('EAU', 150, -28), ('SAU', 135, -35),
       ('NZ', 172, -42), ('EAN', 90, -78), ('WAN', -60, -78)]
AMAZON, CAFR, TIBET = 10, 22, 34          # NSA (north South America), CAF, TIB: which tiles we highlight in our picture


@functools.lru_cache(maxsize=16)
def fig(name):
    path = os.path.join(TOPIC, 'data', 'figs', name + '.png')
    if not os.path.exists(path):
        raise SystemExit(f'missing {path}: the figure images are not in git. Put the paper (arXiv:2612.24319) at '
                         'projects/climflow/paper/paper.pdf and extract them (topic AGENTS.md, "Figures").')
    return skia.Image.open(path)


def tag(c, s, x, y, a=1.0, align='left', size=17):
    note(c, s, x, y, a, size, 'y' if s.startswith('our') or s.startswith('illustration') else 'muted', align)


def figcard(c, name, x, y, w=None, h=None, a=1.0, src=None, label=None, pad=10, k=None):
    """A crop of one of the paper's figures on a light card, top-left (x, y), width w (or height h). Returns (w, h)."""
    im = fig(name)
    sx0, sy0, sx1, sy1 = src or (0, 0, 1, 1)
    asp = (im.height() * (sy1 - sy0)) / (im.width() * (sx1 - sx0))
    if w is None:
        w = h / asp
    h = w * asp
    if a <= 0:
        return w, h
    k = a if k is None else k
    with layer(c, a):
        with xform(c, 0, 0, 0.96 + 0.04 * k, 0, x + w / 2, y + h / 2):
            rrect(c, x - pad, y - pad, w + 2 * pad, h + 2 * pad, 10, fill=CARD)
            r = skia.Rect.MakeLTRB(sx0 * im.width(), sy0 * im.height(), sx1 * im.width(), sy1 * im.height())
            c.drawImageRect(im, r, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True))
    if label:
        note(c, f'{label}  ·  {ARXIV}', x - pad, y + h + pad + 24, a, 16, 'muted')
    return w, h


def tile_xy(i, x, y, w, h):
    _, lon, lat = AR6[i]
    return x + (lon + 180) / 360 * w, y + (90 - lat) / 180 * h


def tiles(c, x, y, w, h, a=1.0, hi=None, t=0.0, size=None, labels=None, ocean=0.0, dim=0.55):
    """The 46 land regions as rounded tiles in a w x h box (equirectangular, schematic). hi: {index: (colour, strength 0-1)}.
    labels: {index: text}. ocean > 0 tints the empty sea between them."""
    if a <= 0:
        return
    hi = hi or {}
    s = size or w / 19
    with layer(c, a):
        if ocean > 0:
            rrect(c, x - 20, y - 20, w + 40, h + 40, 24, fill=SEA, fa=.10 * ocean)
        for i in range(46):
            px, py = tile_xy(i, x, y, w, h)
            colr, k = hi.get(i, ('ink', 0.0))
            rrect(c, px - s / 2, py - s / 2, s, s, s * .22, fill=mix('#6f6a73', colr, k) if k else '#6f6a73', fa=dim + (1 - dim) * k)
            if k > .5:
                rrect(c, px - s / 2, py - s / 2, s, s, s * .22, stroke=colr, sw=3, a=k, glow=6)
        for i, lab in (labels or {}).items():
            px, py = tile_xy(i, x, y, w, h)
            tw = text_width(lab, 22, 600, 'mono')
            rrect(c, px - tw / 2 - 8, py + s * .5 + 8, tw + 16, 32, 8, fill='bg0', fa=.85)
            text(c, lab, px, py + s * .5 + 31, 22, 600, hi.get(i, ('ink', 0))[0], 1, 'center', kind='mono')


def ripple(c, x, y, t, t0, color=WARM, a=1.0, r=120, n=3, dur=1.6):
    """Rings spreading from (x, y), starting at t0."""
    if a <= 0 or t < t0:
        return
    for j in range(n):
        u = (t - t0 - j * .35) / dur
        if 0 <= u <= 1:
            circle(c, x, y, 10 + r * e_out(u), stroke=color, sw=4 * (1 - u) + 1, a=a * (1 - u))


def forecaster(c, x, y, w=360, h=220, a=1.0, glow=0.0, label='the forecaster'):
    """The trained AI as a box (illustration)."""
    if a <= 0:
        return
    with layer(c, a):
        rrect(c, x, y, w, h, 26, fill='panel', fa=.95, glow=int(10 * glow))
        rrect(c, x, y, w, h, 26, stroke='g', sw=3, a=.6 + .4 * glow)
        for k in range(4):
            for j in range(5):
                circle(c, x + w * (.2 + .15 * j), y + h * (.28 + .16 * k), 7, fill='g', a=.25 + .5 * glow * ((j + k) % 2))
        text(c, label, x + w / 2, y + h + 40, 26, 600, 'g', 1, 'center', kind='mono')


def cards(c, x, y, a=1.0, green=0.0, s=1.0, n=5, title='recent months'):
    """A stack of record cards; green > 0 tints one card (the edited Amazon) green."""
    if a <= 0:
        return
    with layer(c, a):
        with xform(c, x, y, s):
            for k in range(n):
                ox, oy = k * 14, k * 14
                rrect(c, ox, oy, 230, 150, 12, fill=CARD, fa=1)
                for j in range(4):
                    line(c, ox + 22, oy + 36 + j * 26, ox + 200 - 30 * (j % 2), oy + 36 + j * 26, '#8c8172', .8, 3)
            if green > 0:
                ox = oy = (n - 1) * 14
                rrect(c, ox, oy, 230, 150, 12, fill=mix(CARD, LEAF, .75 * green), fa=1)
                text(c, 'amazon', ox + 115, oy + 70, 26, 700, '#1f3a2a', green, 'center', kind='mono')
                text(c, '+ greener', ox + 115, oy + 110, 26, 600, '#1f3a2a', green, 'center', kind='italic')
            text(c, title, 115 + (n - 1) * 7, 150 + (n - 1) * 14 + 40, 22, 500, 'muted', 1, 'center', kind='mono')


def question_cards(c, t, qs, y0=340, dy=260, h=220, size=38):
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


class TitleCard(Scene):
    """Subclass and set LINE1, LINE2 (amber italic)."""
    dur = 9.0
    fade_in = 0.2
    cues = [(0.0, 'impact_soft')]
    LINE1, LINE2 = 'Does the Amazon', "move Tibet's weather?"

    def draw(self, c, t):
        tiles(c, 1080, 300, 760, 380, ramp(t, 0.0, 1.2), {AMAZON: (WARM, 1), TIBET: (COOL, ramp(t, 1.6, .8))}, t)
        ax, ay = tile_xy(AMAZON, 1080, 300, 760, 380); bx, by = tile_xy(TIBET, 1080, 300, 760, 380)
        ripple(c, ax, ay, t % 3.0, 0.3, WARM, ramp(t, 0.5, .6), 80)
        tag(c, 'illustration: the 46 land regions', 1460, 760, ramp(t, 1.5, .8), 'center')
        x0 = MX + 20
        kicker(c, f'an explainer of {ARXIV}', x0, 300, ramp(t, 0.2, 0.8), 'muted', 18)
        k = ramp(t, 0.1, 1.0, e_expo)
        with layer(c, k):
            text(c, self.LINE1, x0, 430 + (1 - k) * 40, 92, 700, 'ink', 1, tracking=-0.01)
            w = text(c, self.LINE2, x0, 550 + (1 - k) * 40, 92, 400, 'y', 1, kind='italic')
            swash(c, x0 - 4, x0 + w + 6, 576, 'y', 1, ramp(t, 0.8, 0.9, e_io), w=4)
        text(c, 'from “From Prediction to Discovery: Learning Climate Teleconnections', x0, 690, 24, 500, 'muted', ramp(t, 1.6, 0.8))
        text(c, 'with Graph-Guided State Space Models”', x0, 724, 24, 500, 'muted', ramp(t, 1.6, 0.8))
        text(c, 'Kexuan Zhang  ·  Feini Huang  ·  Paolo Frazzetto', x0, 784, 26, 500, 'ink', ramp(t, 1.9, 0.8))
        text(c, 'Gustau Camps-Valls  ·  Yang Tang  ·  Jürgen Kurths', x0, 824, 26, 500, 'ink', ramp(t, 2.0, 0.8))
        kicker(c, 'shanghai  ·  valencia  ·  berlin  ·  december 2026', x0, 874, ramp(t, 2.3, 0.8), 'muted', 16)
