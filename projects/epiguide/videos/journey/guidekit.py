"""guidekit: shared drawing pieces for the epiguide topic (Su, Potapczynski, Qiu, Hughes, Wilson, "Epiplexity Guided
Data Selection and Generation for Out-of-Distribution Generalization", arXiv:2608.11746v2). Hosted by
projects/epiguide/videos/journey; other pieces list SOURCES = ['epiguide/videos/journey'] and `from guidekit import *`.

Data
  tdata('fig2.json')            the TOPIC's data/ (projects/epiguide/data: fig2, fig7, fig4, fig9, fig6_10,
                                ours_checks, ours_writer; see extract_paper.py and lab/)
  FIG3, T1, TASKS, CHANCE, T3, GLUE, T2                tables typed from the paper (section noted at each)
  fig(name), figcard(c, name, x, y, w=None, a, label, h=None, src=(x0, y0, x1, y1))   crops of data/figs/*.png
Colours (Fig. 2 middle / Table hues, lightened for the dark ground)
  NAT (no selection, brown), ADOC (ADO, tan), EPI (EpiSelect / EpiGen, teal), WEB (PileCC, blue), PRE (pretrained
  GPT-2), FROZ (FrozenGen), PPLC (looping writer), NOB (NoBuffer)
Labels (house rule: every chart or drawing carries one)
  tag(c, ILLUS | OURS | READ | CHECK | 'text', x, y, a, align)   our* tags are amber, the rest muted
  src(c, 'Table 1', x, y, a, align)                             'data: Table 1 · arXiv:2608.11746'
  hdr(scene, c, t, num, kick, title, sub)
Drawings
  loss_area(c, x, y, w, h, kind, t, t0, dur, a, floor_drop=0)    a falling loss curve with the area above its floor
                                                                 shaded ('trivial' | 'structured' | 'noise'); ILLUS
  start_grid(seed, K=31) -> (K, K) ints in {0, 1, 2}              one Dir(10, 1, ..., 1) starting draw, binned like Fig. 4
  draw_grid(c, grid, x, y, size, a, t, t0)                       a binned 31 x 31 grid in Fig. 4's three blues
  bars(...), curve(...), stamp(...), card(...), question_cards(...)
Scenes
  TitleCard (a shelf of spines and the loss-area motif), EndCard (TAKE, STATS)

Every helper animates from (t, t0) so narrated time-warps work.
"""
import functools, json, math, os
import numpy as np
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.timeline import Scene
from aiglainer.notes import lamp, sticky, swash, hand_arrow

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC_DATA = os.path.normpath(os.path.join(HERE, '..', '..', 'data'))
FIGS = os.path.join(TOPIC_DATA, 'figs')

PAPER_TITLE = 'Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization'
AUTHORS = 'Ellen Su  ·  Andres Potapczynski  ·  Shikai Qiu  ·  Edward Hughes  ·  Andrew Gordon Wilson'
AFFIL = 'new york university  ·  inherent  ·  neurips 2026'
CITE = 'Su, Potapczynski, Qiu, Hughes & Wilson.  Epiplexity Guided Data Selection and Generation.  arXiv:2608.11746v2, 2026.'
ARXIV = 'arxiv.org/abs/2608.11746'
CODE = 'github.com/eysu35/EpiSelect  ·  github.com/eysu35/EpiGen'
HUD = 'epiplexity guided  ·  an explainer'

ILLUS, OURS, READ, CHECK = 'illustration', 'our arithmetic', 'our reading', 'our check'
NAT, ADOC, EPI, WEB = '#b98545', '#e8d29a', '#5cb8ad', '#5aa6ec'
PRE, FROZ, PPLC, NOB = '#2f8f86', '#cfe9e5', '#f07a4f', '#c3a6d8'
G_LIGHT, G_MID, G_DARK = '#2a2b40', '#6faed6', '#2f7fd0'     # Fig. 4 bins on the dark ground: 0-0.1, 0.1-0.2, 0.2-0.5
CARD = '#f4f1ea'

# Fig. 3 bar labels (ADO vs OnlyPileCC, 124M on the uncopyrighted Pile; average accuracy)
FIG3 = [('ARC', 0.19, 0.22), ('HS', 0.29, 0.30), ('LAM', 0.33, 0.34), ('PIQA', 0.64, 0.65), ('SciQ', 0.76, 0.74),
        ('WG', 0.51, 0.51), ('LogiQA', 0.25, 0.23)]
FIG3_AVG = (0.42, 0.43)
# Table 1: zero-shot accuracy (%), 10 tasks then the average; mean over 3 seeds; (std of the average)
TASKS = ['ARC', 'BBQ', 'CSQA', 'HSwag', 'LAM', 'LogiQA2', 'OBQA', 'PIQA', 'SciQ', 'WinoG']
CHANCE = [25, 100 / 3, 20, 25, 0, 25, 25, 50, 25, 50]       # guessing rates (LAMBADA is open-ended)
T1 = {'124M': {'Natural': [32.8, 40.6, 18.9, 28.0, 30.7, 22.9, 15.7, 60.8, 85.5, 50.7, 38.7],
               'ADO': [34.0, 40.1, 20.5, 28.1, 30.9, 23.9, 16.1, 62.3, 86.5, 51.7, 39.4],
               'EpiSelect': [34.9, 43.0, 20.3, 28.3, 30.2, 23.6, 15.5, 62.4, 86.5, 50.9, 39.5]},
      '1.3B': {'Natural': [40.0, 32.3, 19.6, 33.2, 45.2, 24.1, 19.1, 65.3, 91.1, 52.2, 42.2],
               'ADO': [41.1, 31.5, 20.1, 34.3, 45.5, 24.6, 20.3, 67.3, 91.2, 52.3, 42.8],
               'EpiSelect': [42.0, 33.4, 20.3, 34.3, 45.5, 24.9, 19.7, 67.8, 91.6, 53.2, 43.3]}}
T1_STD = {'124M': {'Natural': 0.5, 'ADO': 0.2, 'EpiSelect': 0.3}, '1.3B': {'Natural': 0.2, 'ADO': 0.2, 'EpiSelect': 0.1}}
# Table 3: GLUE dev (x100), mean over 3 seeds; (average, std)
GLUE = ['CoLA', 'SST-2', 'MRPC', 'QQP', 'MNLI', 'QNLI', 'RTE']
T3 = {'Pretrained': [26.1, 91.4, 77.0, 89.0, 81.6, 88.2, 64.3], 'FrozenGen': [38.6, 91.3, 78.7, 89.2, 81.6, 88.3, 64.5],
      'EpiGen': [41.5, 91.6, 78.3, 89.1, 81.5, 88.4, 66.4], 'PPL': [37.5, 91.1, 78.5, 89.1, 81.7, 88.3, 65.0],
      'NoBuffer': [39.1, 91.4, 78.2, 89.1, 81.5, 88.4, 66.3]}
T3_AVG = {'Pretrained': (73.9, 1.6), 'FrozenGen': (76.0, 0.2), 'EpiGen': (76.7, 0.3), 'PPL': (75.9, 0.3), 'NoBuffer': (76.3, 0.4)}
# Table 2: learner perplexity (OWT, SlimPajama, FineWeb) and the writer's samples (GPT-2 ppl, 4-gram repetition)
T2 = {'Real text': (None, None, None, 25.4, 0.034), 'Pretrained': (24.7, 29.8, 35.1, None, None),
      'FrozenGen': (26.6, 31.2, 37.7, 63.1, 0.016), 'EpiGen': (27.4, 32.6, 39.4, 58.2, 0.007),
      'PPL': (32.9, 38.4, 48.9, 5.8, 0.468), 'NoBuffer': (29.0, 34.4, 41.8, 169.7, 0.002)}

# ---------------------------------------------------------------- data
@functools.lru_cache(maxsize=32)
def _read(path):
    return json.load(open(path))

def tdata(name):
    p = os.path.join(TOPIC_DATA, name)
    if os.path.exists(p):
        return _read(p)
    return load_json(name)

@functools.lru_cache(maxsize=16)
def fig(name):
    return skia.Image.open(os.path.join(FIGS, name + '.png'))

def figcard(c, name, x, y, w=None, a=1.0, label=None, h=None, pad=10, k=1.0, src=None):
    """A crop of one of the paper's figures on a light card, top-left (x, y), width w (or height h).
    src = (x0, y0, x1, y1) in 0..1 picks a sub-rectangle. Returns (w, h) of the image."""
    im = fig(name)
    sx0, sy0, sx1, sy1 = src or (0, 0, 1, 1)
    asp = (im.height() * (sy1 - sy0)) / (im.width() * (sx1 - sx0))
    if w is None:
        w = h / asp
    h = w * asp
    if a <= 0:
        return w, h
    with layer(c, a * k):
        with xform(c, 0, 0, 0.95 + 0.05 * k, 0, x + w / 2, y + h / 2):
            rrect(c, x - pad, y - pad, w + 2 * pad, h + 2 * pad, 10, fill=CARD)
            r = skia.Rect.MakeLTRB(sx0 * im.width(), sy0 * im.height(), sx1 * im.width(), sy1 * im.height())
            c.drawImageRect(im, r, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.CubicResampler.Mitchell()),
                            skia.Paint(AntiAlias=True))
    if label:
        note(c, f'{label}  ·  arXiv:2608.11746', x - pad, y + h + pad + 26, a * 0.9, 16)
    return w, h

# ---------------------------------------------------------------- labels and headers
def tag(c, s, x, y, a=1.0, align='left', size=16):
    colr = 'y' if s.startswith('our') else 'muted'
    note(c, s, x, y, a, size, colr, align)

def src(c, ref, x, y, a=1.0, align='left', size=16, extra=''):
    s = f'data: {ref}  ·  arXiv:2608.11746' + (f'  ·  {extra}' if extra else '')
    note(c, s, x, y, a * 0.9, size, 'muted', align)

def hdr(scene, c, t, num, kick, title, sub=None, **kw):
    header(c, t, getattr(scene, 'NUM', num), kick, title, sub=sub, **kw)

def stamp(c, s, x, y, color='r', a=1.0, k=1.0, rot=-6, size=34, align='center'):
    if a <= 0 or k <= 0:
        return
    w = text_width(s, size, 600, 'mono', 0.06) + 44
    h = size + 30
    sc = 1.0 + 0.6 * (1 - k)
    with xform(c, x, y, sc, rot):
        x0 = -w / 2 if align == 'center' else 0
        with layer(c, a * clamp(k * 1.4)):
            rrect(c, x0, -h / 2, w, h, 10, fill='panel', fa=0.94)
            rrect(c, x0, -h / 2, w, h, 10, fill=color, fa=0.12)
            rrect(c, x0, -h / 2, w, h, 10, stroke=color, sw=3)
            text(c, s, x0 + 22, size * 0.36, size, 600, color, 1, kind='mono', tracking=0.06)

def card(c, x, y, w, h, title, body, colr, t, t0, size=30, title_size=34):
    k = ramp(t, t0, 0.8, e_expo)
    if k <= 0:
        return
    with layer(c, k):
        with xform(c, 0, (1 - k) * 30):
            panel(c, x, y, w, h)
            line(c, x + 30, y + 1, x + 150, y + 1, colr, 1, 4, cap='butt')
            text(c, title, x + 30, y + 62, title_size, 400, 'ink', 1, kind='italic')
            rich(c, body, x + 30, y + 120, size, w - 60, t, t0 + 0.3, 0.025, 0.45, lh=1.36)

def question_cards(c, t, qs, y0=300, dy=176, h=148, size=33):
    for i, (q, ti) in enumerate(qs):
        k = ramp(t, ti, 0.9, e_expo)
        if k <= 0:
            continue
        yy = y0 + i * dy
        with layer(c, k):
            with xform(c, 0, (1 - k) * 30):
                panel(c, MX, yy, W - 2 * MX, h)
                line(c, MX + 36, yy + 1, MX + 156, yy + 1, 'y', 1, 4, cap='butt')
                text(c, f'{i + 1}', MX + 50, yy + h * 0.66, 64, 300, 'y', 1, kind='italic')
                rich(c, q, MX + 140, yy + h * 0.47, size, W - 2 * MX - 200, t, ti + 0.3, 0.025, 0.45)

# ---------------------------------------------------------------- charts
def curve(c, ax, xs, ys, color, a=1.0, prog=1.0, w=3.5, dash=None, dots=False, r=5, glow=0):
    if a <= 0 or prog <= 0:
        return
    pts = ax.pts(xs, ys)
    draw_poly(c, pts, color, a, w, prog=prog, dash=dash, glow=glow)
    if dots:
        n = max(1, int(round(len(pts) * prog)))
        for x, y in pts[:n]:
            circle(c, x, y, r, fill=color, a=a)

def vbar(c, x, base_y, w, h_px, colr, a=1.0, prog=1.0, label=None, val=None, fmt='{:.1f}', fs=22, err_px=0):
    """A vertical bar of height h_px rising from base_y; optional value above and an error whisker."""
    if a <= 0:
        return
    hh = h_px * prog
    rrect(c, x, base_y - hh, w, hh, 5, fill=colr, fa=0.9 * a)
    if err_px and prog > 0.9:
        line(c, x + w / 2, base_y - hh - err_px, x + w / 2, base_y - hh + err_px, 'ink', a * 0.8, 2)
        line(c, x + w / 2 - 8, base_y - hh - err_px, x + w / 2 + 8, base_y - hh - err_px, 'ink', a * 0.8, 2)
        line(c, x + w / 2 - 8, base_y - hh + err_px, x + w / 2 + 8, base_y - hh + err_px, 'ink', a * 0.8, 2)
    if val is not None and prog > 0.6:
        text(c, fmt.format(val), x + w / 2, base_y - hh - 14 - err_px, fs, 600, colr, a * ramp(prog, 0.6, 0.4), 'center', kind='mono')
    if label:
        text(c, label, x + w / 2, base_y + 32, fs - 2, 500, 'muted', a, 'center')

# ---------------------------------------------------------------- the epiplexity picture
LOSS_SHAPES = {
    # (start, floor, rate, power): an illustration of the three kinds of data in Fig. 1a
    'trivial': lambda u: 0.12 + 0.88 * np.exp(-u * 40),
    'structured': lambda u: 0.18 + 0.82 * (1 + 14 * u) ** -1.1,
    'noise': lambda u: 0.93 + 0.07 * np.exp(-u * 6) + 0 * u,
}

def loss_area(c, x, y, w, h, kind, t, t0, dur, a=1.0, color='ink', area_color='y', label=None, fs=24, floor=True):
    """A loss curve drawn on over `dur` seconds from t0, then the area between it and its final value fills in.
    Box: (x, y) top-left, w x h. An illustration (label it)."""
    if a <= 0:
        return
    u = np.linspace(0, 1, 200)
    v = LOSS_SHAPES[kind](u)
    pts = np.stack([x + u * w, y + h - v * h], 1)
    prog = ramp(t, t0, dur, e_io)
    fin = pts[-1, 1]
    ka = ramp(t, t0 + dur * 0.8, 0.9)
    if ka > 0:
        path = skia.Path()
        path.moveTo(pts[0, 0], fin)
        for px, py in pts:
            path.lineTo(px, py)
        path.lineTo(pts[-1, 0], fin)
        path.close()
        c.drawPath(path, paint(area_color, a * ka * 0.32))
    line(c, x, y + h, x + w, y + h, 'muted', a * 0.7, 1.6)
    line(c, x, y, x, y + h, 'muted', a * 0.7, 1.6)
    if floor and ka > 0:
        line(c, x, fin, x + w, fin, 'muted', a * ka * 0.8, 1.6, dash=[8, 7])
    draw_poly(c, pts, color, a, 3.5, prog=prog)
    if label:
        text(c, label, x + w / 2, y + h + 44, fs, 600, 'ink', a, 'center')

# ---------------------------------------------------------------- Fig. 4 and its starting guess
@functools.lru_cache(maxsize=16)
def start_grid(seed, K=31):
    """One starting draw of gamma as App. B describes (each row ~ Dir(10 on its own domain, 1 elsewhere)), binned
    like Fig. 4: 0 = below 0.1, 1 = 0.1-0.2, 2 = 0.2 and above. Our check (lab/check_paper.py does 20,000)."""
    rng = np.random.default_rng(seed)
    g = np.zeros((K, K), int)
    for m in range(K):
        p = np.ones(K); p[m] = 10
        row = rng.dirichlet(p)
        g[m] = np.where(row >= 0.2, 2, np.where(row >= 0.1, 1, 0))
    return g

def fig4_grid():
    return np.array(tdata('fig4.json')['grid'])

def grid_counts(g):
    K = len(g)
    off = ~np.eye(K, dtype=bool)
    return int((np.diag(g) == 2).sum()), int((np.diag(g) == 1).sum()), int((g[off] >= 1).sum())

def draw_grid(c, g, x, y, size, a=1.0, t=1e9, t0=0.0, dur=1.2):
    """Draw a binned K x K grid, cells revealed row by row from t0 over dur seconds."""
    if a <= 0:
        return
    K = len(g)
    cs = size / K
    rrect(c, x - 6, y - 6, size + 12, size + 12, 8, fill='#16172a', fa=a)
    rows = int(K * ramp(t, t0, dur, e_lin)) if t < t0 + dur else K
    cols = {0: G_LIGHT, 1: G_MID, 2: G_DARK}
    for i in range(rows):
        for j in range(K):
            v = g[i, j]
            if v == 0:
                continue
            rrect(c, x + j * cs + 0.6, y + i * cs + 0.6, cs - 1.2, cs - 1.2, 1.5, fill=cols[v], fa=a)
    rrect(c, x - 6, y - 6, size + 12, size + 12, 8, stroke='line', sw=1.4, a=a)

def grid_legend(c, x, y, a=1.0, fs=16):
    for i, (colr, s) in enumerate([(G_DARK, '0.2 – 0.5'), (G_MID, '0.1 – 0.2'), (G_LIGHT, 'below 0.1')]):
        rrect(c, x + i * 150, y - 14, 18, 18, 3, fill=colr, fa=a)
        note(c, s, x + i * 150 + 26, y, a, fs, 'muted')

# ---------------------------------------------------------------- shelves
def shelf(c, x, y, w, n, a=1.0, t=1e9, t0=0.0, pick=None, seed=7, hmin=90, hmax=170, lit='y', heights=None, colors=None):
    """A row of n book spines on a plank (an illustration of a corpus sorted into domains)."""
    if a <= 0:
        return
    rng = np.random.default_rng(seed)
    hues = ['g', 'f', 'v', 'c', 'x', 'g', 'r']
    sw = w / n
    for i in range(n):
        h = heights[i] if heights is not None else hmin + (hmax - hmin) * rng.random()
        fa = 0.35 + 0.25 * rng.random()
        k = ramp(t, t0 + 0.03 * i, 0.5, e_expo)
        if k <= 0:
            continue
        colr = colors[i] if colors is not None else hues[i % len(hues)]
        if pick is not None and i == pick:
            rrect(c, x + i * sw + 2, y - h * k - 20, sw - 4, h * k, 4, fill=lit, a=a, fa=a * 0.95, glow=10)
        else:
            rrect(c, x + i * sw + 2, y - h * k, sw - 4, h * k, 4, fill=colr, a=a, fa=a * fa)
    rrect(c, x - 12, y, w + 24, 12, 3, fill='#6b4a26', fa=a)

# ---------------------------------------------------------------- title and end cards
class TitleCard(Scene):
    """TITLE ('*word*' amber italic), SUBTITLE, AUTHORS, AFFIL, KICKER; on the right, a shelf and the loss-area motif."""
    dur = 9.0
    fade_in = 0.2
    cues = [(0.0, 'impact')]
    TITLE = 'What Should a Model *Read* Next?'
    SUBTITLE = 'Epiplexity Guided Data Selection and Generation'
    KICKER = 'an explainer of arXiv:2608.11746'
    TITLE_SIZE = 104

    def draw(self, c, t):
        x0 = MX + 40
        loss_area(c, 1290, 250, 480, 260, 'structured', t, 0.2, 2.2, 0.9)
        shelf(c, 1280, 820, 500, 16, 0.9, t, 0.6, pick=11)
        tag(c, ILLUS, 1290, 870, ramp(t, 2.5, 0.8))
        kicker(c, self.KICKER, x0, 330, ramp(t, 0.2, 0.8), 'muted', 18)
        k = ramp(t, 0.1, 1.0, e_expo)
        parts = self.TITLE.split('*')
        size = self.TITLE_SIZE
        tot = sum(text_width(p_, size, 400, 'italic') if i % 2 else text_width(p_, size, 700, tracking=-0.01)
                  for i, p_ in enumerate(parts) if p_)
        size = size * min(1.0, 1040 / max(tot, 1))
        with layer(c, k):
            xx, yy = x0, 500 + (1 - k) * 40
            for i, p_ in enumerate(parts):
                if not p_:
                    continue
                if i % 2:
                    wd = text(c, p_, xx, yy, size, 400, 'y', 1, kind='italic')
                    swash(c, xx - 4, xx + wd + 6, yy + size * 0.22, 'y', 1, ramp(t, 0.8, 0.9, e_io), w=4)
                else:
                    wd = text(c, p_, xx, yy, size, 700, 'ink', 1, tracking=-0.01)
                xx += wd
        text(c, self.SUBTITLE, x0, 600, 34, 400, 'ink', ramp(t, 1.2, 0.7), kind='italic')
        text(c, 'for Out-of-Distribution Generalization', x0, 644, 34, 400, 'ink', ramp(t, 1.3, 0.7), kind='italic')
        text(c, AUTHORS, x0, 730, 24, 500, 'ink', ramp(t, 2.0, 0.8))
        kicker(c, AFFIL, x0, 780, ramp(t, 2.6, 0.8), 'muted', 17)

class EndCard(Scene):
    """Takeaway + citation + code link. Subclasses set TAKE (rich text), STATS [(big, small, colour)]."""
    dur = 14.0
    fade_out = 1.6
    cues = [(0.2, 'chime'), (12.5, 'outro')]
    TAKE, STATS, NEXT = '', [], 'an unofficial explainer, not made by the authors'

    def draw(self, c, t):
        kicker(c, 'the takeaway', W / 2, 210, ramp(t, 0.3, 1.0, e_expo), 'y', 20, align='center')
        rich(c, self.TAKE, W / 2, 290, 46, 1560, t, 0.6, 0.05, 0.6, 1, 'center', base_w=600, lh=1.25)
        n = max(1, len(self.STATS))
        step = min(560, (W - 2 * MX - 80) / n)
        for i, (big, small, colr) in enumerate(self.STATS):
            k = ramp(t, 2.5 + i * 0.35, 0.8, e_expo)
            stat(c, MX + 40 + i * step, 560, big, small, colr, k, 60)
        k2 = ramp(t, 4.0, 0.9)
        with layer(c, k2):
            line(c, MX, 690, W - MX, 690, 'line', 1, 1.5)
            text(c, CITE, MX, 745, 22, 600, 'ink')
            text(c, ARXIV + '   ·   code: ' + CODE, MX, 790, 21, 500, 'g', 1, kind='mono')
            if self.NEXT:
                kicker(c, self.NEXT, MX, 850, 1, 'muted', 17)
