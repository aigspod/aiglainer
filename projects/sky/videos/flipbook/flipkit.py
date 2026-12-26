"""The flipbook that `flipbook` is drawn in: every scene is a sheet of paper, redrawn ten times a second, and beats turn the page. `Flip` scenes write `page(c, t)`
instead of `draw`. The scores are measured (globe/data/paper.json, Fig. 6); the maps on the AI's pages are our stand-ins for pictures made of numbers."""
from skykit import *

FPS_ = 10                                                       # drawings a second
SHEET = (70, 92, 1780, 926)
STAGE = ((1, 6, 0), (7, 16, 6), (17, 32, 12), (33, 42, 6), (43, 48, 0))      # Aurora's chapters: first step, last step, how coarse we draw it (degrees)


def steps(who):
    return np.array(paper()['steps'][who]) * 100


def beside(who):
    """Each page against the one before it: [page 2 vs 1, page 3 vs 2, ...]."""
    s = steps(who); return np.array([s[i + 1][i] for i in range(len(s) - 1)])


class Flip(Scene):
    turns = ()                                                  # authored times at which a page is turned
    rough = 1.0

    def page(self, c, t):
        raise NotImplementedError

    def draw(self, c, t):
        x, y, w, h = SHEET; q = math.floor(t * FPS_) / FPS_; r = np.random.default_rng(int(q * FPS_) + 5)
        for k in range(7, 0, -1):                               # the rest of the book
            rrect(c, x + 3.2 * k, y + 3.4 * k, w, h, 5, fill='#efe3c6' if k % 2 else '#d8c8a2'); rrect(c, x + 3.2 * k, y + 3.4 * k, w, h, 5, stroke='#8f7d58', sw=1.2, a=.8)
        c.save(); c.translate(*(r.uniform(-1.6, 1.6, 2) * self.rough)); c.rotate(float(r.uniform(-.06, .06)) * self.rough, 960, 540)
        self.sheet(c, q)
        for tf in self.turns:
            u = (t - tf) / .42
            if 0 < u < 1:                                       # the old page peels away to the left, with its drawing on it
                u = e_io(u); X = lerp(x + w + 60, x - 140, u); p = skia.Path(); p.moveTo(x - 6, y - 6); p.lineTo(X, y - 6 - 34 * math.sin(math.pi * u)); p.quadTo(X + 90 * math.sin(math.pi * u), y + h * .55, X - 70 * math.sin(math.pi * u), y + h + 6); p.lineTo(x - 6, y + h + 6); p.close()
                c.save(); c.clipPath(p, True); self.sheet(c, tf - .06); c.restore()
                e = skia.Path(); e.moveTo(X, y - 6 - 34 * math.sin(math.pi * u)); e.quadTo(X + 90 * math.sin(math.pi * u), y + h * .55, X - 70 * math.sin(math.pi * u), y + h + 6)
                c.drawPath(e, paint('shadow', .28, stroke=34, blur=12)); c.drawPath(e, paint('#fffdf4', 1, stroke=13)); c.drawPath(e, paint(INK, .9, stroke=3.5))
        c.restore()

    def sheet(self, c, t):
        x, y, w, h = SHEET; rrect(c, x, y, w, h, 5, fill='#fdf7e6'); 
        for k in range(1, 18):
            line(c, x + 4, y + 52 * k, x + w - 4, y + 52 * k, '#9fb4c4', .13, 2)
        line(c, x + 24, y + 4, x + 24, y + h - 4, '#c0392b', .2, 2.5); rrect(c, x, y, w, h, 5, stroke=INK, sw=4)
        for k in (.22, .5, .78):                                # staples
            line(c, x + 11, y + h * k - 17, x + 11, y + h * k + 17, '#7b858c', 1, 6)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h)); self.page(c, t); c.restore()


def ptag(c, s, a=1.0):
    tag(c, s, y=992, a=a, size=21)


def edited(c, x, y, w, t, step, a=1.0, who='GCstd', seed=905):
    """GraphCast's page `step` (from 1): one map, whose coloring drifts away from page 1 by as much as the score does."""
    v = steps(who)[step - 1][0] / 100; h = flat(c, x, y, w, t, ramp='A', a=a, seed=seed); flat(c, x, y, w, t, ramp='terra', a=a * (1 - v), seed=seed); return h


def redrawn(c, x, y, w, t, step, a=1.0, seed=905):
    """Aurora's page `step` (1 to 48; 49 is the final page): the map, finer or coarser, with a coloring for each chapter. The final page is half page 6: in every place, half the numbers are the copy, so the two colorings run in strips."""
    if step >= 49:
        h = flat(c, x, y, w, t, ramp='blue', a=a, seed=seed); p = skia.Path(); n = 16; [p.addRect(skia.Rect.MakeXYWH(x + w * i / n, y, w / n, h)) for i in range(1, n, 2)]; c.save(); c.clipPath(p, True); flat(c, x, y, w, t, ramp='B', a=a, seed=seed); c.restore(); return h
    k, (_, _, cell) = next((i, s) for i, s in enumerate(STAGE) if s[0] <= step <= s[1])
    return flat(c, x, y, w, t, ramp=('B', 'odd2', 'odd1', 'terra', 'blue')[k], a=a, cell=cell, seed=seed, coast=1 if cell < 12 else .5)


def columns(c, x, y, w, h, vals, t, prog=1.0, a=1.0, colour='#2f6690', hot=(), hotc='#c0392b', first=1, ticks=(), nums=(), base=True, r=None, size=46, line_=False, lab=28):
    """Scores 0 to 100, one column a page, drawn up to `prog`. hot: pages in hotc. nums: pages that get their score written over them."""
    n = len(vals); g = w / n; X = lambda i: x + g * (i + .5)
    if base:
        ink(c, [(x - 6, y + h), (x + w + 6, y + h)], t, 5, a=a, seed=3, step=70)
        for q in (0, 50, 100):
            line(c, x - 14, y + h * (1 - q / 100), x - 4, y + h * (1 - q / 100), INK, .7 * a, 3); text(c, str(q), x - 22, y + h * (1 - q / 100) + 9, 26, 500, 'muted', a, 'right')
        line(c, x, y, x + w, y, INK, .18 * a, 2.5, dash=[8, 9])
    for i, v in enumerate(vals):
        k = clamp(prog * n - i)
        if k <= 0:
            break
        p = i + first; cc = hotc if p in hot else colour; hh = max(3, h * v / 100 * k)
        rrect(c, X(i) - g * .36, y + h - hh, g * .72, hh, 2, fill=cc, fa=(.75 if p in hot else .5) * a, a=a); line(c, X(i) - g * .36, y + h - hh, X(i) + g * .36, y + h - hh, cc, a, 5)
        if p in nums:
            tx = min(X(i), x + w - size * .45); rrect(c, tx - size * .56, y + h - hh - 16 - size * .8, size * 1.12, size * .92, 6, fill='#fdf7e6', fa=.86 * k, a=a)
            text(c, str(int(round(v))), tx, y + h - hh - 16, size, 700, cc, a * k, 'center')
    for p in ticks:
        text(c, str(p) if p < 49 else 'last', X(p - first), y + h + 36, lab, 500, 'muted', a, 'center')
    return X


def stairs(c, x, y, w, t, prog=1.0, a=1.0, names=True, drop=120):
    """Aurora's five chapters as five shelves, lower where its map is coarser. Returns [(x0, x1, y)] for each."""
    tot = 48; out = []; gx = 26; W_ = w - 4 * gx; X = x; lev = (0, 1, 2, 1, 0)
    for i, (p, q, cell) in enumerate(STAGE):
        ww = W_ * (q - p + 1) / tot; yy = y + drop * lev[i]; k = a * ramp(prog * 5, i, .8); out.append((X, X + ww, yy))
        ink(c, [(X, yy), (X + ww, yy)], t, 9, DARK['Aurora'], k, 20 + i, prog=k); n = q - p + 1
        for j in range(n):
            box(c, X + ww * j / n + 2, yy - 44, ww / n - 4, 38, t, w=2.6, fill=RAMPS[('B', 'odd2', 'odd1', 'terra', 'blue')[i]][3], a=k, seed=30 + j, amp=.6)
        if names:
            text(c, f'{p} to {q}', X + ww / 2, yy + 36, 27, 600, 'muted', k, 'center')
        X += ww + gx
    return out
