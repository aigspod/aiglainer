"""The two cheats (Table 2; our toy), the scrapbook (Eq. 6, App. F.2), the scoreboard (Table 2, App. I), kept still?
(our reading and arithmetic), did the student learn (Table 3), real text (Table 2, Fig. 10), from nothing (Fig. 6),
what would settle it (ours), questions, end."""
from writerkit import *

REAL = dict(ppl=25.4, rep=0.034)
T2 = dict(frozen=dict(ppl=63.1, ent=4.16, rep=0.016), buffer=dict(ppl=58.2, ent=4.05, rep=0.007),
          ppl=dict(ppl=5.8, ent=1.65, rep=0.468), nobuffer=dict(ppl=169.7, ent=5.07, rep=0.002))     # Table 2, right
OWT = dict(pretrained=24.7, frozen=26.6, buffer=27.4, ppl=32.9, nobuffer=29.0)                     # Table 2, left
GLUE = dict(pretrained=73.9, frozen=76.0, buffer=76.7, ppl=75.9, nobuffer=76.3)                    # Table 3 averages
COLA = dict(pretrained=26.1, frozen=38.6, buffer=41.5, ppl=37.5, nobuffer=39.1)                    # Table 3 CoLA
AVG7 = dict(pretrained=73.94, frozen=76.03, buffer=76.69, ppl=75.89, nobuffer=76.29)                # Table 3, recomputed


def toy(arm):
    return tdata('ours_writer.json')['arms'][arm]


def toy_panel(c, t, t0, arm, x, y, w, sample_i=0, caption=None):
    """Our toy's writer text for one arm, with its entropy and repetition next to the language's."""
    k = ramp(t, t0, 0.8)
    if k <= 0:
        return
    d = tdata('ours_writer.json')
    a = d['arms'][arm]
    panel(c, x, y, w, 330, k, stroke=ARM[arm])
    tag(c, TOY, x + 28, y + 44, k)
    nch = int((w - 56) / text_width('m', 30, 500, 'mono'))
    letters(c, a['text_seed0'][sample_i][:nch], x + 28, y + 120, 30, k, 'ink', prog=ramp(t, t0 + 0.3, 2.0, e_lin))
    text(c, caption or 'the writer’s text after 3,000 rounds', x + 28, y + 160, 20, 500, 'muted', k, kind='mono')
    ent, rep = a['entropy'][0], a['rep4'][0]
    stat(c, x + 28, y + 270, f'{ent:.2f}', f'variety (lang. {d["world"]["entropy"]:.2f})', ARM[arm], k, 46)
    stat(c, x + w * 0.55, y + 270, f'{rep:.2f}', f'repeats (lang. {d["world"]["rep4"]:.2f})', ARM[arm], k, 46)


# ======================================================================= CHEAT ONE
class CheatOne(Scene):
    """Table 2: PPL reward -> GPT-2 ppl 5.8 (real 25.4), entropy 1.65, 4-gram repetition 0.468 (real 0.034). Our toy."""
    dur = 28.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (6.5, 'pop'), (14.5, 'draw'), (20.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '03', 'the cheats', 'Cheat one: *loops*', sub='reward text that’s easy to predict')
        k1 = ramp(t, 6.5, 0.8)
        if k1 > 0:
            x, y = MX + 40, 340
            panel(c, x, y, 760, 330, k1, stroke='c')
            text(c, 'the paper (GPT-2 writer)', x + 28, y + 50, 22, 600, 'c', k1, kind='mono')
            stat(c, x + 28, y + 170, '0.468', 'repeated 4-token stretches · real text 0.034', 'c', k1, 60)
            stat(c, x + 28, y + 280, '5.8', 'GPT-2 perplexity · real text 25.4 (lower = easier)', 'c', k1, 46)
            src(c, 'Table 2', x, y + 360, k1)
        toy_panel(c, t, 14.5, 'ppl', 1000, 340, 780)
        rich(c, 'Easy to predict. Nothing to learn. {c:The trivial end.}', MX + 40, 900, 40, 1600, t, 20.5, 0.04, 0.5)


# ======================================================================= CHEAT TWO
class CheatTwo(Scene):
    """Table 2: NoBuffer -> GPT-2 ppl 169.7 (real 25.4), entropy 5.07 (frozen 4.16), repetition 0.002; 'adversarial'.
    Our toy: the one-batch reward found short loops instead."""
    dur = 32.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (5.5, 'pop'), (16.0, 'draw'), (24.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '03', 'the cheats', 'Cheat two: *gamed*', sub='reward the drop on the batch just studied')
        k1 = ramp(t, 5.5, 0.8)
        if k1 > 0:
            x, y = MX + 40, 340
            panel(c, x, y, 760, 330, k1, stroke='x')
            text(c, 'the paper (GPT-2 writer)', x + 28, y + 50, 22, 600, 'x', k1, kind='mono')
            stat(c, x + 28, y + 170, '169.7', 'GPT-2 perplexity · real text 25.4', 'x', k1, 60)
            stat(c, x + 28, y + 280, '5.07', 'entropy, nats/token · unguided GPT-2 4.16', 'x', k1, 46)
            text(c, '“adversarial”: toward noise', x + 732, y + 170, 22, 600, 'x', k1, 'right', kind='mono')
            src(c, 'Table 2, Sec. 4.1', x, y + 360, k1)
        toy_panel(c, t, 16.0, 'nobuffer', 1000, 340, 780, caption='our toy found a different cheat: short loops')
        rich(c, 'Different failure, same lesson: a reward on {y:the batch alone} gets gamed.', MX + 40, 900, 38, 1650, t, 24.5,
             0.04, 0.5)


# ======================================================================= THE SCRAPBOOK
class Scrapbook(Scene):
    """Eq. 6 / Alg. 2 / App. F.2: reward = loss before minus after on the current batch + 16 batches sampled from the
    buffer of everything generated. Cramming vs learning: our reading."""
    dur = 34.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (6.0, 'draw'), (15.0, 'pop'), (19.0, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'the fix', 'The *scrapbook*', sub='EpiGen’s reward (Eq. 6)')
        ka = ramp(t, 0.6, 0.8)
        # the scrapbook: a growing grid of past batches
        x0, y0 = MX + 40, 330
        n = int(10 + 30 * ramp(t, 0.8, 4.0, e_lin))
        pick = [3, 7, 9, 14, 18, 21, 25, 28, 30, 33, 35, 37, 4, 11, 16, 23]
        for i in range(min(n, 40)):
            xx = x0 + (i % 10) * 62
            yy = y0 + (i // 10) * 82
            hi = i in pick and t > 6.0
            page(c, xx, yy, 48, 66, ka, lines=5, seed=i, fill='#f3ecdf' if not hi else '#ffe2b0')
            if hi:
                rrect(c, xx - 4, yy - 4, 56, 74, 6, stroke='f', sw=3, a=ramp(t, 6.0 + 0.1 * pick.index(i), 0.4))
        text(c, 'everything the writer has written', x0, y0 + 360, 22, 500, 'muted', ka, kind='mono')
        kn = ramp(t, 6.0, 0.8)
        if kn > 0:
            page(c, x0 + 680, y0 + 60, 70, 92, kn, lines=6, seed=99, fill='#fff6e0')
            text(c, 'new batch', x0 + 715, y0 + 190, 20, 600, 'y', kn, 'center', kind='mono')
            text(c, '+ 16 from the scrapbook', x0 + 330, y0 + 400, 22, 600, 'f', kn, 'center', kind='mono')
        # before / after error bars
        kb = ramp(t, 8.0, 0.8)
        if kb > 0:
            bx, by = 1200, 360
            text(c, 'student’s error on all 17 batches', bx, by - 10, 22, 500, 'muted', kb, kind='mono')
            hb, ha = 300, 300 - 90 * ramp(t, 11.0, 1.4, e_io)
            rrect(c, bx + 20, by + 340 - hb, 120, hb, 6, fill='muted', fa=0.6 * kb)
            rrect(c, bx + 220, by + 340 - ha, 120, ha, 6, fill='g', fa=0.8 * kb)
            text(c, 'before', bx + 80, by + 380, 22, 500, 'muted', kb, 'center', kind='mono')
            text(c, 'after', bx + 280, by + 380, 22, 500, 'g', kb, 'center', kind='mono')
            kr = ramp(t, 15.0, 0.8, e_back)
            if kr > 0:
                line(c, bx + 160, by + 340 - hb, bx + 400, by + 340 - hb, 'y', kr, 2, dash=[6, 6])
                arrow(c, bx + 400, by + 340 - hb, bx + 400, by + 340 - ha, 'y', kr, 3.5, head=12)
                text(c, 'reward = the drop', bx + 420, by + 340 - (hb + ha) / 2 + 8, 26, 700, 'y', kr)
        k3 = ramp(t, 19.0, 0.8)
        if k3 > 0:
            panel(c, MX + 40, 820, 820, 140, k3, stroke='x')
            rich(c, '{x:cramming} a strange batch: helps on {x:that batch only}', MX + 70, 885, 28, 780, t, 19.5, 0.03, 0.4)
            panel(c, MX + 900, 820, 860, 140, ramp(t, 23.0, 0.8), stroke='f')
            rich(c, 'a {f:lesson that sticks}: the error falls {f:everywhere}', MX + 930, 885, 28, 800, t, 23.0, 0.03, 0.4)
            tag(c, READ, MX + 40, 990, k3)
        src(c, 'Eq. 6, Alg. 2, App. F.2', W - MX, 1000, ka, 'right')


# ======================================================================= SCOREBOARD
class Scoreboard(Scene):
    """Table 2 (right): GPT-2 perplexity on each writer's samples (log scale), entropy, 4-gram repetition; App. I
    (early and late samples alike, qualitative); our toy's scrapbook arm."""
    dur = 30.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (5.0, 'draw'), (15.5, 'pop'), (21.0, 'draw')]
    ROWS = [('real', 'real web text'), ('ppl', 'easy-text reward'), ('frozen', 'unguided GPT-2 (frozen)'),
            ('buffer', 'scrapbook reward (EpiGen)'), ('nobuffer', 'one-batch reward')]
    SHORT = dict(real=('real', 80), ppl=('easy', 80), frozen=('frozen', 116), buffer=('scrapbook', -26), nobuffer=('one batch', 80))

    def draw(self, c, t):
        hdr(self, c, t, '04', 'the fix', 'The *scoreboard*', sub='how natural is each writer’s text?')
        ka = ramp(t, 0.6, 0.8)
        # log-scale line of GPT-2 perplexity
        x0, x1, y = MX + 80, 1160, 420
        lo, hi = math.log(4), math.log(250)
        X = lambda v: x0 + (math.log(v) - lo) / (hi - lo) * (x1 - x0)
        line(c, x0, y, x1, y, 'muted', ka, 2)
        for v in (5, 10, 25, 50, 100, 200):
            line(c, X(v), y - 8, X(v), y + 8, 'muted', ka, 2)
            text(c, f'{v}', X(v), y + 40, 20, 500, 'muted', ka, 'center', kind='mono')
        text(c, 'GPT-2’s perplexity on the text (log scale)  ·  ← too easy      too strange →', x0, y - 60, 22, 500, 'muted', ka, kind='mono')
        for i, (arm, lab) in enumerate(self.ROWS):
            k = ramp(t, 1.0 + 0.6 * i if arm != 'buffer' else 5.0, 0.7, e_back)
            if k <= 0:
                continue
            v = REAL['ppl'] if arm == 'real' else T2[arm]['ppl']
            colr = ARM[arm]
            circle(c, X(v), y, 13 if arm == 'buffer' else 10, fill=colr, a=k, glow=10 if arm == 'buffer' else 0)
            sl, dy = self.SHORT[arm]
            text(c, f'{sl} {v:g}', X(v), y + dy, 20, 600, colr, k, 'center')
        # table
        k2 = ramp(t, 5.0, 0.8)
        if k2 > 0:
            tx, ty = MX + 40, 600
            cols = [('', 0), ('perplexity', 520), ('entropy', 760), ('repeats', 980)]
            for lab, dx in cols[1:]:
                text(c, lab, tx + dx, ty, 20, 500, 'muted', k2, 'right', kind='mono')
            for i, (arm, lab) in enumerate(self.ROWS):
                yy = ty + 46 + i * 42
                colr = ARM[arm]
                rowk = k2 * (1.0 if arm == 'buffer' else 0.8)
                if arm == 'buffer':
                    rrect(c, tx - 14, yy - 30, 1010, 40, 6, fill='f', fa=0.12 * k2)
                text(c, lab, tx, yy, 24, 600 if arm == 'buffer' else 500, colr, rowk)
                if arm == 'real':
                    vals = [f'{REAL["ppl"]:g}', '–', f'{REAL["rep"]:.3f}']
                else:
                    vals = [f'{T2[arm]["ppl"]:g}', f'{T2[arm]["ent"]:.2f}', f'{T2[arm]["rep"]:.3f}']
                for (h, dx), v in zip(cols[1:], vals):
                    text(c, v, tx + dx, yy, 24, 600, colr, rowk, 'right', kind='mono')
            src(c, 'Table 2 (generator samples)', tx, ty + 46 + 5 * 42, k2)
        k3 = ramp(t, 15.5, 0.8)
        if k3 > 0:
            panel(c, 1240, 330, 540, 200, k3)
            text(c, 'samples at step 1,000 and 60,000', 1268, 380, 22, 600, 'ink', k3, kind='mono')
            text(c, 'news, Q&As, blog posts: alike in style,', 1268, 430, 22, 500, 'muted', k3)
            text(c, 'which suggests no collapse (App. I)', 1268, 466, 22, 500, 'muted', k3)
            text(c, 'qualitative · facts made up', 1268, 502, 18, 500, 'muted', k3 * 0.8, kind='mono')
        if t > 21.0:
            toy_panel(c, t, 21.0, 'buffer', 1240, 600, 540)


# ======================================================================= KEPT STILL?
class KeptStill(Scene):
    """Our reading (Fable's arithmetic, ours to say): GPT-2's loss on EpiGen's samples ln 58.2 = 4.06 nats/token vs the
    writer's own entropy 4.05, so KL(writer || GPT-2) ~ 0.01 nats/token; writer lr 1e-6 for 6,000 steps (App. F.2).
    Our toy: the other two rewards moved far at the same writer learning rate."""
    dur = 40.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (7.0, 'draw'), (16.5, 'pop'), (27.0, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'the fix', 'Taught, or kept *still*?', sub='a second reading of the scrapbook')
        ka = ramp(t, 0.6, 0.8)
        tag(c, 'our reading and arithmetic', MX + 40, 320, ka)
        # the scrapbook fills with GPT-2-like early pages
        k1 = ramp(t, 7.0, 0.8)
        if k1 > 0:
            x0, y0 = MX + 40, 370
            for i in range(24):
                xx = x0 + (i % 8) * 60
                yy = y0 + (i // 8) * 80
                page(c, xx, yy, 46, 64, k1 * ramp(t, 7.0 + 0.05 * i, 0.3), lines=5, seed=i + 40,
                     fill='#dfe9f7' if i < 18 else '#f3ecdf')
            text(c, 'mostly the writer’s own early, GPT-2-like text', x0, y0 + 280, 22, 500, 'g', k1, kind='mono')
            bot(c, x0 + 640, y0 + 120, 0.8, 'y', k1, 'writer', t=t)
            # a tether back to the start
            line(c, x0 + 580, y0 + 150, x0 + 480, y0 + 150, 'g', k1 * 0.8, 3, dash=[6, 6])
        k2 = ramp(t, 16.5, 0.8)
        if k2 > 0:
            px, py = 1020, 360
            panel(c, px, py, 760, 290, k2, stroke='y')
            text(c, 'GPT-2’s surprise at the writer’s text', px + 28, py + 56, 22, 500, 'muted', k2)
            text(c, 'ln 58.2 = 4.06', px + 732, py + 56, 24, 700, 'ink', k2, 'right', kind='mono')
            text(c, 'the writer’s own uncertainty', px + 28, py + 106, 22, 500, 'muted', k2)
            text(c, '4.05', px + 732, py + 106, 24, 700, 'ink', k2, 'right', kind='mono')
            line(c, px + 28, py + 130, px + 732, py + 130, 'line', k2, 1.5)
            text(c, 'distance from GPT-2', px + 28, py + 180, 26, 600, 'y', k2)
            text(c, '≈ 0.01 nats / token', px + 732, py + 180, 30, 700, 'y', k2, 'right', kind='mono')
            text(c, 'entropy 4.16 → 4.05: slightly more predictable', px + 28, py + 240, 20, 500, 'muted', k2, kind='mono')
            src(c, 'Table 2; our arithmetic', px, py + 318, k2)
        k3 = ramp(t, 27.0, 0.8)
        if k3 > 0:
            px, py = MX + 40, 760
            panel(c, px, py, 760, 190, k3)
            text(c, 'writer learning rate', px + 28, py + 56, 22, 500, 'muted', k3)
            text(c, '0.000001 · 6,000 steps', px + 732, py + 56, 24, 700, 'ink', k3, 'right', kind='mono')
            rich(c, 'the reward, or the {y:slowness}?', px + 28, py + 130, 34, 700, t, 27.5, 0.04, 0.5)
            src(c, 'App. F.2', px, py + 220, k3)
            # our toy: variety per arm at the same writer learning rate
            d = tdata('ours_writer.json')
            bx = 1020
            panel(c, bx, 712, 760, 268, k3)
            tag(c, TOY, bx + 28, 748, k3)
            arms = ['frozen', 'ppl', 'nobuffer', 'buffer']
            bars(c, bx + 60, 800, 640, 110, [d['arms'][a]['entropy'][0] for a in arms], [ARM[a] for a in arms],
                 ['frozen', 'easy text', 'one batch', 'scrapbook'], 2.0, t, 28.0, a=k3, fmt='{:.2f}', lab_size=18,
                 val_size=20)
            text(c, 'variety (nats/letter) at the same writer learning rate', bx + 28, 774, 18, 500, 'muted', k3, kind='mono')


# ======================================================================= DID THE STUDENT LEARN?
class DidItLearn(Scene):
    """Table 3: GLUE averages (axis from 70) and each student's gain over GPT-2 split into CoLA's share and the other
    six tasks (our arithmetic: (CoLA_x - 26.1) / 7). The paper: 'driven by CoLA and RTE', 'not specific to EpiGen',
    'small compared to the seed variance'."""
    dur = 44.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (8.5, 'draw'), (15.0, 'pop'), (24.0, 'draw'), (36.0, 'pop')]
    ARMS = ['pretrained', 'frozen', 'ppl', 'nobuffer', 'buffer']
    LABS = ['GPT-2\n(start)', 'frozen\nwriter', 'easy\ntext', 'one\nbatch', 'scrap-\nbook']

    def draw(self, c, t):
        hdr(self, c, t, '05', 'the test', 'Did the student *learn*?', sub='GLUE: seven language-understanding tasks, after fine-tuning')
        ka = ramp(t, 0.6, 0.8)
        # left: averages
        ax_x, ax_y, ax_w, ax_h = MX + 80, 360, 760, 400
        k1 = ramp(t, 1.0, 0.8)
        if k1 > 0:
            vals = [GLUE[a] for a in self.ARMS]
            order = [0, 1, 2, 3, 4]
            show = [ramp(t, 1.0, 0.8) if a == 'pretrained' else ramp(t, 8.5 if a == 'buffer' else 15.0, 0.8) for a in self.ARMS]
            n = len(vals)
            bw = ax_w / (n * 1.35)
            line(c, ax_x - 10, ax_y + ax_h, ax_x + ax_w, ax_y + ax_h, 'muted', k1, 1.6)
            for i, (v, a) in enumerate(zip(vals, self.ARMS)):
                k = show[i]
                if k <= 0:
                    continue
                bx = ax_x + i * bw * 1.35
                bh = ax_h * (v - 70) / 8 * k
                rrect(c, bx, ax_y + ax_h - bh, bw, bh, 6, fill=ARM[a], fa=0.85 * k)
                text(c, f'{v:.1f}', bx + bw / 2, ax_y + ax_h - bh - 14, 26, 700, ARM[a], k, 'center')
                for j, part in enumerate(self.LABS[i].split('\n')):
                    text(c, part, bx + bw / 2, ax_y + ax_h + 34 + j * 24, 20, 500, 'muted', k, 'center')
            text(c, 'average score  ·  axis starts at 70', ax_x - 10, ax_y - 20, 20, 500, 'muted', k1, kind='mono')
            src(c, 'Table 3', ax_x - 10, ax_y + ax_h + 110, k1)
        # right: gain split into CoLA share and the rest
        k2 = ramp(t, 24.0, 0.8)
        if k2 > 0:
            gx, gy, gh = 1080, 390, 320
            text(c, 'gain over GPT-2, split (our arithmetic)', gx - 20, gy - 40, 20, 500, 'muted', k2, kind='mono')
            arms = ['frozen', 'ppl', 'nobuffer', 'buffer']
            labs = ['frozen', 'easy', 'one batch', 'scrapbook']
            bw = 120
            for i, a in enumerate(arms):
                kk = ramp(t, 24.0 + 0.3 * i, 0.8)
                cola = (COLA[a] - COLA['pretrained']) / 7
                rest = AVG7[a] - AVG7['pretrained'] - cola
                sc = gh / 3.0
                bx = gx + i * 165
                yb = gy + gh
                rrect(c, bx, yb - cola * sc * kk, bw, cola * sc * kk, 4, fill='y', fa=0.85 * kk)
                rrect(c, bx, yb - (cola + rest) * sc * kk, bw, rest * sc * kk, 4, fill=ARM[a], fa=0.85 * kk)
                text(c, f'+{cola + rest:.1f}', bx + bw / 2, yb - (cola + rest) * sc * kk - 14, 24, 700, 'ink', kk, 'center')
                text(c, labs[i], bx + bw / 2, yb + 34, 20, 500, 'muted', kk, 'center')
            legend_item(c, gx, gy + gh + 90, 'y', 'from CoLA (grammar), one task of seven', k2, size=20)
            text(c, 'GPT-2’s own CoLA: 26.1 ± 9.5 across runs', gx, gy + gh + 130, 20, 500, 'muted', k2, kind='mono')
        k3 = ramp(t, 36.0, 0.8)
        if k3 > 0:
            panel(c, MX + 40, 892, 1680, 84, k3, stroke='g')
            rich(c, '{g:“the differences between variants are small compared to the seed variance”}  {m:· the paper, Sec. 4.1}',
                 MX + 70, 945, 28, 1640, t, 36.0, 0.03, 0.4)


# ======================================================================= REAL TEXT
class RealText(Scene):
    """Table 2 (left): OpenWebText perplexity of each student (GPT-2 24.7). Fig. 10 centre, redrawn: zero-shot
    accuracy vs share of real text in the buffer; GPT-2's level ~0.2798. App. H.3."""
    dur = 30.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (11.0, 'draw'), (19.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'the test', 'And real *text*?')
        ka = ramp(t, 0.6, 0.8)
        arms = ['pretrained', 'frozen', 'buffer', 'nobuffer', 'ppl']
        labs = ['GPT-2\n(start)', 'frozen\nwriter', 'scrap-\nbook', 'one\nbatch', 'easy\ntext']
        bars(c, MX + 80, 380, 760, 400, [OWT[a] for a in arms], [ARM[a] for a in arms], labs, 35, t, 0.8, a=ka,
             fmt='{:.1f}', lab_size=20)
        text(c, 'perplexity on real web text  ·  lower is better', MX + 70, 350, 20, 500, 'muted', ka, kind='mono')
        src(c, 'Table 2 (OpenWebText)', MX + 70, 900, ka)
        d = tdata('fig6_10.json')
        k2 = ramp(t, 11.0, 0.8)
        if k2 > 0:
            ax = Axes(1120, 380, 620, 400, (-5, 105), (0.272, 0.284))
            ax.draw(c, k2, [0, 25, 50, 100], [0.272, 0.276, 0.280, 0.284], fmt='{:.3f}', xfmt='{:g}%')
            _, Yp = ax.px(0, d['fig10_pretrained']['acc_line'])
            line(c, ax.x, Yp, ax.x + ax.w, Yp, 'g', k2, 2.5, dash=[10, 8])
            text(c, 'GPT-2 at the start', ax.x + ax.w, Yp - 12, 20, 600, 'g', k2, 'right')
            xs = [0, 25, 50, 100]
            ys = d['fig10_zero_shot_acc']
            for i, (xv, yv) in enumerate(zip(xs, ys)):
                kk = ramp(t, 11.5 + (0 if i == 0 else 8.0 + 0.4 * i), 0.6, e_back)
                X, Y = ax.px(xv, yv)
                circle(c, X, Y, 9, fill='f', a=kk)
            text(c, 'zero-shot accuracy', 1120, 350, 20, 500, 'muted', k2, kind='mono')
            text(c, 'real web text in the scrapbook', 1740, 860, 20, 500, 'muted', k2, 'right', kind='mono')
            note(c, 'the axis spans 1.2 points', 1120, 900, k2, 18, 'muted')
            src(c, 'Fig. 10 (centre), redrawn; App. H.3', 1120, 935, k2)


# ======================================================================= FROM NOTHING
class FromNothing(Scene):
    """Fig. 6 / Sec. 4.1 text: GLUE 0.739 -> 0.767 from GPT-2; 0.596 -> 0.593 from random weights."""
    dur = 22.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (6.0, 'pop'), (9.5, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'the test', 'From *nothing*?', sub='start both models from random weights')
        ka = ramp(t, 0.6, 0.8)
        ax = Axes(MX + 200, 360, 700, 480, (0, 1), (0.55, 0.80))
        ax.draw(c, ka, [], [0.55, 0.60, 0.65, 0.70, 0.75, 0.80], fmt='{:.2f}', grid=True)
        for xv, lab in ((0, 'no training'), (1, 'writer training')):
            X, _ = ax.px(xv, 0.55)
            text(c, lab, X, ax.y + ax.h + 40, 22, 500, 'muted', ka, 'center')
        for (y0, y1, colr, lab, t0) in ((0.739, 0.767, 'g', 'from GPT-2', 0.8), (0.596, 0.593, 'c', 'from random weights', 6.0)):
            k = ramp(t, t0, 0.8)
            if k <= 0:
                continue
            p0, p1 = ax.px(0, y0), ax.px(1, y1)
            line(c, p0[0], p0[1], p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k, colr, 1, 3)
            circle(c, p0[0], p0[1], 10, fill=colr, a=k)
            circle(c, p1[0], p1[1], 10, fill=colr, a=ramp(t, t0 + 0.6, 0.5))
            text(c, f'{y0:.3f} → {y1:.3f}  {lab}', p1[0] + 30, p1[1] + 8, 26, 600, colr, k)
        text(c, 'average GLUE score', ax.x - 10, ax.y - 24, 20, 500, 'muted', ka, kind='mono')
        src(c, 'Fig. 6 and Sec. 4.1', ax.x - 10, 960, ka)
        rich(c, 'The paper: the {y:starting model limits} what this can do.', 1180, 520, 30, 600, t, 9.5, 0.03, 0.5)
        rich(c, 'Ours: it seems to {y:rework} what GPT-2 holds, rather than add to it.', 1180, 660, 30, 600, t, 13.0, 0.03, 0.5)
        tag(c, READ, 1180, 600, ramp(t, 13.0, 0.8))


# ======================================================================= WHAT WOULD SETTLE IT
class Settle(Scene):
    """Our suggestions (labelled); App. H.3 already tries a real-text buffer."""
    dur = 28.0
    chapter = 5
    cues = [(0.2, 'whoosh'), (4.0, 'pop'), (8.0, 'pop'), (12.5, 'pop'), (16.5, 'pop')]
    CARDS = [('more seeds', 'tell {y:small gaps} from noise', 4.0),
             ('beyond grammar', 'so {y:one jumpy task} can’t carry the average', 8.0),
             ('bigger models', 'does the gap {y:grow}?', 12.5),
             ('a real scrapbook', 'held-out real text: tried in App. H.3, and it {y:helped}', 16.5)]

    def draw(self, c, t):
        hdr(self, c, t, '06', 'what’s next', 'What would *settle* it', sub='our suggestions, not the paper’s')
        cw, gap, y0, ch = 380, 40, 360, 380
        for i, (lab, body, t0) in enumerate(self.CARDS):
            k = ramp(t, t0, 0.9, e_expo)
            if k <= 0:
                continue
            x = MX + 20 + i * (cw + gap)
            with layer(c, k):
                with xform(c, 0, (1 - k) * 40):
                    panel(c, x, y0, cw, ch)
                    line(c, x + 32, y0 + 1, x + 140, y0 + 1, 'y', 1, 4, cap='butt')
                    text(c, lab, x + 32, y0 + 90, 36, 400, 'ink', 1, kind='italic')
                    rich(c, body, x + 32, y0 + 170, 28, cw - 64, t, t0 + 0.3, 0.03, 0.45)
        tag(c, SUGG, MX + 20, 820, ramp(t, 4.0, 0.8))


# ======================================================================= QUESTIONS
class Questions(Scene):
    dur = 24.0
    chapter = 6
    cues = [(0.2, 'whoosh'), (2.5, 'pop'), (8.5, 'pop'), (15.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '07', 'questions', 'To think *about*')
        question_cards(c, t, [
            ('Is a lesson that {y:sticks} for one student a good lesson for {y:another}?', 2.5),
            ('Can a model teach itself something its {y:starting point} didn’t already contain?', 8.5),
            ('If you could grade a {y:machine-written textbook}, what would you check first?', 15.0)])


# ======================================================================= END
class End(EndCard):
    TAKE = ('Rewarding {y:lessons that stick} keeps a machine writer away from both {c:loops} and {x:noise}. '
            'Whether its students {y:truly learn more} is still open.')
    STATS = [('0.007', 'repeats, scrapbook writer (real 0.034)', 'f'), ('+2.8', 'GLUE over GPT-2, mostly CoLA', 'y'),
             ('every', 'student gained, frozen writer too', 'ink')]
