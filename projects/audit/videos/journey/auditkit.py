"""auditkit: shared drawing pieces for the audit topic ("Auditing Learned Dynamics in Weather Models", Gu & Last,
arXiv:2611.25119v1). Hosted by projects/audit/videos/journey; other pieces list SOURCES = ['audit/videos/journey'] and
`from auditkit import *`.

Data
  tdata('fig4_mslp.json')        the TOPIC's data/ (projects/audit/data: fig4_mslp.json, fig2a.json, ours_checks.json)
  T1, T3, T2, STORMS, ALPHAS     Tables 1-3 typed from the paper (MSLP error, hPa); T1['conv'|'vort'][i_alpha][i_storm]
  fig(name), figcard(c, name, x, y, w=None, a, label='Fig. 5', h=None, src=(x0, y0, x1, y1))
                                 crops of data/figs/<name>.png (extract_paper.py; not in git) on a light card
Colours (Fig. 2 / Fig. 4 hues, lightened for the dark ground)
  CONV (feature 2401, blue), VORT (feature 3316, green), ERA5 ('ink'), GC (unmodified GraphCast, grey), CTRL (muted)
Labels (house rule: every chart or drawing carries one)
  tag(c, ILLUS | OURS | READ | GUESS | EXACT | 'text', x, y, a, align)   OURS/READ/GUESS are amber, the rest muted
  src(c, 'Table 1', x, y, a, align)                                     'data: Table 1 · arXiv:2611.25119'
  hdr(scene, c, t, num, kick, title, sub)                               section header (renumber with NUM)
The mesh (exact: an icosahedron refined L times, 10·4^L + 2 nodes; level 6 = 40,962, GraphCast's mesh)
  icosphere(L) -> (verts (n,3), faces (m,3)); mesh_edges(L) -> (k,2); NODES[L]
  Globe(cx, cy, r, lon0, lat0, tilt): .proj(xyz) -> (X, Y, Z); .draw(c, a); .mesh(c, L, color, a, w, prog, rot);
    .lonlat(lon, lat) -> xyz; .blob(c, lon, lat, rad_deg, color, a) (a soft patch: weather, illustration);
    .tri(c, L, face_ids, color, a) fills faces of level L; .dots(c, xyz, color, r, a)
Charts
  Axes (aiglainer.kit), curve(c, ax, xs, ys, color, a, prog, w, dash, dots), hbar(c, x, y, w, vmax, v, label, colr, a, prog)
  pressure_axis(c, x, y0, y1, lo, hi, a, ticks) -> f(hPa) -> y        a vertical hPa scale (low = strong storm)
Cards and scenes
  card(c, x, y, w, h, title, body, colr, t, t0), question_cards(c, t, qs, ...), stamp(...)
  TitleCard, EndCard (TAKE, STATS)

Every helper animates from (t, t0) so narrated time-warps work. Numbers typed here cite the paper's table or figure.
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

PAPER_TITLE = 'Auditing Learned Dynamics in Weather Models'
AUTHORS = 'Skylar Gu  ·  Christina Last'
AFFIL = 'mila / mcgill  ·  haziel  ·  neurips 2026 workshop: interpretability for discovery'
CITE = 'Gu & Last.  Auditing Learned Dynamics in Weather Models.  arXiv:2611.25119v1, 2026.'
ARXIV = 'arxiv.org/abs/2611.25119'
CODE = 'github.com/Skylar-gu/causal-interp-climate'
HUD = 'audit  ·  an explainer'

ILLUS, OURS, READ, GUESS, EXACT = 'illustration', 'our arithmetic', 'our reading', 'our guess', 'computed exactly'
CONV, VORT, GC, CTRL, ERA5 = '#5aa9d0', '#3fc38f', '#9aa0a6', '#7d7690', 'ink'
CARD = '#f4f1ea'

STORMS = ['Ida', 'Michael', 'Haishen', 'Goni', 'Haiyan', 'Patricia', 'Wilma']
YEARS = dict(Ida=2021, Michael=2018, Haishen=2020, Goni=2020, Haiyan=2013, Patricia=2015, Wilma=2005)
ALPHAS = [1, 1.25, 1.5, 2, 2.5, 3]
# Table 1: minimum-MSLP error (hPa) against ERA5, rows alpha = 1, 1.25, 1.5, 2, 2.5, 3; columns STORMS
T1 = {'conv': [[8.87, 6.40, 4.87, 4.71, 1.81, 6.56, 11.37], [8.21, 6.05, 3.08, 4.45, 1.23, 6.54, 11.14],
               [7.43, 5.72, 2.37, 4.30, 1.67, 6.53, 10.71], [5.25, 4.67, 7.02, 3.73, 4.51, 6.50, 10.24],
               [2.59, 3.36, 12.88, 2.90, 7.54, 6.44, 9.69], [4.06, 1.62, 16.10, 1.98, 9.58, 6.51, 8.94]],
      'vort': [[8.89, 6.51, 4.59, 4.63, 1.79, 6.53, 11.19], [7.79, 5.90, 4.70, 4.35, 1.64, 6.22, 10.24],
               [6.68, 5.25, 4.51, 3.98, 1.55, 5.84, 9.33], [4.78, 4.25, 4.34, 3.40, 1.44, 5.12, 8.10],
               [3.52, 3.23, 3.95, 2.83, 1.39, 4.43, 7.08], [2.54, 2.50, 3.90, 2.40, 1.47, 3.81, 6.74]]}
# Table 3: leave-one-out (alpha and the bias correction fitted on the other six storms)
T3 = {'conv': [7.43, 5.72, 12.88, 3.73, 7.54, 6.50, 9.69], 'vort': [2.54, 2.50, 3.90, 2.40, 1.47, 3.81, 6.74],
      'bias': [3.96, 1.78, 2.70, 1.05, 1.98, 2.28, 7.25]}
T3_MED = dict(unmod=6.40, conv=7.43, vort=2.54, bias=2.28)
# Table 2: convection GROUP at a fixed alpha = 2, five Southern Hemisphere storms (unmodified, alpha = 2)
T2 = [('Marcus 2018', 9.13, 2.76), ('Veronica 2019', 4.80, 2.96), ('Fantala 2016', 5.95, 4.16),
      ('Harold 2020', 7.41, 7.06), ('Winston 2016', 8.79, 9.60)]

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
        note(c, f'{label}  ·  arXiv:2611.25119', x - pad, y + h + pad + 26, a * 0.9, 16)
    return w, h

# ---------------------------------------------------------------- labels and headers
def tag(c, s, x, y, a=1.0, align='left', size=16):
    colr = 'y' if s.startswith('our') else 'muted'
    note(c, s, x, y, a, size, colr, align)

def src(c, ref, x, y, a=1.0, align='left', size=16, extra=''):
    s = f'data: {ref}  ·  arXiv:2611.25119' + (f'  ·  {extra}' if extra else '')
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

def hbar(c, x, y, w_max, vmax, v, label, colr, a=1.0, prog=1.0, h=40, fmt='{:.2f}', fs=24, lab_w=300, unit=''):
    if a <= 0:
        return
    text(c, label, x + lab_w - 18, y + h * 0.7, fs, 500, 'ink', a, 'right')
    ww = max(2, w_max * clamp(v / vmax) * prog)
    rrect(c, x + lab_w, y, ww, h, 6, fill=colr, fa=0.85 * a)
    if prog > 0.6:
        text(c, fmt.format(v) + unit, x + lab_w + ww + 14, y + h * 0.72, fs, 600, colr, a * ramp(prog, 0.6, 0.4), kind='mono')

def pressure_axis(c, x, y0, y1, lo, hi, a=1.0, ticks=(), size=20, label='minimum pressure (hPa)'):
    """A vertical pressure scale from `hi` (top, weak) to `lo` (bottom, strong storm). Returns f(hPa) -> y."""
    f = lambda p: y0 + (hi - p) / (hi - lo) * (y1 - y0)
    if a > 0:
        line(c, x, y0, x, y1, 'muted', a, 1.6)
        for p in ticks:
            yy = f(p)
            line(c, x - 8, yy, x, yy, 'muted', a, 1.4)
            text(c, f'{p:,}', x - 14, yy + 7, size, 500, 'muted', a, 'right', kind='mono')
        note(c, label, x - 14, y0 - 24, a * 0.9, 16, 'muted', 'right')
    return f

# ---------------------------------------------------------------- the mesh (exact)
@functools.lru_cache(maxsize=8)
def icosphere(level):
    """Icosahedron refined `level` times (each triangle split into four, new vertices pushed to the sphere).
    Level 6 has 40,962 vertices: GraphCast's finest mesh (Lam et al. 2023)."""
    p = (1 + 5 ** 0.5) / 2
    v = [(-1, p, 0), (1, p, 0), (-1, -p, 0), (1, -p, 0), (0, -1, p), (0, 1, p), (0, -1, -p), (0, 1, -p),
         (p, 0, -1), (p, 0, 1), (-p, 0, -1), (-p, 0, 1)]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6),
         (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10),
         (8, 6, 7), (9, 8, 1)]
    verts = [np.array(x, float) / np.linalg.norm(x) for x in v]
    faces = f
    for _ in range(level):
        cache, nf = {}, []
        def mid(i, j):
            key = (min(i, j), max(i, j))
            if key not in cache:
                m = verts[i] + verts[j]
                verts.append(m / np.linalg.norm(m))
                cache[key] = len(verts) - 1
            return cache[key]
        for a, b, cc in faces:
            ab, bc, ca = mid(a, b), mid(b, cc), mid(cc, a)
            nf += [(a, ab, ca), (b, bc, ab), (cc, ca, bc), (ab, bc, ca)]
        faces = nf
    return np.array(verts), np.array(faces)

NODES = [10 * 4 ** L + 2 for L in range(7)]          # 12, 42, 162, 642, 2562, 10242, 40962

@functools.lru_cache(maxsize=8)
def mesh_edges(level):
    _, f = icosphere(level)
    e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]])
    e = np.sort(e, 1)
    return np.unique(e, axis=0)

def rot_z(xyz, deg):
    a = math.radians(deg)
    R = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    return xyz @ R.T

class Globe:
    """Orthographic globe; xyz on the unit sphere (z = north). View from longitude lon0, latitude lat0."""
    def __init__(self, cx, cy, r, lon0=-60.0, lat0=18.0):
        self.cx, self.cy, self.r = cx, cy, r
        l, p = math.radians(lon0), math.radians(lat0)
        east = np.array([-math.sin(l), math.cos(l), 0])
        north = np.array([-math.sin(p) * math.cos(l), -math.sin(p) * math.sin(l), math.cos(p)])
        view = np.array([math.cos(p) * math.cos(l), math.cos(p) * math.sin(l), math.sin(p)])
        self.M = np.stack([east, north, view])

    @staticmethod
    def lonlat(lon, lat):
        lon, lat = np.radians(np.asarray(lon, float)), np.radians(np.asarray(lat, float))
        return np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1)

    def proj(self, xyz):
        q = np.asarray(xyz) @ self.M.T
        return self.cx + self.r * q[..., 0], self.cy - self.r * q[..., 1], q[..., 2]

    def draw(self, c, a=1.0, grid=False):
        if a <= 0:
            return
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial((self.cx - self.r * 0.35, self.cy - self.r * 0.4), self.r * 1.5,
                                                   [col('#2a3352', a), col('#141827', a), col('#0c0e18', a)], [0, 0.6, 1]))
        c.drawCircle(self.cx, self.cy, self.r, p)
        circle(c, self.cx, self.cy, self.r, stroke='faint', sw=2, a=a)
        c.drawCircle(self.cx, self.cy, self.r * 1.04, paint('g', a * 0.10, stroke=6, blur=10))

    def mesh(self, c, level, color='pencil', a=1.0, w=1.0, prog=1.0, rot=0.0, back=0.0):
        """Edges of the level-L mesh on the front of the globe (prog reveals them in index order)."""
        if a <= 0 or prog <= 0:
            return
        v, _ = icosphere(level)
        v = rot_z(v, rot) if rot else v
        e = mesh_edges(level)
        X, Y, Z = self.proj(v)
        n = int(len(e) * prog)
        e = e[:n]
        zz = (Z[e[:, 0]] + Z[e[:, 1]]) / 2
        path = skia.Path()
        for (i, j), z in zip(e, zz):
            if z > 0.02:
                path.moveTo(X[i], Y[i]); path.lineTo(X[j], Y[j])
        c.drawPath(path, paint(color, a, stroke=w))
        if back > 0:
            pb = skia.Path()
            for (i, j), z in zip(e, zz):
                if z <= 0.02:
                    pb.moveTo(X[i], Y[i]); pb.lineTo(X[j], Y[j])
            c.drawPath(pb, paint(color, a * back, stroke=w * 0.7))

    def tri(self, c, level, face_ids, color='y', a=1.0, rot=0.0, fa=0.55):
        """Fill faces of the level-L mesh (front side only)."""
        if a <= 0:
            return
        v, f = icosphere(level)
        v = rot_z(v, rot) if rot else v
        X, Y, Z = self.proj(v)
        path = skia.Path()
        for fi in face_ids:
            i, j, k = f[fi]
            if Z[i] > 0 and Z[j] > 0 and Z[k] > 0:
                path.moveTo(X[i], Y[i]); path.lineTo(X[j], Y[j]); path.lineTo(X[k], Y[k]); path.close()
        c.drawPath(path, paint(color, a * fa))
        c.drawPath(path, paint(color, a, stroke=2))

    def dots(self, c, xyz, color='ink', r=3.0, a=1.0, glow=0):
        if a <= 0:
            return
        X, Y, Z = self.proj(xyz)
        pnt = paint(color, a)
        gp = paint(color, a * 0.5, blur=glow) if glow else None
        for x, y, z in zip(np.atleast_1d(X), np.atleast_1d(Y), np.atleast_1d(Z)):
            if z > 0.02:
                rr = r * (0.55 + 0.45 * z)
                if gp is not None:
                    c.drawCircle(x, y, rr * 1.8, gp)
                c.drawCircle(x, y, rr, pnt)

    def blob(self, c, lon, lat, rad_deg, color='c', a=1.0, rot=0.0):
        """A soft patch centred at (lon + rot, lat): a weather system (illustration)."""
        if a <= 0:
            return
        X, Y, Z = self.proj(self.lonlat(lon + rot, lat))
        if Z <= 0.05:
            return
        rr = self.r * math.radians(rad_deg) * (0.5 + 0.5 * float(Z))
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial((float(X), float(Y)), max(rr, 1), [col(color, a * 0.85), col(color, 0)], [0, 1]))
        c.drawCircle(float(X), float(Y), rr, p)

# ---------------------------------------------------------------- title and end cards
class TitleCard(Scene):
    """TITLE ('*word*' amber italic), SUBTITLE, AUTHORS, AFFIL, KICKER; the level-3 mesh turning slowly on the right
    (computed exactly). Animation done by ~3.5 s."""
    dur = 9.0
    fade_in = 0.2
    cues = [(0.0, 'impact')]
    TITLE = 'Dials Inside a *Weather* Machine'
    SUBTITLE = 'Auditing Learned Dynamics in Weather Models'
    KICKER = 'an explainer of arXiv:2611.25119'
    TITLE_SIZE = 112

    def draw(self, c, t):
        x0 = MX + 40
        g = Globe(1500, 470, 300, -40 + 6 * t, 20)
        k0 = ramp(t, 0.0, 1.2)
        g.draw(c, 0.8 * k0)
        g.mesh(c, 3, 'pencil', 0.45 * k0, 1.0, prog=ramp(t, 0.0, 2.5, e_io))
        kicker(c, self.KICKER, x0, 330, ramp(t, 0.2, 0.8), 'muted', 18)
        k = ramp(t, 0.1, 1.0, e_expo)
        parts = self.TITLE.split('*')
        size = self.TITLE_SIZE
        tot = sum(text_width(p_, size, 400, 'italic') if i % 2 else text_width(p_, size, 700, tracking=-0.01)
                  for i, p_ in enumerate(parts) if p_)
        size = size * min(1.0, 1080 / max(tot, 1))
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
        text(c, self.SUBTITLE, x0, 600, 36, 400, 'ink', ramp(t, 1.2, 0.7), kind='italic')
        text(c, AUTHORS, x0, 690, 28, 500, 'ink', ramp(t, 2.0, 0.8))
        kicker(c, AFFIL, x0, 740, ramp(t, 2.6, 0.8), 'muted', 17)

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
            text(c, CITE, MX, 745, 24, 600, 'ink')
            text(c, ARXIV + '   ·   code: ' + CODE, MX, 790, 22, 500, 'g', 1, kind='mono')
            if self.NEXT:
                kicker(c, self.NEXT, MX, 850, 1, 'muted', 17)

# Fig. 4's scored window (grey band, read from the vector figure): intensification window in hours from initialization
WINDOWS = dict(Ida=(6, 96), Michael=(6, 84), Haishen=(6, 66), Goni=(6, 66), Haiyan=(6, 54), Patricia=(6, 84), Wilma=(6, 90))
# Fig. 5 footprint crops in data/figs/fig5.png (fractions of the image), titles included
FIG5 = {'2954': (0.13, 0.052, 0.405, 0.170), '2075': (0.13, 0.186, 0.405, 0.301), '407': (0.13, 0.317, 0.405, 0.429),
        '2585': (0.13, 0.448, 0.405, 0.559), '2989': (0.13, 0.578, 0.405, 0.690), '3535': (0.13, 0.710, 0.405, 0.820)}
