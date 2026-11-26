"""meshkit: drawing pieces for "The Mesh Shows Through" (audit topic; Gu & Last, arXiv:2611.25119v1).

Mesh (exact, computed: label EXACT)
  icosphere(level) -> (verts (n, 3), faces (m, 3), edges (k, 2))   the icosahedron split 4-to-1 `level` times and
                      pushed onto the unit sphere; level 6 has 40,962 vertices, GraphCast's mesh size (§2).
  MESH_COUNTS        vertex counts per level: 12, 42, 162, 642, 2562, 10242, 40962 (= 10 * 4^k + 2)
  vert_level(n6)     the coarsest level at which each level-6 vertex first appears (0..6): the multimesh hierarchy
  Globe(cx, cy, r, lon0, lat0)   orthographic projection; .xy(verts) -> (x, y, visible); .edges(c, verts, edges, ...),
                      .dots(c, verts, idx, ...), .outline(c, a)
Figures
  figcard(c, name, x, y, w=None, a, label, h=None, src=(x0, y0, x1, y1), k)   a crop of data/figs/<name>.png on a light card
Labels
  tag(c, s, x, y, a, align)   lowercase mono; anything starting 'our' is amber (our guess / our suggestions)
  src(c, ref, x, y, a)        'data: Fig. 5 · arXiv:2611.25119'
Scenes
  TitleCard (a level-3 mesh turning behind the title), EndCard, question_cards(c, t, qs)
Every helper animates from (t, t0), so narrated time-warps work.
"""
import functools, math, os
import numpy as np
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.timeline import Scene
from aiglainer.notes import lamp, sticky, swash, hand_arrow

HERE = os.path.dirname(os.path.abspath(__file__))
FIGS = os.path.normpath(os.path.join(HERE, '..', '..', 'data', 'figs'))

AUTHORS = 'Skylar Gu  ·  Christina Last'
AFFIL = 'mila  ·  mcgill university  ·  haziel  ·  neurips 2026 workshop  ·  arxiv:2611.25119'
CITE = 'Gu & Last.  Auditing Learned Dynamics in Weather Models.  NeurIPS 2026 workshop (Interpretability for Discovery).  arXiv:2611.25119v1.'
ARXIV = 'arxiv.org/abs/2611.25119'
CODE = 'github.com/Skylar-gu/causal-interp-climate'
PAPER = 'Gu & Last 2026'
CARD = '#f6f1e7'

EXACT, ILLUS, GUESS, SUGG = 'computed exactly', 'illustration', 'our guess', 'our suggestions'
MESH_COUNTS = [10 * 4 ** k + 2 for k in range(7)]

# ---------------------------------------------------------------- the icosahedral mesh (exact)
@functools.lru_cache(maxsize=8)
def icosphere(level):
    p = (1 + 5 ** 0.5) / 2
    v = [(-1, p, 0), (1, p, 0), (-1, -p, 0), (1, -p, 0), (0, -1, p), (0, 1, p), (0, -1, -p), (0, 1, -p),
         (p, 0, -1), (p, 0, 1), (-p, 0, -1), (-p, 0, 1)]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6),
         (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10),
         (8, 6, 7), (9, 8, 1)]
    verts = [np.array(x, float) / np.linalg.norm(x) for x in v]
    faces = list(f)
    for _ in range(level):
        cache, nf = {}, []
        def mid(a, b):
            key = (min(a, b), max(a, b))
            if key not in cache:
                m = verts[a] + verts[b]
                verts.append(m / np.linalg.norm(m))
                cache[key] = len(verts) - 1
            return cache[key]
        for a, b, c_ in faces:
            ab, bc, ca = mid(a, b), mid(b, c_), mid(c_, a)
            nf += [(a, ab, ca), (b, bc, ab), (c_, ca, bc), (ab, bc, ca)]
        faces = nf
    V = np.array(verts)
    F = np.array(faces)
    E = np.unique(np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), axis=1), axis=0)
    return V, F, E

def vert_level(level=6):
    """Index ranges: vertices are appended level by level, so vertex i first appears at the smallest k with
    i < MESH_COUNTS[k]."""
    n = MESH_COUNTS[level]
    return np.searchsorted(np.array(MESH_COUNTS), np.arange(n), side='right')

class Globe:
    """Orthographic view of the unit sphere: centre (cx, cy), radius r, looking at (lon0, lat0) degrees."""
    def __init__(self, cx, cy, r, lon0=0.0, lat0=15.0):
        self.cx, self.cy, self.r = cx, cy, r
        lo, la = math.radians(lon0), math.radians(lat0)
        # rotation that brings (lon0, lat0) to the viewer (+z), north up (+y)
        Rz = np.array([[math.cos(-lo), -math.sin(-lo), 0], [math.sin(-lo), math.cos(-lo), 0], [0, 0, 1]])
        Rx = np.array([[1, 0, 0], [0, math.cos(la), -math.sin(la)], [0, math.sin(la), math.cos(la)]])
        self.R = Rx @ Rz

    def xyz(self, verts):
        # world: x towards lon 0, y towards lon 90, z north -> view coords (right, up, toward viewer)
        p = verts @ self.R.T
        return p[:, 1], p[:, 2], p[:, 0]

    def xy(self, verts):
        a, b, d = self.xyz(np.asarray(verts, float))
        return self.cx + self.r * a, self.cy - self.r * b, d

    def outline(self, c, a=1.0, color='line', w=2.0, fill=True):
        if fill:
            p = skia.Paint(AntiAlias=True)
            p.setShader(skia.GradientShader.MakeRadial((self.cx - self.r * 0.3, self.cy - self.r * 0.35), self.r * 1.3,
                                                       [col('bg1', 0.95 * a), col('bg0', 0.95 * a)]))
            c.drawCircle(self.cx, self.cy, self.r, p)
        circle(c, self.cx, self.cy, self.r, stroke=color, sw=w, a=a)

    def edges(self, c, verts, edges, color='muted', a=1.0, w=1.0, back=0.0, prog=1.0):
        X, Y, D = self.xy(verts)
        n = int(len(edges) * clamp(prog))
        e = edges[:n]
        vis = (D[e[:, 0]] > 0) & (D[e[:, 1]] > 0)
        for sel, alpha in ((vis, a), (~vis, a * back)):
            if alpha <= 0 or not sel.any():
                continue
            path = skia.Path()
            for i, j in e[sel]:
                path.moveTo(X[i], Y[i]); path.lineTo(X[j], Y[j])
            p = paint(color, alpha, stroke=w)
            c.drawPath(path, p)

    def arcs(self, c, verts, pairs, color='y', a=1.0, w=2.0, n=24, prog=1.0, glow=0):
        """Great-circle arcs between vertex pairs (front-facing parts only)."""
        V = np.asarray(verts, float)
        for i, j in pairs:
            A, B = V[i], V[j]
            om = math.acos(clamp(float(A @ B), -1, 1))
            if om < 1e-6:
                continue
            ts = np.linspace(0, clamp(prog), n)
            P = (np.sin((1 - ts)[:, None] * om) * A + np.sin(ts[:, None] * om) * B) / math.sin(om)
            X, Y, D = self.xy(P)
            pts = [(x, y) for x, y, d in zip(X, Y, D) if d > 0]
            if len(pts) > 1:
                draw_poly(c, pts, color, a, w, glow=glow)

    def dots(self, c, verts, idx=None, color='y', a=1.0, r=2.0, glow=0):
        X, Y, D = self.xy(verts)
        idx = np.arange(len(X)) if idx is None else np.asarray(idx)
        idx = idx[D[idx] > 0]
        if a <= 0 or len(idx) == 0:
            return
        p = paint(color, a)
        if glow:
            p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, glow))
        pts = [skia.Point(float(X[i]), float(Y[i])) for i in idx]
        p.setStrokeWidth(2 * r)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawPoints(skia.Canvas.kPoints_PointMode, pts, p)

    def faces(self, c, verts, faces, color='y', a=1.0):
        X, Y, D = self.xy(verts)
        path = skia.Path()
        for f in faces:
            if (D[f] > 0).all():
                path.moveTo(X[f[0]], Y[f[0]]); path.lineTo(X[f[1]], Y[f[1]]); path.lineTo(X[f[2]], Y[f[2]]); path.close()
        c.drawPath(path, paint(color, a))

def blob_field(verts, centres, sig=0.25):
    """A smooth 'weather' field on the sphere: Gaussian bumps at (lon, lat) centres. Illustration only."""
    out = np.zeros(len(verts))
    for lon, lat, amp in centres:
        lo, la = math.radians(lon), math.radians(lat)
        u = np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])
        out += amp * np.exp(-(1 - verts @ u) / (sig ** 2 / 2))
    return out

def rot_lon(verts, deg):
    a = math.radians(deg)
    R = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    return verts @ R.T

# ---------------------------------------------------------------- figures
@functools.lru_cache(maxsize=16)
def fig(name):
    path = os.path.join(FIGS, name + '.png')
    if not os.path.exists(path):
        raise SystemExit(f'missing {path}: the figure renders are not in git. Put the paper (arXiv:2611.25119v1) at '
                         'projects/audit/paper/paper.pdf and run `.pixi/envs/default/bin/python -I projects/audit/extract_paper.py`.')
    return skia.Image.open(path)

def figcard(c, name, x, y, w=None, a=1.0, label=None, h=None, pad=10, k=1.0, src=None, credit=True):
    """A crop of one of the paper's figures on a light card, top-left (x, y), width w (or height h).
    src = (x0, y0, x1, y1) in 0..1 picks a sub-rectangle. Returns (w, h)."""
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
    if label and credit:
        note(c, f'{label} · {PAPER}', x - pad, y + h + pad + 24, a, 16, 'muted')
    return w, h

# Fig. 5 (data/figs/fig5.png, page 12 at 300 dpi) map crops, as fractions of the render; one per feature.
F5_MAP = {2954: 0.055, 2075: 0.177, 407: 0.309, 2585: 0.439, 2989: 0.571, 3535: 0.701}   # top of "Feature N" label
F5_X = (0.133, 0.406)
F5_H = 0.118

def f5_map(feature):
    y0 = F5_MAP[feature]
    return (F5_X[0], y0, F5_X[1], y0 + F5_H)

# ---------------------------------------------------------------- labels
def tag(c, s, x, y, a=1.0, align='left', size=16):
    colr = 'y' if s.startswith('our') else 'muted'
    note(c, s, x, y, a * (1.0 if colr == 'y' else 0.9), size, colr, align)

def src(c, ref, x, y, a=1.0, align='left', size=16):
    note(c, f'data: {ref}  ·  arXiv:2611.25119', x, y, a * 0.9, size, 'muted', align)

def hdr(scene, c, t, num, kick, title, sub=None, **kw):
    header(c, t, getattr(scene, 'NUM', num), kick, title, sub=sub, **kw)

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
    """Title over a slowly turning level-3 mesh (computed), right side."""
    dur = 9.0
    fade_in = 0.2
    cues = [(0.0, 'impact')]
    TITLE = 'The Mesh *Shows Through*'
    SUBTITLE = 'hidden scaffolding inside an AI weather model'
    KICKER = 'an explainer of arXiv:2611.25119'

    def draw(self, c, t):
        V, F, E = icosphere(3)
        g = Globe(1600, 470, 280, -40 + 6 * t, 20)
        ka = 0.75 * ramp(t, 0.0, 1.2)
        with layer(c, ka):
            g.outline(c, 1)
            g.edges(c, V, E, 'muted', 0.55, 1.2, back=0.06)
            V0 = V[:12]
            g.dots(c, V0, None, 'y', 1, 6, glow=0)
        x0 = MX + 40
        kicker(c, self.KICKER, x0, 330, ramp(t, 0.2, 0.8), 'muted', 18)
        k = ramp(t, 0.1, 1.0, e_expo)
        parts = self.TITLE.split('*')
        size = 100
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
        text(c, 'from “Auditing Learned Dynamics in Weather Models”', x0, 680, 27, 500, 'muted', ramp(t, 1.8, 0.8))
        text(c, AUTHORS, x0, 735, 27, 500, 'ink', ramp(t, 2.0, 0.8))
        kicker(c, AFFIL, x0, 785, ramp(t, 2.6, 0.8), 'muted', 16)

class EndCard(Scene):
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
            text(c, CITE, MX, 745, 21, 600, 'ink')
            text(c, ARXIV + '   ·   code: ' + CODE, MX, 790, 22, 500, 'g', 1, kind='mono')
            if self.NEXT:
                kicker(c, self.NEXT, MX, 850, 1, 'muted', 17)

@functools.lru_cache(maxsize=1)
def multimesh():
    """GraphCast-style multimesh on the level-6 vertices: the union of every level's edges (Lam et al. 2023).
    Returns (verts, edges_by_level list, degree per vertex). Exact."""
    V6 = icosphere(6)[0]
    E = [icosphere(k)[2] for k in range(7)]
    deg = np.zeros(len(V6), int)
    for e in E:
        np.add.at(deg, e.ravel(), 1)
    return V6, E, deg
