"""Native 9:16 scenes for projects/epiguide/shorts/* (lazy, map, ownwriting, cheats, cola).

Each scene has `vertical = True` and draws in aiglainer.short.BOX (720 x 700), origin top-left. Big type: labels
>= 19 px, numbers >= 28 px. Self-contained (no SOURCES): engine helpers only.

Data: Fig. 3 averages and Tables 2-3 typed here with their source; Fig. 9 curves from the topic's data/fig9.json and
the toy run from data/ours_writer.json (both committed); the Fig. 4 crop from projects/epiguide/data/figs/fig4_gamma.png
(gitignored: run ../extract_paper.py on a fresh clone). The simulated starting grids are computed here (App. B's
Dirichlet, seeded). Our checks say "our check" / "our toy"; illustrations say "illustration". Facts and wording rules:
projects/epiguide/AGENTS.md.

Scenes, by short:
  lazy        LazyShelf (41 % of the uncopyrighted Pile is web text), LazyBars (Fig. 3: ADO 0.42, web only 0.43)
  map         MapFig (Fig. 4 crop: diagonal + 13 faint links), MapPrior (three of our starting grids + the counts)
  ownwriting  OwnTwins (two identical GPT-2s; zero expected gradient, our point), OwnFlat (Fig. 9 learner loss)
  cheats      CheatText (our toy: language / easy / one batch / scrapbook) and CheatNumbers (Table 2)
  cola        ColaSplit (Table 3: each student's gain over GPT-2, CoLA vs the other six tests)
"""
import functools, json, math, os
import numpy as np
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.timeline import Scene

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.normpath(os.path.join(HERE, '..'))
BW, BH = 720, 700
OURS = 'our check'
TOY = 'our toy run (not the paper)'
ILLUS = 'illustration'


def tdata(name):
    with open(os.path.join(TOPIC, 'data', name)) as f:
        return json.load(f)


def lab(c, s, x, y, a=1.0, align='left', color='muted', size=20):
    note(c, s, x, y, a, size, color, align)


def tag(c, s, x, y, a=1.0, align='left', size=19):
    text(c, s, x, y, size, 500, 'y' if s.startswith('our') else 'muted', a, align, kind='mono')


def src(c, s, x, y, a=1.0, align='left', size=19):
    text(c, s + '  ·  arXiv:2608.11746', x, y, size, 400, 'muted', a, align, kind='mono')


@functools.lru_cache(None)
def _img(path):
    return skia.Image.open(path)


def fig(c, name, x, y, w, a=1.0):
    im = _img(os.path.join(TOPIC, 'data', 'figs', name))
    h = w * im.height() / im.width()
    rrect(c, x - 6, y - 6, w + 12, h + 12, 10, fill='#f4f1ea', fa=a)
    draw_image(c, im, x, y, w, h, a)
    return h


def bar(c, x, y, w, h, color, a=1.0, k=1.0, fa=0.85):
    if k > 0:
        rrect(c, x, y, max(2, w * k), h, 6, fill=color, fa=fa * a)


# =============================================================== lazy
class LazyShelf(Scene):
    """The uncopyrighted Pile: 17 shelves, PileCC (web text) is 41 % of the tokens (Sec. 3.3)."""
    vertical = True
    dur = 13.0
    cues = [(0.3, 'whoosh_soft'), (4.0, 'pop')]
    SPINES = 17

    def draw(self, c, t):
        k = ramp(t, 0.2, 0.8)
        rng = np.random.default_rng(3)
        x, y0, w = 40, 360, 640
        cols = ['g', 'f', 'v', 'c', 'x', 'r']
        # one long shelf: the web-text block (41 %) then 16 narrow ones (their shares aren't given: illustration)
        kw = ramp(t, 3.5, 1.0, e_out)
        ww = 0.41 * w
        rrect(c, x, y0 - 230, ww, 230, 8, fill='y', fa=(0.35 + 0.55 * kw) * k)
        text(c, 'web pages', x + ww / 2, y0 - 120, 30, 700, 'bg0' if kw > 0.5 else 'ink', k, 'center')
        text(c, '41%', x + ww / 2, y0 - 70, 44, 300, 'bg0' if kw > 0.5 else 'ink', k, 'center', kind='italic')
        rest = w - ww - 8
        for i in range(16):
            sw = rest / 16
            h = 140 + 70 * rng.random()
            rrect(c, x + ww + 8 + i * sw, y0 - h, sw - 4, h, 4, fill=cols[i % 6], fa=0.45 * k)
        rrect(c, x - 10, y0, w + 20, 14, 4, fill='#6b4a26', fa=k)
        lab(c, 'the Pile, copyrighted parts removed: 17 shelves', 40, 420, k, size=21)
        lab(c, 'wikipedia, code, science papers, medicine, law...', 40, 452, ramp(t, 1.2, 0.6), size=20)
        src(c, 'Sec. 3.3', 40, 640, k)
        tag(c, ILLUS + ': other shelves\' widths', 40, 672, k)


class LazyBars(Scene):
    """Fig. 3: average over 7 tasks, ADO 0.42 vs trained on PileCC alone 0.43 (bars as printed, two decimals)."""
    vertical = True
    dur = 18.0
    cues = [(0.3, 'draw'), (3.0, 'pop'), (7.0, 'pop')]

    def draw(self, c, t):
        k = ramp(t, 0.2, 0.7)
        text(c, 'average score on 7 held-out tests', 40, 60, 24, 600, 'ink', k)
        rows = [('clever selector (ADO)', 0.42, 'c', 1.0), ('web pages only', 0.43, 'y', 3.0)]
        for i, (name, v, colr, t0) in enumerate(rows):
            kk = ramp(t, t0, 1.0, e_out)
            y = 130 + i * 130
            text(c, name, 40, y, 24, 500, 'ink', kk)
            bar(c, 40, y + 18, 560 * v / 0.5, 56, colr, 1, kk)
            text(c, f'{v:.2f}', 40 + 560 * v / 0.5 * kk + 14, y + 60, 34, 700, colr, kk, kind='mono')
        kl = ramp(t, 7.0, 0.9, e_back)
        if kl > 0:
            text(c, 'a test one shelf can match', 40, 480, 30, 600, 'ink', kl)
            text(c, "can't rank the clever methods", 40, 522, 30, 400, 'y', kl, kind='italic')
        src(c, 'Fig. 3', 40, 660, k)


# =============================================================== map
class MapFig(Scene):
    """Fig. 4: the fitted shelf-to-shelf grid at the end of training. No shelf names; three colour bins."""
    vertical = True
    dur = 13.0
    cues = [(0.3, 'whoosh_soft'), (5.5, 'pop')]

    def draw(self, c, t):
        k = ramp(t, 0.2, 0.9, e_out)
        h = fig(c, 'fig4_gamma.png', 110, 40, 500, k)
        kl = ramp(t, 5.5, 0.8)
        lab(c, 'each shelf helps itself (diagonal)', 40, 600, k, color='ink', size=22)
        lab(c, 'plus 13 faint one-way links (by our count)', 40, 632, kl, color='y', size=22)
        src(c, 'Fig. 4, no shelf names', 40, 676, k)


@functools.lru_cache(None)
def prior_grid(seed, K=31):
    rng = np.random.default_rng(seed)
    G = np.zeros((K, K))
    for m in range(K):
        a = np.ones(K); a[m] = 10.0
        G[m] = rng.dirichlet(a)
    return G


def draw_grid(c, G, x, y, size, a=1.0):
    K = len(G)
    cell = size / K
    rrect(c, x - 3, y - 3, size + 6, size + 6, 4, fill='#f4f1ea', fa=a)
    for i in range(K):
        for j in range(K):
            v = G[i, j]
            if v >= 0.2:
                colr = '#08519c'
            elif v >= 0.1:
                colr = '#6baed6'
            else:
                continue
            rrect(c, x + j * cell, y + i * cell, cell, cell, 0, fill=colr, fa=a)


class MapPrior(Scene):
    """Three of our simulated starting grids (App. B: each row ~ Dir(10 on the diagonal, 1 elsewhere), 31 x 31, binned
    like Fig. 4), then the counts: Fig. 4 27 / 4 / 13 vs typical 23.5 / 7.3 / 15.3 (data/ours_checks.json)."""
    vertical = True
    dur = 23.0
    cues = [(0.3, 'pop'), (1.3, 'pop'), (2.3, 'pop'), (8.0, 'draw')]

    def draw(self, c, t):
        for i, seed in enumerate((1, 2, 3)):
            kk = ramp(t, 0.3 + i * 1.0, 0.8, e_expo)
            if kk > 0:
                draw_grid(c, prior_grid(seed), 22 + i * 232, 40, 214, kk)
        k = ramp(t, 0.3, 0.6)
        lab(c, 'random starting guesses, before any fitting', 22, 290, k, color='ink', size=22)
        tag(c, OURS + ': drawn like the paper\'s start (App. B)', 22, 322, k)
        kc = ramp(t, 8.0, 0.9)
        rows = [('', 'Fig. 4', 'start guess'), ('strong diagonal', '27', '20 to 27'),
                ('faint links', '13', '10 to 21')]
        for r_, (name, a_, b_) in enumerate(rows):
            kr = ramp(t, 8.0 + r_ * 0.8, 0.7)
            y = 400 + r_ * 56
            text(c, name, 22, y, 24, 500, 'ink', kr)
            text(c, a_, 400, y, 28 if r_ else 20, 700 if r_ else 500, 'y' if r_ else 'muted', kr, 'center', kind='mono')
            text(c, b_, 590, y, 28 if r_ else 20, 700 if r_ else 500, 'g' if r_ else 'muted', kr, 'center', kind='mono')
        tag(c, OURS + ': 90% ranges, 20,000 draws', 22, 580, ramp(t, 9.6, 0.6))
        kq = ramp(t, 13.0, 0.9, e_back)
        if kq > 0:
            text(c, 'learned, or just the start?', 22, 640, 32, 400, 'y', kq, kind='italic')


# =============================================================== ownwriting
class OwnTwins(Scene):
    """Two identical copies of GPT-2: writer and student. Zero expected gradient (our point, standard maths)."""
    vertical = True
    dur = 17.0
    cues = [(0.3, 'pop'), (1.2, 'pop'), (6.0, 'draw')]

    def draw(self, c, t):
        for i, (name, t0) in enumerate((('writer', 0.3), ('student', 1.2))):
            kk = ramp(t, t0, 0.8, e_back)
            x = 60 + i * 340
            rrect(c, x, 60, 260, 180, 22, fill='panel', stroke='line', fa=0.95 * kk, a=kk)
            text(c, 'GPT-2', x + 130, 140, 44, 700, 'ink', kk, 'center')
            text(c, name, x + 130, 190, 26, 500, 'y' if i == 0 else 'g', kk, 'center', kind='mono')
        ka = ramp(t, 2.5, 0.8)
        if ka > 0:
            arrow(c, 330, 150, 390, 150, 'y', ka, 4, head=14)
            lab(c, 'writes text for', 360, 280, ka, 'center', size=20)
        kk = ramp(t, 4.5, 0.6)
        text(c, 'identical at the start', 360, 330, 28, 600, 'ink', kk, 'center')
        km = ramp(t, 6.0, 0.9)
        if km > 0:
            rrect(c, 60, 380, 600, 150, 16, fill='panel2', fa=0.9 * km)
            text(c, 'average push from its own samples', 360, 430, 24, 500, 'muted', km, 'center')
            text(c, '= 0', 360, 492, 52, 700, 'y', km, 'center', kind='mono')
        tag(c, OURS + ': standard maths, not the paper\'s', 360, 600, ramp(t, 7.0, 0.6), 'center')


class OwnFlat(Scene):
    """Fig. 9 (left): learner loss on generated data, frozen writer (flat, 4.16 -> 4.26) vs trained writer (4.29 ->
    3.86), from data/fig9.json (the paper's smoothed curves)."""
    vertical = True
    dur = 19.0
    cues = [(0.3, 'draw'), (5.5, 'draw'), (11.0, 'stamp_soft')]

    def draw(self, c, t):
        d = tdata('fig9.json')
        ax = Axes(90, 70, 580, 400, (0, 60000), (3.8, 4.4))
        k = ramp(t, 0.2, 0.7)
        ax.draw(c, k, xticks=[0, 30000, 60000], yticks=[3.8, 4.0, 4.2, 4.4], fmt='{:.1f}', xfmt='{:g}')
        for key, colr, t0, name, xy in (('loss_frozen', 'v', 0.6, 'frozen writer', (60000, 4.33, 'right')),
                                        ('loss_epigen', 'y', 5.5, 'trained writer', (12000, 3.86, 'left'))):
            pts = [tuple(map(float, ax.px(x, y))) for x, y in d[key]]
            kk = ramp(t, t0, 2.5, e_io)
            if kk > 0:
                draw_poly(c, pts, colr, 1, 4, prog=kk)
                X, Y = ax.px(xy[0], xy[1])
                text(c, name, float(X), float(Y), 22, 600, colr, ramp(t, t0 + 2.0, 0.6), xy[2])
        lab(c, "student's error on the writer's text", 90, 40, k, size=21)
        lab(c, 'training step', 380, 530, k, 'center', size=19)
        kq = ramp(t, 11.0, 0.9, e_back)
        if kq > 0:
            text(c, 'yet even the frozen', 40, 590, 28, 600, 'ink', kq)
            text(c, "writer's student gained on tests", 40, 628, 28, 400, 'y', kq, kind='italic')
        src(c, 'Fig. 9', 40, 680, k)


# =============================================================== cheats
class CheatText(Scene):
    """Our toy run (lab/writer_lab.py, data/ours_writer.json): a 12-token Markov language; sample text from the
    language and from writers trained with three rewards (seed 0, 48 tokens each)."""
    vertical = True
    dur = 25.0
    cues = [(0.3, 'pop'), (3.5, 'pop'), (8.0, 'pop'), (14.0, 'pop')]

    def draw(self, c, t):
        d = tdata('ours_writer.json')
        rows = [('the language', d['world_text_seed0'][0], 'muted', 0.3, ''),
                ('reward easy text', d['arms']['ppl']['text_seed0'][0], 'r', 3.5, 'loops'),
                ('reward one batch', d['arms']['nobuffer']['text_seed0'][0], 'c', 8.0, 'crammable loops'),
                ('reward the scrapbook', d['arms']['buffer']['text_seed0'][0], 'y', 14.0, 'stays natural')]
        for i, (name, s, colr, t0, verdict) in enumerate(rows):
            kk = ramp(t, t0, 0.8)
            if kk <= 0:
                continue
            y = 50 + i * 140
            text(c, name, 30, y, 25, 600, 'ink' if colr == 'muted' else colr, kk)
            text(c, verdict, 690, y, 22, 500, colr, ramp(t, t0 + 1.5, 0.6), 'right', kind='mono')
            for j in range(2):
                seg = s[j * 24:(j + 1) * 24]
                n = int(len(seg) * ramp(t, t0 + 0.2 + j * 0.4, 1.2, e_lin))
                text(c, ' '.join(seg[:n]), 30, y + 44 + j * 36, 26, 500, colr if colr != 'muted' else 'ink', kk,
                     kind='mono')
        tag(c, TOY, 30, 640, ramp(t, 0.3, 0.6))
        lab(c, 'tiny 12-letter language, bigram writer and student', 30, 672, ramp(t, 0.3, 0.6), size=19)


class CheatNumbers(Scene):
    """Table 2 (generator samples): 4-gram repetition and GPT-2 perplexity: real text 0.034 / 25.4, PPL reward 0.468 /
    5.8, NoBuffer 0.002 / 169.7, EpiGen 0.007 / 58.2."""
    vertical = True
    dur = 15.0
    cues = [(0.3, 'draw'), (6.0, 'pop')]

    def draw(self, c, t):
        k = ramp(t, 0.2, 0.7)
        text(c, 'in the paper (GPT-2 writers)', 30, 50, 26, 600, 'ink', k)
        hdrs = ('', 'repeats', 'surprise')
        rows = [('real web text', '3%', '25'), ('reward easy text', '47%', '6'),
                ('reward one batch', '0.2%', '170'), ('scrapbook', '0.7%', '58')]
        cols = ['muted', 'r', 'c', 'y']
        for j, hname in enumerate(hdrs):
            text(c, hname, [30, 470, 630][j], 110, 21, 500, 'muted', k, 'left' if j == 0 else 'center', kind='mono')
        for i, (name, rep, ppl) in enumerate(rows):
            kk = ramp(t, 0.8 + i * 1.2, 0.7)
            y = 170 + i * 70
            text(c, name, 30, y, 26, 500, 'ink' if i == 0 else cols[i], kk)
            text(c, rep, 470, y, 30, 700, cols[i] if i else 'ink', kk, 'center', kind='mono')
            text(c, ppl, 630, y, 30, 700, cols[i] if i else 'ink', kk, 'center', kind='mono')
        lab(c, 'repeats: 4-token stretches seen earlier in the passage', 30, 470, k, size=19)
        lab(c, "surprise: GPT-2's perplexity on the text", 30, 498, k, size=19)
        kq = ramp(t, 6.0, 0.9, e_back)
        if kq > 0:
            text(c, 'reward learning that sticks,', 30, 580, 32, 600, 'ink', kq)
            text(c, 'not cramming', 30, 622, 32, 400, 'y', kq, kind='italic')
        src(c, 'Table 2', 690, 660, k, 'right')


# =============================================================== cola
class ColaSplit(Scene):
    """Table 3: each student's average GLUE gain over GPT-2 (73.9), split into CoLA's share (CoLA gain / 7) and the
    other six tests' (our arithmetic): FrozenGen 2.09 (1.80 CoLA), EpiGen 2.74 (2.20), PPL 1.94 (1.63), NoBuffer
    2.34 (1.86)."""
    vertical = True
    dur = 26.0
    cues = [(0.3, 'draw'), (6.0, 'pop'), (12.0, 'stamp_soft')]
    ROWS = [('trained writer', 2.74, 2.20, 'y'), ('frozen writer', 2.09, 1.80, 'v'),
            ('looping writer', 1.94, 1.63, 'r'), ('near-gibberish', 2.34, 1.86, 'c')]

    def draw(self, c, t):
        k = ramp(t, 0.2, 0.7)
        text(c, 'gain over GPT-2 (GLUE average)', 30, 50, 26, 600, 'ink', k)
        sc = 200
        for i, (name, tot, cola, colr) in enumerate(self.ROWS):
            kk = ramp(t, 0.6 + i * 1.1, 0.8, e_out)
            y = 110 + i * 105
            text(c, name, 30, y, 24, 500, colr, kk)
            ks = ramp(t, 6.0, 1.0)
            bar(c, 30, y + 16, sc * cola, 50, colr, 1, kk, 0.9)
            bar(c, 30 + sc * cola * kk, y + 16, sc * (tot - cola), 50, colr, 1, kk, 0.35)
            text(c, f'+{tot:.1f}', 30 + sc * tot * kk + 14, y + 54, 30, 700, colr, kk, kind='mono')
        kl = ramp(t, 6.0, 0.8)
        rrect(c, 30, 560, 26, 26, 4, fill='ink', fa=0.9 * kl)
        lab(c, 'from one grammar test (CoLA)', 66, 581, kl, color='ink', size=21)
        rrect(c, 30, 600, 26, 26, 4, fill='ink', fa=0.35 * kl)
        lab(c, 'the other six tests', 66, 621, kl, color='ink', size=21)
        tag(c, OURS + ': split from Table 3', 30, 668, kl)
        src(c, 'Table 3', 30, 694, k)
