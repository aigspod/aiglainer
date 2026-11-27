"""writerkit: drawing pieces for "Reward the Lesson, Not the Cram" (epiguide topic; Su et al., arXiv:2608.11746v2).

Data
  tdata(name)          a JSON file from the topic's data/ (projects/epiguide/data: fig9.json, fig6_10.json,
                       ours_writer.json from lab/writer_lab.py)
Labels
  tag(c, s, x, y, a, align)    lowercase mono; anything starting 'our' is amber (our toy run / our reading)
  src(c, ref, x, y, a)         'data: Table 2 · arXiv:2608.11746'
  hdr(scene, c, t, num, kicker, title, sub)
Pictures
  bot(c, x, y, s, color, a, label, mouth)      a small robot head (writer or student), an illustration
  page(c, x, y, w, h, a, color, lines, seed)    a sheet of text drawn as ruled strokes
  letters(c, s, x, y, size, a, color, reps)     a mono letter string; reps=True paints repeated 4-grams amber
  loss_sketch(c, ax, ys, color, t, t0, dur, area)   an illustrative loss curve with the area above its floor
  bars(c, x, y, w, h, vals, colors, labels, ...)    simple vertical bars with value labels
Scenes
  TitleCard, EndCard, question_cards(c, t, qs)
Every helper animates from (t, t0), so narrated time-warps work.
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

AUTHORS = 'Ellen Su  ·  Andres Potapczynski  ·  Shikai Qiu  ·  Edward Hughes  ·  Andrew Gordon Wilson'
AFFIL = 'new york university  ·  inherent  ·  neurips 2026  ·  arxiv:2608.11746'
CITE = ('Su, Potapczynski, Qiu, Hughes, Wilson.  Epiplexity Guided Data Selection and Generation for '
        'Out-of-Distribution Generalization.  NeurIPS 2026.  arXiv:2608.11746v2.')
ARXIV = 'arxiv.org/abs/2608.11746'
CODE = 'github.com/eysu35/EpiGen'
PAPER = 'Su et al. 2026'

ILLUS, TOY, READ, SUGG = 'illustration', 'our toy run (not the paper’s)', 'our reading', 'our suggestions'

# colours for the arms, used everywhere
ARM = dict(frozen='muted', ppl='c', nobuffer='x', buffer='f', real='ink', pretrained='g')
ARM_NAME = dict(frozen='frozen writer', ppl='easy-text reward', nobuffer='one-batch reward', buffer='scrapbook reward',
                real='real text', pretrained='GPT-2 (start)')


@functools.lru_cache(maxsize=8)
def tdata(name):
    with open(os.path.join(TOPIC_DATA, name)) as f:
        return json.load(f)


# ---------------------------------------------------------------- labels
def tag(c, s, x, y, a=1.0, align='left', size=16):
    colr = 'y' if s.startswith('our') else 'muted'
    note(c, s, x, y, a * (1.0 if colr == 'y' else 0.9), size, colr, align)


def src(c, ref, x, y, a=1.0, align='left', size=16):
    note(c, f'data: {ref}  ·  arXiv:2608.11746', x, y, a * 0.9, size, 'muted', align)


def hdr(scene, c, t, num, kick, title, sub=None, **kw):
    header(c, t, getattr(scene, 'NUM', num), kick, title, sub=sub, **kw)


# ---------------------------------------------------------------- pictures
def bot(c, x, y, s=1.0, color='g', a=1.0, label=None, mouth=0.0, t=0.0):
    """A small robot head centred at (x, y): rounded face, two eyes, an antenna. An illustration."""
    if a <= 0:
        return
    with layer(c, a):
        with xform(c, x, y, s):
            line(c, 0, -78, 0, -108, color, 1, 4)
            circle(c, 0, -114, 9, fill=color, glow=8)
            rrect(c, -80, -78, 160, 136, 34, fill='panel2', stroke=color, sw=4)
            blink = 1.0 - 0.9 * window((t * 0.37) % 4.0, 3.7, 3.85, 0.05, 0.05)
            for ex in (-32, 32):
                rrect(c, ex - 12, -30 - 14 * blink, 24, 28 * blink + 2, 10, fill=color)
            mw = 46 + 20 * mouth
            line(c, -mw / 2, 26, mw / 2, 26, color, 0.9, 4)
    if label:
        text(c, label, x, y + 100 * s, 26 * max(s, 0.8), 600, color, a, 'center')


def page(c, x, y, w, h, a=1.0, color='ink', lines=7, seed=0, k=1.0, fill='#f3ecdf', ink_a=0.55):
    """A sheet of text: a light card with ruled strokes of random length (k reveals the strokes)."""
    if a <= 0:
        return
    rng = np.random.default_rng(seed)
    with layer(c, a):
        rrect(c, x, y, w, h, 6, fill=fill)
        gap = (h - 30) / max(1, lines)
        n = int(math.ceil(lines * k))
        for i in range(n):
            ln = w - 36 - (rng.random() * 0.45 * w if i % 3 == 2 else rng.random() * 0.12 * w)
            line(c, x + 18, y + 22 + i * gap, x + 18 + ln, y + 22 + i * gap, '#3a3550', ink_a, max(2, h / 60))


def rep_mask(s):
    """True for each letter that belongs to a 4-gram already seen earlier in the string."""
    m = [False] * len(s)
    seen = set()
    for i in range(len(s) - 3):
        g = s[i:i + 4]
        if g in seen:
            for j in range(i, i + 4):
                m[j] = True
        seen.add(g)
    return m


def letters(c, s, x, y, size=34, a=1.0, color='ink', reps=True, prog=1.0, rep_color='y', align='left'):
    """A mono letter string; repeated 4-grams are painted rep_color (that's what '4-gram repetition' counts)."""
    if a <= 0:
        return 0
    n = int(round(len(s) * prog))
    s = s[:n]
    cw = text_width('m', size, 500, 'mono')
    if align == 'center':
        x = x - cw * len(s) / 2
    m = rep_mask(s) if reps else [False] * len(s)
    for i, ch in enumerate(s):
        text(c, ch, x + i * cw, y, size, 500, rep_color if m[i] else color, a * (1.0 if m[i] else 0.85), kind='mono')
    return cw * len(s)


def loss_sketch(c, ax, ys, color, t, t0, dur, area=True, fa=0.22, w=4, a=1.0):
    """An illustrative loss curve (ys over 0..1) drawn on over [t0, t0+dur], shading the area above its floor."""
    ys = np.asarray(ys, float)
    xs = np.linspace(0, 1, len(ys))
    pr = ramp(t, t0, dur, e_io)
    if pr <= 0 or a <= 0:
        return
    n = max(2, int(len(xs) * pr))
    pts = ax.pts(xs[:n], ys[:n])
    floor = ys[-1]
    if area:
        _, Yf = ax.px(0, floor)
        pth = skia.Path()
        pth.moveTo(pts[0][0], Yf)
        for p in pts:
            pth.lineTo(p[0], min(p[1], Yf))
        pth.lineTo(pts[-1][0], Yf)
        pth.close()
        c.drawPath(pth, paint(color, a * fa))
        X0, _ = ax.px(0, 0)
        X1, _ = ax.px(1, 0)
        line(c, X0, Yf, X1, Yf, 'muted', a * 0.6 * pr, 1.6, dash=[8, 8])
    draw_poly(c, pts, color, a, w)


def bars(c, x, y, w, h, vals, colors, labels, vmax, t, t0, a=1.0, fmt='{:.1f}', stagger=0.25, vmin=0.0,
         lab_size=22, val_size=26, gap=0.35):
    """Vertical bars: baseline at y + h; each grows in from t0 + i * stagger. Labels under, values on top."""
    n = len(vals)
    bw = w / (n + (n - 1) * gap)
    for i, (v, colr, lab) in enumerate(zip(vals, colors, labels)):
        k = ramp(t, t0 + i * stagger, 0.8, e_out)
        if k <= 0:
            continue
        bx = x + i * bw * (1 + gap)
        bh = h * (v - vmin) / (vmax - vmin) * k
        rrect(c, bx, y + h - bh, bw, bh, 6, fill=colr, a=a * k, fa=a * k * 0.85)
        text(c, fmt.format(v), bx + bw / 2, y + h - bh - 14, val_size, 700, colr, a * k, 'center')
        for j, part in enumerate(lab.split('\n')):
            text(c, part, bx + bw / 2, y + h + 34 + j * 26, lab_size, 500, 'muted', a * k, 'center')


def question_cards(c, t, qs, y0=300, dy=190, h=160, size=34):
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


# ---------------------------------------------------------------- title and end cards
class TitleCard(Scene):
    """Title, with a writer bot handing pages to a student bot on the right (illustration)."""
    dur = 9.0
    fade_in = 0.2
    cues = [(0.0, 'impact')]
    TITLE = 'Reward the Lesson, *Not the Cram*'
    SUBTITLE = 'can an AI write its own textbook?'
    KICKER = 'an explainer of arXiv:2608.11746'

    def draw(self, c, t):
        ka = ramp(t, 0.0, 1.0)
        bot(c, 1440, 230, 0.95, 'y', ka, 'writer', t=t)
        bot(c, 1760, 230, 0.95, 'g', ka, 'student', t=t + 1.3)
        for i in range(4):
            ph = ((t * 0.45 + i / 4) % 1.0)
            xx = 1500 + 200 * ph
            yy = 190 - 80 * math.sin(math.pi * ph)
            page(c, xx, yy, 56, 72, ka * window(ph, 0.05, 0.9, 0.1, 0.1, e_lin), lines=5, seed=i)
        x0 = MX + 40
        kicker(c, self.KICKER, x0, 330, ramp(t, 0.2, 0.8), 'muted', 18)
        k = ramp(t, 0.1, 1.0, e_expo)
        parts = self.TITLE.split('*')
        size = 96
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
        text(c, self.SUBTITLE, x0, 600, 38, 400, 'ink', ramp(t, 1.2, 0.7), kind='italic')
        text(c, 'from “Epiplexity Guided Data Selection and Generation”', x0, 680, 27, 500, 'muted', ramp(t, 1.8, 0.8))
        text(c, AUTHORS, x0, 735, 24, 500, 'ink', ramp(t, 2.0, 0.8))
        kicker(c, AFFIL, x0, 785, ramp(t, 2.6, 0.8), 'muted', 16)


class EndCard(Scene):
    dur = 14.0
    fade_out = 1.8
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
            text(c, CITE, MX, 745, 20, 600, 'ink')
            text(c, ARXIV + '   ·   code: ' + CODE, MX, 790, 22, 500, 'g', 1, kind='mono')
            text(c, 'earlier: From Entropy to Epiplexity (arXiv:2601.03220)  ·  youtu.be/JCLiEXVWQ7g', MX, 832, 20, 500,
                 'muted', 1, kind='mono')
            if self.NEXT:
                kicker(c, self.NEXT, MX, 885, 1, 'muted', 17)
