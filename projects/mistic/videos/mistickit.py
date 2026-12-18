"""mistickit: drawing pieces shared by every mistic video and short (Bommer et al., arXiv:2612.16160). Import it with
    sys.path.insert(1, <projects/mistic/videos>);  from mistickit import *
fig(name): data/figs/<name>.png (gitignored; `extract_paper.py`);  figcard(...): a labelled crop on a light card, returns (w, h)
tag(c, s, x, y, a, align): 'illustration…' notes;  question_cards(c, t, qs);  TitleCard: subclass, set LINE1, LINE2, art(c, t)
Keep signatures stable; piece-specific drawing goes in the piece's own scenes."""
import functools, math, os
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.timeline import Scene
from aiglainer.notes import swash

TOPIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ARXIV = 'arXiv:2612.16160'
CARD = '#f6f1e7'
WARM, COOL = '#f2a23a', '#5fb0f0'          # El Niño / La Niña (Fig. 5 uses orange and blue)
ILLUS = 'illustration (our picture)'


@functools.lru_cache(maxsize=16)
def fig(name):
    path = os.path.join(TOPIC, 'data', 'figs', name + '.png')
    if not os.path.exists(path):
        raise SystemExit(f'missing {path}: the figure images are not in git. Put the paper ({ARXIV}v2) at projects/mistic/paper/paper.pdf '
                         'and run projects/mistic/extract_paper.py (topic AGENTS.md, "Figures").')
    return skia.Image.open(path)


def tag(c, s, x, y, a=1.0, align='left', size=17):
    note(c, s, x, y, a, size, 'y' if s.startswith(('our', 'illustration')) else 'muted', align)


def figcard(c, name, x, y, w=None, h=None, a=1.0, src=None, label=None, pad=10, k=None):
    """A crop (src = x0, y0, x1, y1 as fractions) of a paper figure, top-left (x, y), width w (or height h). Returns (w, h)."""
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
    dur = 9.0
    fade_in = 0.2
    cues = [(0.0, 'impact_soft')]
    LINE1, LINE2, SIZE = '', '', 92

    def art(self, c, t):
        pass

    def draw(self, c, t):
        self.art(c, t)
        x0 = MX + 20
        kicker(c, f'an explainer of {ARXIV}', x0, 300, ramp(t, 0.2, 0.8), 'muted', 18)
        k = ramp(t, 0.1, 1.0, e_expo)
        with layer(c, k):
            text(c, self.LINE1, x0, 430 + (1 - k) * 40, self.SIZE, 700, 'ink', 1, tracking=-0.01)
            w = text(c, self.LINE2, x0, 550 + (1 - k) * 40, self.SIZE, 400, 'y', 1, kind='italic')
            swash(c, x0 - 4, x0 + w + 6, 576, 'y', 1, ramp(t, 0.8, 0.9, e_io), w=4)
        text(c, 'from “Can we intervene in a Deep Learning Weather Prediction Model?', x0, 690, 24, 500, 'muted', ramp(t, 1.6, 0.8))
        text(c, 'Opportunities and Perspectives”', x0, 724, 24, 500, 'muted', ramp(t, 1.6, 0.8))
        text(c, 'P. Bommer  ·  M. Kretschmer  ·  A. Hedström  ·  E. Kasteleyn', x0, 784, 26, 500, 'ink', ramp(t, 1.9, 0.8))
        text(c, 'A. Lucic  ·  F. Spuler  ·  F. Lehmann  ·  M. Höhne', x0, 824, 26, 500, 'ink', ramp(t, 2.0, 0.8))
        kicker(c, 'preprint  ·  december 2026', x0, 874, ramp(t, 2.3, 0.8), 'muted', 16)
