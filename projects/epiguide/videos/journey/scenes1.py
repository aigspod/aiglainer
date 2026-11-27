"""Scenes 1: the lazy option, the picture from before, five shelves, the librarian (Su et al., arXiv:2608.11746v2).
Facts and accuracy rules: projects/epiguide/AGENTS.md. Every drawing carries a label: data source, 'illustration' or
ours."""
import math
import numpy as np
from guidekit import *

# ======================================================================= COLD OPEN
class ColdOpen(Scene):
    """The uncopyrighted Pile as a share bar (PileCC 41 %, Sec. 3.3), then Fig. 3: ADO vs only PileCC (bar labels)."""
    dur = 26.0
    chapter = 0
    cues = [(0.4, 'whoosh'), (7.0, 'pop'), (12.0, 'pop'), (18.0, 'chime')]

    def draw(self, c, t):
        kicker(c, 'the pile  ·  text sorted into shelves', MX + 40, 190, ramp(t, 0.2, 0.8), 'muted', 20)
        text(c, 'Which shelf should it read next?', MX + 40, 268, 60, 700, 'ink', ramp(t, 0.3, 0.9))
        # share bar
        x0, x1, y = MX + 40, W - MX - 40, 360
        k = ramp(t, 0.8, 1.2, e_io)
        wd = (x1 - x0) * k
        web = (x1 - x0) * 0.41
        hl = ramp(t, 7.0, 0.8)
        if k > 0:
            rrect(c, x0, y, min(wd, web), 64, 6, fill=WEB, fa=0.55 + 0.4 * hl)
            if wd > web:
                n = 16
                seg = (x1 - x0 - web) / n
                for i in range(n):
                    xx = x0 + web + i * seg
                    if xx > x0 + wd:
                        break
                    rrect(c, xx + 2, y, min(seg - 4, x0 + wd - xx), 64, 4, fill=['f', 'v', 'c', 'x'][i % 4], fa=0.35)
        if hl > 0:
            text(c, '41%', x0 + 24, y + 46, 34, 700, 'bg0', hl, kind='mono')
            text(c, 'ordinary web pages (Pile-CC)', x0, y + 110, 26, 600, WEB, hl)
            text(c, '16 other shelves: Wikipedia, GitHub, arXiv, PubMed, ...', x0 + web + 20, y + 110, 22, 500, 'muted', hl)
        note(c, 'shares: the uncopyrighted Pile, Sec. 3.3  ·  other shelves drawn equal (illustration)', x0, y + 150,
             ramp(t, 7.5, 0.8) * 0.9, 16)
        # the duel
        kd = ramp(t, 12.0, 0.9, e_expo)
        if kd > 0:
            bx, by = MX + 40, 900
            with layer(c, kd):
                text(c, 'a clever selector', bx + 0, 640, 30, 600, ADOC)
                text(c, 'ADO', bx + 0, 680, 22, 500, 'muted', 1, kind='mono')
                text(c, 'the lazy option', bx + 470, 640, 30, 600, WEB)
                text(c, 'read only the web shelf', bx + 470, 680, 22, 500, 'muted', 1, kind='mono')
            pr = ramp(t, 18.0, 1.2, e_io)
            sc = 380
            for i, (v, colr, x) in enumerate([(FIG3_AVG[0], ADOC, bx + 60), (FIG3_AVG[1], WEB, bx + 530)]):
                vbar(c, x, by, 150, v * sc, colr, kd, pr, val=v, fmt='{:.2f}', fs=30)
            line(c, bx, by, bx + 860, by, 'muted', kd, 1.6)
            note(c, 'average accuracy, 7 tasks, 124M models', bx, by + 36, kd * 0.9, 16)
            # per-task mini bars
            ax0 = 1130
            for j, (name, a_, p_) in enumerate(FIG3):
                xx = ax0 + j * 92
                vbar(c, xx, by, 34, a_ * 300, ADOC, kd, pr)
                vbar(c, xx + 38, by, 34, p_ * 300, WEB, kd, pr)
                text(c, name, xx + 36, by + 32, 18, 500, 'muted', kd, 'center')
            src(c, 'Fig. 3 bar labels', ax0, by + 70, kd)
        ks = ramp(t, 19.0, 0.9, e_expo)
        stamp(c, 'matched it, a hair ahead', 1450, 600, 'y', ks, ks, rot=-4, size=30)

class Title(TitleCard):
    dur = 13.0

# ======================================================================= LAST TIME
class Area(Scene):
    """Fig. 1a in our own drawing: trivial / structured / noise loss curves and the area above each floor (illustration)."""
    dur = 22.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (6.5, 'pop'), (9.5, 'pop'), (14.0, 'chime')]

    def draw(self, c, t):
        hdr(self, c, t, '01', 'the picture', 'The area above the *floor*')
        y, w, h = 380, 470, 300
        xs = [MX + 30, MX + 30 + 560, MX + 30 + 1120]
        loss_area(c, xs[0], y, w, h, 'trivial', t, 6.5, 1.2, ramp(t, 6.3, 0.5), label='trivial')
        loss_area(c, xs[2], y, w, h, 'noise', t, 9.5, 1.2, ramp(t, 9.3, 0.5), label='noise')
        km = ramp(t, 0.4, 0.6)
        # the middle curve is drawn first, its area fills at 14 s
        u = np.linspace(0, 1, 200)
        v = LOSS_SHAPES['structured'](u)
        pts = np.stack([xs[1] + u * w, y + h - v * h], 1)
        if km > 0:
            ka = ramp(t, 14.0, 1.2)
            fin = pts[-1, 1]
            if ka > 0:
                path = skia.Path(); path.moveTo(pts[0, 0], fin)
                for px, py in pts:
                    path.lineTo(px, py)
                path.lineTo(pts[-1, 0], fin); path.close()
                c.drawPath(path, paint('y', ka * 0.4))
                line(c, xs[1], fin, xs[1] + w, fin, 'muted', ka * 0.8, 1.6, dash=[8, 7])
            line(c, xs[1], y + h, xs[1] + w, y + h, 'muted', km * 0.7, 1.6)
            line(c, xs[1], y, xs[1], y + h, 'muted', km * 0.7, 1.6)
            draw_poly(c, pts, 'ink', km, 3.5, prog=ramp(t, 0.6, 2.0, e_io))
            text(c, 'structured', xs[1] + w / 2, y + h + 44, 24, 600, 'y' if ka > 0.5 else 'ink', km, 'center')
            note(c, 'loss', xs[1] - 10, y - 14, km * 0.9, 16)
            note(c, 'training →', xs[1] + w - 110, y + h + 80, km * 0.7, 16)
        k2 = ramp(t, 15.5, 0.8)
        if k2 > 0:
            rich(c, 'Big area: {y:structure the model had to learn}. A practical estimate of {y:epiplexity}.',
                 W / 2, 870, 34, 1500, t, 15.5, 0.03, 0.5, 1, 'center')
        tag(c, ILLUS + ' of Fig. 1a (the prequential estimate, Eq. 1)', MX + 30, 990, ramp(t, 1.0, 0.8))

class Bet(Scene):
    """The bet (Finzi et al.), ADO happened to pick high-epiplexity data; but the floor is known only at the end;
    therefore stand-ins used twice: choosing (librarian) and writing (writer)."""
    dur = 24.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (0.8, 'pop'), (9.0, 'pop'), (15.0, 'chime')]

    def draw(self, c, t):
        hdr(self, c, t, '02', 'the bet', 'Aim at structure, *on purpose*')
        card(c, MX, 330, 760, 300, 'the bet (an earlier paper)',
             'More structure in the data should help a model on {y:tasks it never trained for}. Largely untested. '
             'And one selector, {g:ADO}, happened to pick higher-epiplexity data.', 'y', t, 0.8, size=29)
        # the catch: the floor is known only at the end
        k = ramp(t, 9.0, 0.8)
        x, y, w, h = 1040, 340, 720, 280
        if k > 0:
            u = np.linspace(0, 1, 200)
            v = LOSS_SHAPES['structured'](u)
            now = ramp(t, 9.2, 4.0, e_io)
            n = max(2, int(200 * now))
            pts = np.stack([x + u * w, y + h - v * h * 0.9], 1)
            with layer(c, k):
                line(c, x, y + h, x + w, y + h, 'muted', 1, 1.6)
                line(c, x, y, x, y + h, 'muted', 1, 1.6)
                draw_poly(c, pts[:n], 'ink', 1, 3.5)
                fin = pts[-1, 1]
                if now < 0.98:
                    text(c, 'floor = ?', x + w - 10, fin - 16, 24, 600, 'c', 1, 'right', kind='mono')
                else:
                    line(c, x, fin, x + w, fin, 'muted', 1, 1.6, dash=[8, 7])
                    text(c, 'known only at the end', x + w - 10, fin - 16, 22, 600, 'muted', 1, 'right', kind='mono')
                tag(c, ILLUS, x, y + h + 34, 1)
        k3 = ramp(t, 15.0, 0.9, e_expo)
        if k3 > 0:
            with layer(c, k3):
                text(c, 'so: a stand-in that works during training (the current loss for the final floor), used twice',
                     MX, 720, 28, 500, 'ink')
            for i, (lab, sub, colr) in enumerate([('choose', 'among shelves: the librarian (EpiSelect)', ADOC),
                                                  ('write', 'new text for a student: the writer (EpiGen)', EPI)]):
                kk = ramp(t, 16.0 + 1.2 * i, 0.8, e_expo)
                if kk <= 0:
                    continue
                xx = MX + i * 840
                with layer(c, kk):
                    panel(c, xx, 770, 800, 140, stroke=colr)
                    text(c, lab, xx + 30, 840, 46, 400, colr, 1, kind='italic')
                    text(c, sub, xx + 210, 840, 26, 500, 'ink')
                    text(c, 'a stand-in: no proof it tracks epiplexity' if i == 0 else 'rewarded by a stand-in, via REINFORCE',
                         xx + 210, 880, 19, 500, 'muted', 1, kind='mono')

# ======================================================================= FIVE SHELVES
class Shelves(Scene):
    """Fig. 2 left redrawn (vector data), then Fig. 7's points for the same models (our check: r 0.91 vs 0.88);
    'web text looks like the exam' (our reading)."""
    dur = 34.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (0.8, 'pop'), (8.0, 'pop'), (16.0, 'pop'), (25.0, 'chime')]
    NAMES = ['ArXiv', 'GitHub', 'PubMed', 'Wikipedia', 'PileCC']
    COL = dict(ArXiv='x', GitHub='c', PubMed='f', Wikipedia='v', PileCC=WEB)

    def draw(self, c, t):
        hdr(self, c, t, '03', 'five shelves', 'Does more structure *transfer*?')
        f2, f7 = tdata('fig2.json')['left'], tdata('fig7.json')['epiplexity']
        ax = Axes(MX + 80, 330, 960, 560, (700, 1500), (0.32, 0.49))
        ka = ramp(t, 0.6, 0.8)
        ax.draw(c, ka, [800, 1000, 1200, 1400], [0.35, 0.40, 0.45], fmt='{:.2f}', xfmt='{:g}')
        note(c, 'epiplexity (estimate)', ax.x + ax.w - 220, ax.y + ax.h + 70, ka * 0.9, 17)
        note(c, 'accuracy, 7 tasks', ax.x - 60, ax.y - 22, ka * 0.9, 17)
        for i, n in enumerate(self.NAMES):
            k = ramp(t, 1.0 + 0.5 * i, 0.6, e_back)
            if k <= 0:
                continue
            X, Y = ax.px(*f2[n])
            ghost = 1 - 0.55 * ramp(t, 16.0, 0.8)
            circle(c, float(X), float(Y), 12 * k, fill=self.COL[n], a=ghost)
            text(c, n, float(X) + 18, float(Y) - 14, 22, 600, self.COL[n], k * ghost)
        kr = ramp(t, 8.0, 0.8)
        if kr > 0:
            text(c, 'r = 0.88', 1180, 400, 46, 700, 'ink', kr, kind='mono')
            text(c, 'five points: "suggestive rather than conclusive" (App. A)', 1180, 446, 21, 500, 'muted', kr)
        k7 = ramp(t, 16.0, 1.0, e_io)
        if k7 > 0:
            for n in self.NAMES:
                X2, Y2 = ax.px(*f2[n])
                X7, Y7 = ax.px(*f7[n])
                arrow(c, float(X2), float(Y2), float(X7), float(Y7), self.COL[n], 0.8 * k7, 2, head=10, prog=k7)
                circle(c, float(X7), float(Y7), 12, stroke=self.COL[n], sw=3, a=k7)
            with layer(c, ramp(t, 17.0, 0.8)):
                text(c, 'the same five models, plotted twice', 1180, 540, 26, 600, 'ink')
                text(c, 'Fig. 2 (filled)    r ≈ 0.91', 1180, 590, 24, 500, 'muted', 1, kind='mono')
                text(c, 'Fig. 7 (rings)     r = 0.88', 1180, 630, 24, 500, 'ink', 1, kind='mono')
                tag(c, CHECK + ': r from the plotted points', 1180, 666, 1)
                text(c, 'different runs or seeds? the paper doesn’t say', 1180, 700, 20, 500, 'muted', 1, kind='italic')
        card(c, 1170, 750, 640, 230, 'or: looks like the exam?',
             'The top shelf is {g:web text}; most test questions are ordinary English.', 'y', t, 25.0, size=27, title_size=30)
        if t > 25.0:
            tag(c, READ, 1200, 1010, ramp(t, 25.5, 0.6))
        src(c, 'Fig. 2 left and Fig. 7 (vector points)', ax.x, 1010, ka)

# ======================================================================= THE LIBRARIAN
class Librarian(Scene):
    """EpiSelect: per-shelf forecast curves (Eq. 3, illustration), a fitted help-only links grid, a score per shelf,
    softmax, sample."""
    dur = 27.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (6.5, 'pop'), (13.0, 'pop'), (19.5, 'chime')]
    N = 6

    def draw(self, c, t):
        hdr(self, c, t, '04', 'the librarian', 'Choosing the next *shelf*')
        heights = [150, 120, 170, 100, 140, 130]
        cols = ['g', 'f', 'v', 'c', 'x', 'r']
        shelf(c, MX + 40, 520, 600, self.N, ramp(t, 0.5, 0.6), t, 0.5, heights=heights, colors=cols,
              pick=(3 if t > 21.5 else None))
        tag(c, ILLUS, MX + 40, 570, ramp(t, 1.0, 0.6))
        # forecasts
        k = ramp(t, 6.5, 0.8)
        if k > 0:
            for i in range(3):
                x, y, w, h = MX + 760 + i * 330, 330, 280, 200
                u = np.linspace(0, 1, 120)
                a_ = [0.9, 0.5, 1.4][i]
                v = 0.25 + 0.7 * (1 + 10 * u) ** -a_
                pts = np.stack([x + u * w, y + h - v * h], 1)
                seen = 60
                kk = ramp(t, 6.8 + 0.4 * i, 0.8)
                with layer(c, kk):
                    line(c, x, y + h, x + w, y + h, 'muted', 1, 1.4)
                    line(c, x, y, x, y + h, 'muted', 1, 1.4)
                    rng = np.random.default_rng(i)
                    noisy = pts[:seen] + np.stack([np.zeros(seen), rng.normal(0, 4, seen)], 1)
                    draw_poly(c, noisy, cols[i], 0.7, 2)
                    draw_poly(c, pts, 'ink', 0.9, 2.5, dash=[8, 6], prog=ramp(t, 7.2 + 0.4 * i, 1.2))
                    note(c, f'shelf {i + 1}', x, y + h + 28, 0.9, 16)
            tex(c, 'law', MX + 1240, 625, 34, ramp(t, 8.0, 0.8))
            note(c, 'Eq. 3: a scaling-law forecast per shelf, refit every 1,000 steps', MX + 760, 695, ramp(t, 8.5, 0.8) * 0.9, 16)
        # links grid
        kg = ramp(t, 13.0, 0.8)
        if kg > 0:
            gx, gy, gs = MX + 40, 640, 300
            n = self.N
            cs = gs / n
            vals = np.eye(n) * 0.6
            for (i, j) in [(0, 3), (2, 5), (4, 1), (5, 2)]:
                vals[i, j] = 0.25
            with layer(c, kg):
                for i in range(n):
                    for j in range(n):
                        rrect(c, gx + j * cs + 2, gy + i * cs + 2, cs - 4, cs - 4, 4, fill='y', fa=0.08 + vals[i, j])
                text(c, 'how much shelf (column) helps shelf (row)', gx + gs + 30, gy + 150, 24, 600, 'ink')
                text(c, 'a fitted guess, γ  ·  help only, never harm', gx + gs + 30, gy + 190, 21, 500, 'muted', 1, kind='mono')
                tag(c, ILLUS + ' (values made up)', gx + gs + 30, gy + 226, 1)
        # score and sample
        ks = ramp(t, 19.5, 0.8)
        if ks > 0:
            sx, sy = MX + 980, 830
            scores = [0.5, 0.35, 0.6, 0.85, 0.45, 0.4]
            with layer(c, ks):
                text(c, 'score each shelf: how much would the area grow?', sx, sy - 60, 24, 600, 'ink')
                for i, s in enumerate(scores):
                    vbar(c, sx + i * 70, sy + 120, 44, s * 120, cols[i], 1, ramp(t, 19.8 + 0.1 * i, 0.8))
                text(c, '→ softmax → sample', sx + 440, sy + 70, 20, 500, 'muted', 1, kind='mono')
                tag(c, ILLUS, sx, sy + 160, 1)

class Sliver(Scene):
    """App. C in our words: the current-loss floor drops, adding a sliver under every page read; gain ≈ n · (−dL/dn).
    Then ADO's score vs EpiSelect's with no links (our arithmetic) and 'several changes at once'."""
    dur = 32.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (8.0, 'pop'), (16.0, 'pop'), (26.0, 'chime')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'the score', 'One more page, a *sliver* everywhere')
        x, y, w, h = MX + 40, 330, 1000, 400
        ka = ramp(t, 0.5, 0.8)
        u = np.linspace(0, 1, 240)
        v = 0.2 + 0.8 * (1 + 12 * u) ** -0.9
        pts = np.stack([x + u * w, y + h - v * h], 1)
        floor0 = pts[-1, 1]
        drop = 34 * ramp(t, 8.0, 1.6, e_io)
        floor1 = floor0 + drop
        if ka > 0:
            path = skia.Path(); path.moveTo(pts[0, 0], floor0)
            for px, py in pts:
                path.lineTo(px, py)
            path.lineTo(pts[-1, 0], floor0); path.close()
            c.drawPath(path, paint('y', ka * 0.28))
            if drop > 0.5:
                c.drawRect(skia.Rect.MakeLTRB(x, floor0, x + w, floor1), paint('y', 0.75 * ramp(t, 8.2, 0.6)))
            line(c, x, y + h, x + w + 60, y + h, 'muted', ka, 1.6)
            line(c, x, y, x, y + h, 'muted', ka, 1.6)
            draw_poly(c, pts, 'ink', ka, 3.5, prog=ramp(t, 0.6, 1.6, e_io))
            line(c, x, floor1, x + w + 40, floor1, 'c', ka, 2, dash=[8, 7])
            text(c, 'current loss: the stand-in floor', x + w + 50, floor1 + 7, 20, 600, 'c', ka, kind='mono')
            note(c, 'pages read so far', x + w - 170, y + h + 36, ka * 0.9, 17)
            note(c, 'loss', x - 10, y - 14, ka * 0.9, 17)
            if drop > 0.5:
                text(c, '+ one page', x + w + 50, floor1 + 40, 20, 600, 'y', ramp(t, 8.5, 0.6), kind='mono')
        kg = ramp(t, 11.5, 0.8)
        if kg > 0:
            tex(c, 'gain', x + 1330, 420, 40, kg)
            rich(c, 'gain ≈ {y:pages read} × how fast the loss is falling', x + 1110, 520, 26, 620, t, 12.0, 0.03, 0.5)
            tag(c, READ + ' of App. C', x + 1110, 560, kg)
        tag(c, ILLUS, x, y + h + 70, ka)
        # ADO vs EpiSelect
        kc = ramp(t, 16.0, 0.9, e_expo)
        if kc > 0:
            bx, by = MX, 905
            with layer(c, kc):
                panel(c, bx, by - 70, 800, 150, stroke=ADOC)
                text(c, 'ADO', bx + 30, by - 20, 26, 600, ADOC)
                text(c, 'loss drop per new page', bx + 30, by + 20, 21, 500, 'muted', 1, kind='mono')
                tex(c, 'ado', bx + 560, by, 34, 1)
                panel(c, bx + 860, by - 70, 820, 150, stroke=EPI)
                text(c, 'EpiSelect', bx + 890, by - 20, 26, 600, EPI)
                text(c, 'no 1/n penalty, plus links', bx + 890, by + 20, 21, 500, 'muted', 1, kind='mono')
                tex(c, 'epi', bx + 1440, by, 34, 1)
                tag(c, OURS + ': Eq. 4 with no links vs Eq. 8 without its extra weighting terms', bx + 880, by - 90, 1)
        ks = ramp(t, 26.0, 0.8, e_expo)
        stamp(c, 'several changes, none tested alone', 1480, 300, 'c', ks, ks, rot=-4, size=26)
