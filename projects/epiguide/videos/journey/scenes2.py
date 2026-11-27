"""Scenes 2: a fairer library, the half point, the map, the writer, the gains, what lands (Su et al.,
arXiv:2608.11746v2). Facts and accuracy rules: projects/epiguide/AGENTS.md."""
import math
import numpy as np
from guidekit import *

# ======================================================================= A FAIRER LIBRARY
class PileProblem(Scene):
    """Sec. 3.3: on the uncopyrighted Pile, selectors' scores were similar and predictable from their PileCC share;
    one shelf alone matched the leading selector, so the Pile can't rank selectors."""
    dur = 17.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (8.0, 'stamp')]

    def draw(self, c, t):
        hdr(self, c, t, '06', 'a benchmark problem', 'When one shelf is *enough*')
        k = ramp(t, 0.6, 0.8)
        if k > 0:
            # a scatter sketch: score vs share of web pages read (illustration of Sec. 3.3's statement)
            ax = Axes(MX + 80, 360, 760, 460, (0, 1), (0, 1))
            ax.draw(c, k, [], [], grid=False)
            note(c, 'share of pages from the web shelf →', ax.x + ax.w - 400, ax.y + ax.h + 40, k * 0.9, 17)
            note(c, 'score', ax.x - 10, ax.y - 16, k * 0.9, 17)
            rng = np.random.default_rng(3)
            for i, s in enumerate([0.2, 0.32, 0.41, 0.5, 0.62, 0.75]):
                kk = ramp(t, 1.0 + 0.3 * i, 0.5, e_back)
                X, Y = ax.px(s, 0.25 + 0.6 * s + rng.normal(0, 0.02))
                circle(c, float(X), float(Y), 12 * kk, fill=['g', 'f', 'v', ADOC, 'x', 'r'][i], a=kk)
            draw_poly(c, ax.pts([0.1, 0.9], [0.31, 0.79]), 'muted', ramp(t, 3.0, 0.8) * 0.7, 2, dash=[8, 7])
            tag(c, ILLUS + ' of Sec. 3.3: scores "could be predicted by how each method selected from PileCC"',
                ax.x, ax.y + ax.h + 80, k)
        card(c, 1060, 380, 740, 330, 'the authors’ conclusion',
             'A test where {g:one shelf alone} matches the leading selector {y:can’t rank selectors}. '
             'So they moved to a more balanced collection.', 'f', t, 6.0, size=29)
        ks = ramp(t, 8.0, 0.8, e_expo)
        stamp(c, 'a real service', 1430, 800, 'f', ks, ks, rot=-5, size=30)

class CommonPile(Scene):
    """App. E (30 shelves, biggest capped at 2B tokens) and Table 1 averages with seed spreads."""
    dur = 24.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (0.8, 'pop'), (10.0, 'pop'), (16.5, 'chime')]
    METHODS = [('Natural', NAT, 'no selection'), ('ADO', ADOC, 'ADO'), ('EpiSelect', EPI, 'EpiSelect')]

    def draw(self, c, t):
        hdr(self, c, t, '07', 'common pile', 'A fairer *library*')
        heights = [170, 170, 170, 170, 170, 170] + [40 + 110 * abs(math.sin(i * 1.7)) for i in range(24)]
        shelf(c, MX + 40, 520, 760, 30, ramp(t, 0.6, 0.6), t, 0.6, heights=heights)
        with layer(c, ramp(t, 1.8, 0.8)):
            text(c, '30 shelves of openly licensed text', MX + 40, 580, 26, 600, 'ink')
            text(c, 'the 6 biggest capped at 2B tokens each; 29.7B in all', MX + 40, 616, 21, 500, 'muted', 1, kind='mono')
            text(c, 'two sizes (124M, 1.3B) · 15B tokens · 3 seeds each', MX + 40, 650, 21, 500, 'muted', 1, kind='mono')
            note(c, 'App. E, Sec. 3.4  ·  spine heights: illustration', MX + 40, 690, 0.9, 16)
        base = 900
        sc = 46        # px per accuracy point above 36
        for gi, (size, t0) in enumerate([('124M', 10.0), ('1.3B', 16.5)]):
            kg = ramp(t, t0, 0.8)
            if kg <= 0:
                continue
            gx = 1000 + gi * 420
            with layer(c, kg):
                text(c, size, gx + 160, 330, 30, 600, 'ink', 1, 'center')
                for i, (m, colr, lab) in enumerate(self.METHODS):
                    v = T1[size][m][-1]
                    sd = T1_STD[size][m]
                    vbar(c, gx + i * 110, base, 90, (v - 36) * sc, colr, 1, ramp(t, t0 + 0.2 + 0.2 * i, 0.8, e_io),
                         val=v, fmt='{:.1f}', fs=24, err_px=sd * sc)
                    text(c, lab, gx + i * 110 + 45, base + 32, 18, 500, 'muted', 1, 'center')
                line(c, gx - 10, base, gx + 330, base, 'muted', 1, 1.4)
        if t > 10:
            note(c, 'average accuracy, 10 tasks (%) · bars start at 36 · whiskers: ±1 std over seeds', 1000, base + 80, ramp(t, 10.5, 0.6) * 0.9, 16)
            src(c, 'Table 1', 1000, base + 108, ramp(t, 10.5, 0.6))
        stamp(c, 'tie', 1160, 420, 'muted', ramp(t, 12.0, 0.6), ramp(t, 12.0, 0.6, e_expo), rot=-6, size=30)
        stamp(c, '+0.5', 1590, 420, EPI, ramp(t, 19.0, 0.6), ramp(t, 19.0, 0.6, e_expo), rot=-6, size=30)

class HalfPoint(Scene):
    """Our arithmetic on Table 1 (EpiSelect − ADO per task, BBQ, guessing levels); the released code's blended
    weights (our arithmetic); Fig. 2 middle (ADO's epiplexity ≈ Natural's)."""
    dur = 34.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (0.8, 'pop'), (10.0, 'pop'), (19.0, 'pop'), (26.0, 'chime')]

    def draw(self, c, t):
        hdr(self, c, t, '08', 'inside the average', 'Reading *half* a point')
        # per-task differences
        for gi, (size, t0) in enumerate([('124M', 0.8), ('1.3B', 10.0)]):
            kg = ramp(t, t0, 0.8)
            if kg <= 0:
                continue
            fade = 1 - ramp(t, 19.0, 0.8)
            if fade <= 0:
                continue
            y0 = 400 + gi * 260
            e, a = np.array(T1[size]['EpiSelect'][:10]), np.array(T1[size]['ADO'][:10])
            d = e - a
            best = np.maximum(np.maximum(e, a), np.array(T1[size]['Natural'][:10]))
            with layer(c, kg * fade):
                text(c, size, MX, y0 + 8, 28, 600, 'ink')
                line(c, MX + 120, y0, MX + 120 + 10 * 92, y0, 'muted', 1, 1.4)
                for i, (task, dv) in enumerate(zip(TASKS, d)):
                    xx = MX + 130 + i * 92
                    colr = 'y' if task == 'BBQ' else (EPI if dv >= 0 else 'c')
                    hh = dv * 36 * ramp(t, t0 + 0.3, 0.8, e_io)
                    if abs(hh) > 0.5:
                        rrect(c, xx, y0 - max(hh, 0), 60, abs(hh), 4, fill=colr, fa=0.9)
                    text(c, f'{dv:+.1f}', xx + 30, y0 - max(hh, 0) - 10 if dv >= 0 else y0 - hh + 26, 17, 600, colr, 1, 'center', kind='mono')
                    near = CHANCE[i] and best[i] < CHANCE[i] + 3
                    text(c, task, xx + 30, y0 + 74, 16, 500, 'r' if near else 'muted', 1, 'center')
                avg = d.mean(); wo = np.delete(d, 1).mean()
                text(c, f'mean {avg:+.2f}', MX + 1110, y0 - 20, 24, 600, 'ink', 1, kind='mono')
                text(c, f'without BBQ {wo:+.2f}', MX + 1110, y0 + 16, 24, 600, 'y', 1, kind='mono')
            if gi == 1:
                with layer(c, kg * fade):
                    note(c, 'EpiSelect minus ADO, points  ·  BBQ: a social-bias test  ·  red: near guessing at this size', MX, y0 + 110, 0.9, 16)
                    tag(c, OURS + ' on Table 1', MX, y0 + 136, 1)
        # the released code and Fig. 2 middle
        kc = ramp(t, 19.0, 0.9, e_expo)
        if kc > 0:
            card(c, MX, 360, 800, 330, 'what did the librarian choose?',
                 'The paper never shows it. In the {g:released code} (may differ from the paper’s runs), each choice '
                 'is blended into a running average that starts at the plain mix: about {y:two thirds} of pages follow '
                 'the plain proportions.', 'g', t, 19.0, size=26, title_size=30)
            tag(c, OURS + ' on github.com/eysu35/EpiSelect', MX, 720, kc)
        kf = ramp(t, 26.0, 0.8)
        if kf > 0:
            f = tdata('fig2.json')['middle']
            ax = Axes(1050, 380, 640, 400, (900, 1450), (0.384, 0.398))
            ax.draw(c, kf, [1000, 1200, 1400], [0.385, 0.390, 0.395], fmt='{:.3f}')
            for m, colr in [('Natural', NAT), ('ADO', ADOC), ('EpiSelect', EPI)]:
                X, Y = ax.px(*f[m])
                circle(c, float(X), float(Y), 13, fill=colr, a=kf)
                text(c, m if m != 'Natural' else 'no selection', float(X) + 20, float(Y) + 8 if m != 'ADO' else float(Y) - 14,
                     21, 600, colr, kf)
            with layer(c, kf):
                note(c, 'epiplexity', ax.x + ax.w - 110, ax.y + ax.h + 66, 0.9, 17)
                note(c, 'accuracy (124M)', ax.x - 60, ax.y - 20, 0.9, 17)
                rich(c, 'ADO: {y:no more epiplexity} than the plain mix, most of the gain.', ax.x, ax.y + ax.h + 120, 24, 760, t, 26.5, 0.03, 0.5)
                src(c, 'Fig. 2 middle (vector points)', ax.x, ax.y + ax.h + 160, 1)

class Map(Scene):
    """Fig. 4 (crop, unlabelled 31 x 31, three bins) beside three of our starting draws (Dir(10, 1, ...), seeded);
    counts 27 / 4 / 13 vs the starting draws' 90 % ranges (our check)."""
    dur = 33.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (0.8, 'pop'), (9.0, 'pop'), (17.0, 'pop'), (25.0, 'chime')]
    SEEDS = (3, 11, 29)

    def draw(self, c, t):
        hdr(self, c, t, '09', 'the map', 'A map that looks like its *first guess*')
        k = ramp(t, 0.8, 0.8)
        figcard(c, 'fig4_gamma', MX + 20, 330, h=430, a=k, label='Fig. 4, as published: no shelf names')
        for i, s in enumerate(self.SEEDS):
            kk = ramp(t, 9.5 + 0.8 * i, 0.6)
            if kk <= 0:
                continue
            x = 760 + i * 360
            g = start_grid(s)
            draw_grid(c, g, x, 340, 300, kk, t, 9.5 + 0.8 * i, 1.0)
            d2, d1, off = grid_counts(g)
            note(c, f'starting guess {i + 1}: {d2} / {d1} / {off}', x, 680, kk * 0.9, 16)
        if t > 9.5:
            grid_legend(c, 760, 720, ramp(t, 10.0, 0.6))
            tag(c, CHECK + ': starting draws as App. B describes, before any fitting', 760, 750, ramp(t, 10.0, 0.6))
        kt = ramp(t, 17.0, 0.9, e_expo)
        if kt > 0:
            rows = [('', 'Fig. 4', 'typical start', '90% of starts'),
                    ('strong diagonal cells', '27', '23.5', '20 – 27'),
                    ('faint diagonal cells', '4', '7.3', '4 – 11'),
                    ('off-diagonal links', '13', '15.3', '10 – 21')]
            x0, y0 = MX + 20, 850
            with layer(c, kt):
                for r, row in enumerate(rows):
                    for j, cell in enumerate(row):
                        xx = x0 + [0, 380, 560, 800][j]
                        colr = 'muted' if r == 0 else ('y' if j == 1 else 'ink')
                        text(c, cell, xx, y0 + r * 38, 22 if r else 18, 600 if j else 500, colr, 1,
                             kind='mono' if j else 'sans')
                tag(c, CHECK + ': 20,000 simulated starts (lab/check_paper.py)', x0 + 1040, y0 + 114, 1)
        kc = ramp(t, 25.0, 0.8)
        if kc > 0:
            rich(c, 'Not proof nothing was learned: the diagonal is {y:stronger than most starts}. '
                    'But this figure {y:can’t show} what was learned.', 1240, 860, 26, 560, t, 25.0, 0.03, 0.5)

# ======================================================================= THE WRITER
class Writer(Scene):
    """EpiGen setup (Sec. 4): writer and student both GPT-2; the zero-expected-gradient point (ours, standard maths);
    Fig. 9's frozen-writer loss (vector data)."""
    dur = 27.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (0.8, 'pop'), (8.5, 'pop'), (17.0, 'chime')]

    def draw(self, c, t):
        hdr(self, c, t, '10', 'the writer', 'A writer and a *student*')
        k = ramp(t, 0.8, 0.8, e_expo)
        if k > 0:
            with layer(c, k):
                for i, (lab, colr) in enumerate([('writer', EPI), ('student', 'g')]):
                    x = MX + 40 + i * 580
                    panel(c, x, 340, 320, 160, stroke=colr)
                    text(c, lab, x + 160, 410, 40, 400, colr, 1, 'center', kind='italic')
                    text(c, 'a copy of GPT-2', x + 160, 456, 21, 500, 'muted', 1, 'center', kind='mono')
                arrow(c, MX + 375, 420, MX + 605, 420, 'ink', 1, 3, prog=ramp(t, 1.4, 0.8))
                note(c, 'batches of text', MX + 490, 400, 0.9, 16, 'muted', 'center')
                arrow(c, MX + 780, 520, MX + 200, 520, 'y', 0.9, 2.5, prog=ramp(t, 2.6, 0.8), dash=[8, 6])
                note(c, 'reward for teaching well (REINFORCE)', MX + 490, 556, 0.9, 16, 'muted', 'center')
        kz = ramp(t, 8.5, 0.8)
        if kz > 0:
            rich(c, 'A model trained on {y:its own samples} can’t get better at predicting them, on average: '
                    'the pushes cancel.', MX + 40, 680, 32, 860, t, 8.5, 0.03, 0.5)
            tag(c, 'our point (standard maths: the expected gradient of log p under p is zero), not the paper’s',
                MX + 40, 800, kz)
        kf = ramp(t, 16.5, 0.8)
        if kf > 0:
            f9 = tdata('fig9.json')
            ax = Axes(1180, 360, 600, 380, (0, 60000), (3.8, 4.4))
            ax.draw(c, kf, [0, 20000, 40000, 60000], [3.8, 4.0, 4.2, 4.4], fmt='{:.1f}', xfmt='{:g}')
            fr = np.array(f9['loss_frozen'])
            ep = np.array(f9['loss_epigen'])
            curve(c, ax, fr[:, 0], fr[:, 1], 'muted', kf, ramp(t, 17.0, 1.6, e_io), 3.5)
            curve(c, ax, ep[:, 0], ep[:, 1], EPI, kf * ramp(t, 21.0, 0.6) * 0.8, ramp(t, 21.0, 1.6, e_io), 3)
            with layer(c, kf):
                text(c, 'frozen writer: flat', 1200, 340, 22, 600, 'ink')
                note(c, 'student loss on the writer’s text, by training step', 1180, ax.y + ax.h + 70, 0.9, 16)
                src(c, 'Fig. 9 left (vector curves)', 1180, ax.y + ax.h + 98, 1)
            if t > 21.0:
                text(c, 'trained writer: falls', 1520, 700, 20, 600, EPI, ramp(t, 21.5, 0.6))

class Cheats(Scene):
    """Table 2: PPL reward → loops (4-gram 0.468, GPT-2 ppl 5.8); NoBuffer → near noise (ppl 169.7); real 25.4 / 0.034."""
    dur = 22.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (0.6, 'pop'), (9.0, 'pop'), (17.5, 'chime')]

    def draw(self, c, t):
        hdr(self, c, t, '11', 'two cheats', 'Too easy, and too *hard*')
        # a log-perplexity line: GPT-2's perplexity on each writer's samples
        x0, x1, y = MX + 80, W - MX - 80, 520
        f = lambda p: x0 + (math.log(p) - math.log(3)) / (math.log(300) - math.log(3)) * (x1 - x0)
        k = ramp(t, 0.5, 0.8)
        if k > 0:
            line(c, x0, y, x1, y, 'muted', k, 2)
            for p in (5, 10, 25, 50, 100, 200):
                line(c, f(p), y - 8, f(p), y + 8, 'muted', k, 1.6)
                text(c, f'{p}', f(p), y + 40, 20, 500, 'muted', k, 'center', kind='mono')
            note(c, 'how surprising GPT-2 finds each writer’s text (perplexity, log scale)', x0, y + 80, k * 0.9, 16)
            text(c, '← trivial', x0, y - 70, 24, 600, 'muted', k)
            text(c, 'noise →', x1, y - 70, 24, 600, 'muted', k, 'right')
            circle(c, f(25.4), y, 10, fill='ink', a=k)
            text(c, 'real web text 25.4', f(25.4), y - 26, 20, 600, 'ink', k, 'center')
        for (ti, p, lab, sub, colr, dy) in [(0.8, 5.8, 'reward easy text', 'loops: 47% of 4-word stretches repeat', PPLC, 1),
                                            (9.0, 169.7, 'reward the drop on this batch alone', 'drifts toward gibberish', NOB, 1)]:
            kk = ramp(t, ti, 0.9, e_expo)
            if kk <= 0:
                continue
            with layer(c, kk):
                circle(c, f(p), y, 14, fill=colr)
                text(c, f'{p:g}', f(p), y - 30, 26, 700, colr, 1, 'center', kind='mono')
                xx = min(max(f(p), x0 + 260), x1 - 260)
                panel(c, xx - 250, 640, 500, 150, stroke=colr)
                text(c, lab, xx, 700, 26, 600, colr, 1, 'center')
                text(c, sub, xx, 744, 21, 500, 'muted', 1, 'center', kind='mono')
        ke = ramp(t, 17.5, 0.8)
        if ke > 0:
            rich(c, 'The two ends of the {y:epiplexity picture}.', W / 2, 900, 36, 1400, t, 17.5, 0.03, 0.5, 1, 'center')
        src(c, 'Table 2 (writer samples: GPT-2 perplexity, 4-gram repetition)', MX + 80, 1000, k)

class Scrapbook(Scene):
    """The buffer (Eq. 6): reward = drop in the student's loss on a sample of everything written so far. EpiGen's
    samples sit between the cheats (Table 2); another reading (ours): the writer stays very close to GPT-2."""
    dur = 32.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (0.8, 'pop'), (9.0, 'pop'), (17.0, 'pop'), (25.0, 'chime')]

    def draw(self, c, t):
        hdr(self, c, t, '12', 'the fix', 'Reward lessons that *stick*')
        # scrapbook: pages stacking up
        k = ramp(t, 0.8, 0.8)
        if k > 0:
            n = int(clamp((t - 0.8) / 0.25, 0, 14))
            for i in range(n):
                rrect(c, MX + 60 + i * 9, 600 - i * 14, 260, 60, 6, fill='panel2', fa=k)
                rrect(c, MX + 60 + i * 9, 600 - i * 14, 260, 60, 6, stroke='line', sw=1.2, a=k)
            text(c, 'the scrapbook', MX + 60, 700, 28, 600, 'ink', k)
            text(c, 'everything written so far', MX + 60, 736, 21, 500, 'muted', k, kind='mono')
            kn = ramp(t, 3.0, 0.6, e_back)
            rrect(c, MX + 520, 420, 260, 60, 6, fill=EPI, fa=0.4 * kn)
            text(c, 'new batch', MX + 650, 458, 22, 600, EPI, kn, 'center')
            kr = ramp(t, 4.5, 0.8)
            with layer(c, kr):
                text(c, 'reward = drop in the student’s error', MX + 520, 560, 26, 600, 'ink')
                text(c, 'on a sample from the whole scrapbook', MX + 520, 598, 26, 600, 'y')
                note(c, 'Eq. 6: 16 past batches + the new one (App. F.2)', MX + 520, 636, 0.9, 16)
        kr2 = ramp(t, 9.0, 0.8)
        if kr2 > 0:
            card(c, 1110, 330, 690, 280, 'cramming vs learning',
                 'Gibberish can be crammed, but that doesn’t help with the {y:rest of the scrapbook}. '
                 'Reusable patterns lower the error everywhere.', 'y', t, 9.0, size=26, title_size=30)
            tag(c, READ, 1140, 590, kr2)
        # Table 2 row: EpiGen sits between the cheats
        ks = ramp(t, 17.0, 0.9)
        if ks > 0:
            x0, y0 = MX + 40, 820
            cols = [('', 'GPT-2 ppl of samples', '4-gram repeats'), ('looping writer', '5.8', '0.468'),
                    ('EpiGen', '58.2', '0.007'), ('near-gibberish writer', '169.7', '0.002'), ('real web text', '25.4', '0.034')]
            colrs = ['muted', PPLC, EPI, NOB, 'ink']
            with layer(c, ks):
                for r, row in enumerate(cols):
                    for j, cell in enumerate(row):
                        xx = x0 + [0, 340, 640][j]
                        text(c, cell, xx, y0 + r * 34, 18 if r == 0 else 22, 600 if j else 500, colrs[r], 1,
                             kind='mono' if j else 'sans')
                src(c, 'Table 2', x0 + 860, y0 + 136, 1)
        ko = ramp(t, 25.0, 0.8)
        if ko > 0:
            rich(c, 'Another reading: the trained writer is {y:still almost exactly GPT-2}, a touch more predictable.',
                 1110, 760, 26, 690, t, 25.0, 0.03, 0.5)
            tag(c, OURS + ': 58.2 → 4.06 nats vs entropy 4.05', 1110, 880, ko)

class Gained(Scene):
    """Table 3 (GLUE averages, CoLA's share: our arithmetic), Table 2 perplexities, Fig. 2 right (FrozenGen's negative
    epiplexity gain), Fig. 10 (buffer mix) and Fig. 6 (random init)."""
    dur = 36.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (0.8, 'pop'), (8.0, 'pop'), (18.5, 'pop'), (26.0, 'chime')]
    ORDER = [('Pretrained', PRE, 'GPT-2'), ('FrozenGen', FROZ, 'frozen'), ('PPL', PPLC, 'looping'),
             ('NoBuffer', NOB, 'gibberish'), ('EpiGen', EPI, 'EpiGen')]

    def draw(self, c, t):
        hdr(self, c, t, '13', 'the student', 'What did the student *gain*?')
        base, sc = 820, 90
        k = ramp(t, 0.8, 0.8)
        pre = np.mean(T3['Pretrained'])
        for i, (m, colr, lab) in enumerate(self.ORDER):
            kk = ramp(t, 0.8 + 0.25 * i, 0.8, e_io)
            if k <= 0:
                break
            v, sd = T3_AVG[m]
            x = MX + 40 + i * 150
            hh = (v - 72) * sc
            rrect(c, x, base - hh * kk, 110, hh * kk, 5, fill=colr, fa=0.9 * k)
            if m != 'Pretrained' and t > 8.0:
                cola = (T3[m][0] - T3['Pretrained'][0]) / 7
                ch = cola * sc * ramp(t, 8.3, 0.8)
                top = base - hh
                rrect(c, x, top, 110, ch, 5, stroke='y', sw=3, a=k)
                rrect(c, x, top, 110, ch, 5, fill='y', fa=0.25 * k)
            text(c, f'{v:.1f}', x + 55, base - hh * kk - 14, 22, 600, colr, k * ramp(kk, 0.6, 0.4), 'center', kind='mono')
            text(c, lab, x + 55, base + 32, 18, 500, 'muted', k, 'center')
        if k > 0:
            line(c, MX + 30, base, MX + 30 + 760, base, 'muted', k, 1.4)
            note(c, 'GLUE average after fine-tuning (bars start at 72)', MX + 40, base + 70, k * 0.9, 16)
            src(c, 'Table 3', MX + 40, base + 96, k)
        if t > 8.0:
            ky = ramp(t, 8.3, 0.8)
            text(c, 'amber: the part from one test (CoLA, grammar)', MX + 40, 318, 22, 600, 'y', ky)
            tag(c, OURS + ': ~80% of each gain; the paper says CoLA and RTE lead', MX + 40, 348, ky)
        # right column, three facts
        facts = [(18.5, 'Worse at real text', 'perplexity on web text: GPT-2 24.7, frozen 26.6, EpiGen 27.4', 'Table 2'),
                 (22.0, 'Epiplexity vs gain', 'the frozen writer’s epiplexity gain is negative, yet +2.1 points', 'Fig. 2 right'),
                 (26.0, 'Zero-shot, main setup', 'a hair below GPT-2; above only with mostly real text in the scrapbook', 'Fig. 10'),
                 (30.0, 'From random weights', 'the score doesn’t budge (0.596 → 0.593)', 'Fig. 6')]
        for i, (ti, title, body, ref) in enumerate(facts):
            kf = ramp(t, ti, 0.8, e_expo)
            if kf <= 0:
                continue
            y = 330 + i * 160
            with layer(c, kf):
                panel(c, 1000, y, 800, 136)
                text(c, title, 1030, y + 48, 28, 600, 'ink')
                text(c, body, 1030, y + 88, 20, 500, 'muted', 1)
                note(c, ref, 1770, y + 48, 0.9, 16, 'muted', 'right')

# ======================================================================= WHAT IT ADDS UP TO
class Lands(Scene):
    """What lands (Pile critique, the scrapbook writer, candour) and what is open (thin evidence; learnable ≠
    transferable; the area depends on how a model learns)."""
    dur = 28.0
    chapter = 5
    cues = [(0.2, 'whoosh'), (0.8, 'pop'), (10.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '14', 'adding it up', 'What lands, what’s *open*')
        card(c, MX, 330, 800, 560, 'what lands',
             '{f:A benchmark warning}: one shelf matched the leading selector on the Pile. // // '
             '{f:A writer} that avoids loops and noise with no outside judge. // // '
             '{f:Candour}: small models, stand-in scores, gains within the noise at the smaller size.', 'f', t, 0.8, size=28)
        card(c, 1000, 330, 800, 560, 'still open',
             '{y:Thin evidence}: five shelves, half a point, a map like its starting guess. // // '
             '{y:Learnable isn’t transferable}: hard to learn can still be useless elsewhere. // // '
             '{y:The area depends on how a model learns}, not only on the data.', 'y', t, 10.0, size=28)

class Questions(Scene):
    dur = 20.0
    chapter = 5
    cues = [(0.2, 'whoosh'), (2.0, 'pop'), (7.5, 'pop'), (13.0, 'pop')]
    QS = [('Is epiplexity a property of the {y:data}, of the {y:learner}, or of both together?', 2.0),
          ('How would you tell {y:reusable structure} from data that simply resembles the test?', 7.5),
          ('Can a model teach itself something its {y:starting point} didn’t contain?', 13.0)]

    def draw(self, c, t):
        hdr(self, c, t, '15', 'to think about', 'Questions to *sit* with')
        question_cards(c, t, self.QS, y0=360, dy=190, h=150, size=36)

class End(EndCard):
    hold = 2.6
    TAKE = 'Choose data by the {y:structure} it adds: a lovely idea, a clever writer, and evidence that’s {y:still thin}.'
    STATS = [('0.43 vs 0.42', 'one shelf vs ADO on the Pile (Fig. 3)', WEB),
             ('+0.5', 'EpiSelect vs ADO at 1.3B (Table 1)', EPI),
             ('~80%', 'of the GLUE gain is CoLA (our arithmetic)', 'y')]
