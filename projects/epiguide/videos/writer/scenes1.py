"""Cold open, title, the two ends (illustration of Eq. 1 / Fig. 1a), the setup (Sec. 4.1, App. F.2, Alg. 2), reading
your own writing (our point; Fig. 9 left), the three rewards, our toy (lab/writer_lab.py)."""
from writerkit import *

# ======================================================================= COLD OPEN
class ColdOpen(Scene):
    """Text running out (Sec. 1); a writer and a student (illustration); the two ways it goes wrong."""
    dur = 30.0
    fade_in = 0.8
    cues = [(0.4, 'whoosh_soft'), (8.0, 'draw'), (15.0, 'pop'), (24.0, 'riser')]

    def draw(self, c, t):
        # a library shelf that empties (illustration)
        ka = ramp(t, 0.3, 1.0) * (1 - ramp(t, 7.5, 1.0))
        rng = np.random.default_rng(3)
        x0, y0 = 160, 560
        gone = ramp(t, 2.0, 5.0, e_io)
        for i in range(36):
            h = 150 + 90 * rng.random()
            if rng.random() < gone:
                continue
            rrect(c, x0 + i * 22, y0 - h, 18, h, 3, fill=['g', 'f', 'v', 'c', 'x'][i % 5], a=ka, fa=ka * 0.55)
        rrect(c, x0 - 10, y0, 36 * 22 + 10, 12, 3, fill='#6b4a26', a=ka, fa=ka)
        rich(c, 'Good text is {y:running out}.', x0, 680, 46, 900, t, 0.8, 0.04, 0.5, window(t, 0.8, 8.5, 0.6, 0.8))
        # writer -> pages -> student
        kb = ramp(t, 8.0, 1.0)
        bot(c, 420, 500, 1.1, 'y', kb, 'writer', mouth=0.3, t=t)
        bot(c, 1060, 500, 1.1, 'g', kb, 'student', t=t + 1.7)
        for i in range(5):
            ph = ((t - 8.0) * 0.4 + i / 5) % 1.0
            if t < 8.5:
                break
            xx = 500 + 470 * ph
            yy = 440 - 110 * math.sin(math.pi * ph)
            page(c, xx, yy, 70, 90, kb * window(ph, 0.04, 0.92, 0.08, 0.08, e_lin), lines=6, seed=i)
        # two ways to fail
        x1 = 1290
        k1 = ramp(t, 15.0, 0.8, e_back)
        k2 = ramp(t, 18.5, 0.8, e_back)
        if k1 > 0:
            panel(c, x1, 300, 500, 180, k1, stroke='c')
            text(c, 'too easy', x1 + 28, 350, 26, 600, 'c', k1, kind='mono')
            letters(c, 'keeeeeeeeeeeeeeeee', x1 + 28, 420, 34, k1, 'ink')
        if k2 > 0:
            panel(c, x1, 520, 500, 180, k2, stroke='x')
            text(c, 'too strange', x1 + 28, 570, 26, 600, 'x', k2, kind='mono')
            text(c, 'qz#vlu otr wfxe pmk', x1 + 28, 640, 34, 500, 'ink', k2 * 0.8, kind='mono')
        tag(c, ILLUS, 760, 1000, kb, 'center')
        rich(c, 'How do you reward a writer, so it writes {y:lessons worth learning}?', W / 2, 860, 42, 1500, t, 24.0, 0.04, 0.5,
             1, 'center')


# ======================================================================= TITLE
class Title(TitleCard):
    dur = 9.0


# ======================================================================= TWO ENDS
class TwoEnds(Scene):
    """Eq. 1 / Fig. 1a in pictures: trivial, noise, structure (illustrative curves). The reward is a stand-in (Sec. 5)."""
    dur = 42.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (6.0, 'draw'), (12.5, 'draw'), (17.5, 'draw'), (23.5, 'pop'), (32.0, 'pop')]
    PANELS = [('trivial', 'c', 6.0), ('noise', 'x', 12.5), ('structure', 'f', 17.5)]

    @staticmethod
    def curve(kind):
        u = np.linspace(0, 1, 160)
        if kind == 'trivial':
            return 0.15 + 0.75 * np.exp(-u / 0.03)
        if kind == 'noise':
            rng = np.random.default_rng(2)
            return 0.86 + 0.025 * np.sin(u * 61) + 0.02 * rng.standard_normal(len(u)) * 0.5
        return 0.15 + 0.75 * (1 + 25 * u) ** -0.9

    def draw(self, c, t):
        hdr(self, c, t, '01', 'the yardstick', 'Two *ends*, and the middle', sub='epiplexity: the structure a learner can pull out of data')
        pw, gap, y0, ph = 500, 70, 330, 340
        for i, (kind, colr, t0) in enumerate(self.PANELS):
            k = ramp(t, t0 - 0.4, 0.8)
            if k <= 0:
                continue
            x = MX + 40 + i * (pw + gap)
            panel(c, x, y0, pw, ph + 120, k, stroke=colr)
            ax = Axes(x + 50, y0 + 60, pw - 100, ph - 90, (0, 1), (0, 1))
            line(c, ax.x, ax.y + ax.h, ax.x + ax.w, ax.y + ax.h, 'muted', k, 1.6)
            line(c, ax.x, ax.y, ax.x, ax.y + ax.h, 'muted', k, 1.6)
            text(c, 'training →', ax.x + ax.w, ax.y + ax.h + 32, 18, 500, 'muted', k, 'right', kind='mono')
            text(c, 'error', ax.x - 10, ax.y - 14, 18, 500, 'muted', k, kind='mono')
            loss_sketch(c, ax, self.curve(kind), colr, t, t0, 2.2, area=t > 23.5 or kind == 'structure', a=k,
                        fa=0.10 + 0.25 * ramp(t, 23.5, 1.0))
            text(c, kind, x + 30, y0 + ph + 70, 34, 400, colr, k, kind='italic')
            if kind == 'structure':
                stat_t = ramp(t, 23.5, 0.8)
                text(c, 'big area', x + pw - 30, y0 + ph + 70, 26, 600, 'f', stat_t, 'right', kind='mono')
            else:
                text(c, 'tiny area', x + pw - 30, y0 + ph + 70, 26, 600, colr, ramp(t, 23.5, 0.8), 'right', kind='mono')
        rich(c, 'The {y:area above the floor} is the estimate.', MX + 40, 900, 36, 1000, t, 23.5, 0.04, 0.5,
             window(t, 23.5, 32.0, 0.6, 0.6))
        rich(c, 'The writer’s reward is a {y:stand-in} for it, measured during training  {m:(no proof yet that it tracks the real thing, Sec. 5)}',
             MX + 40, 900, 30, 1650, t, 32.0, 0.03, 0.5)
        tag(c, ILLUS + '  ·  after Eq. 1 / Fig. 1a', W - MX, 1000, ramp(t, 6.0, 0.8), 'right')


# ======================================================================= SETUP
class Setup(Scene):
    """Two GPT-2s; a batch of 32 x 512 tokens; K = 10 student steps; REINFORCE; 6,000 rounds, 60,000 steps (App. F.2)."""
    dur = 34.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (8.5, 'draw'), (14.0, 'pop'), (18.0, 'draw'), (27.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '02', 'the setup', 'A writer and a *student*', sub='both start as GPT-2 small (OpenAI, 2019)')
        ka = ramp(t, 0.6, 0.8)
        wx, sx, by = 420, 1500, 560
        bot(c, wx, by, 1.2, 'y', ka, 'writer  (GPT-2)', mouth=0.3 * window(t, 8.5, 13.0), t=t)
        bot(c, sx, by, 1.2, 'g', ka, 'student  (GPT-2)', t=t + 2.1)
        # batch of pages flies over
        kb = ramp(t, 8.5, 1.2, e_io)
        if kb > 0:
            for i in range(6):
                xx = wx + 150 + (sx - wx - 380) * kb + i * 14
                page(c, xx, by - 160 - i * 8, 80, 104, min(1, kb * 3), lines=7, seed=i)
            text(c, '32 passages × 512 tokens', (wx + sx) / 2, by - 210, 28, 600, 'ink', ramp(t, 9.0, 0.8), 'center', kind='mono')
        k2 = ramp(t, 14.0, 0.8)
        if k2 > 0:
            pill(c, sx - 140, by + 150, '10 training steps', 'g', k2, size=24)
        # score goes back to the writer
        k3 = ramp(t, 18.0, 1.0, e_io)
        if k3 > 0:
            arrow(c, sx - 150, by + 250, wx + 150, by + 250, 'y', 0.9, 3.5, head=16, prog=k3)
            text(c, 'score', (wx + sx) / 2, by + 230, 28, 600, 'y', k3, 'center', kind='mono')
            rich(c, 'REINFORCE: {y:do more of whatever earned a high score}', W / 2, by + 330, 34, 1500, t, 20.0, 0.04, 0.5, 1, 'center')
        k4 = ramp(t, 27.0, 0.8, e_back)
        if k4 > 0:
            stat(c, MX + 40, 960, '6,000', 'rounds', 'y', k4, 54)
            stat(c, MX + 460, 960, '60,000', 'student steps', 'g', k4, 54)
        src(c, 'Sec. 4.1, App. F.2, Alg. 2', W - MX, 1000, ka, 'right')


# ======================================================================= READING YOUR OWN WRITING
class OwnWriting(Scene):
    """Our point (standard maths): E_{x~p}[grad log p(x)] = 0. Fig. 9 left: frozen writer's student loss stays flat
    (4.16 -> 4.26); EpiGen's falls (4.29 -> 3.86)."""
    dur = 38.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (6.0, 'pop'), (19.0, 'draw'), (26.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '02', 'the setup', 'Reading your *own* writing', sub='a model studying text sampled from itself')
        ka = ramp(t, 0.6, 0.8)
        bot(c, 330, 520, 1.0, 'y', ka, 'writer', t=t)
        text(c, '=', 520, 540, 80, 300, 'ink', ka, 'center')
        bot(c, 700, 520, 1.0, 'g', ka, 'student', t=t + 1.1)
        k1 = ramp(t, 6.0, 0.8)
        if k1 > 0:
            panel(c, MX + 40, 700, 820, 230, k1, stroke='y')
            tex(c, 'egrad', MX + 450, 780, 48, k1)
            text(c, 'expected gradient is zero: on average,', MX + 80, 860, 24, 500, 'ink', k1)
            text(c, 'no better at predicting the writer’s text', MX + 80, 896, 24, 500, 'ink', k1)
            tag(c, 'our point (standard maths, not the paper’s)', MX + 40, 965, k1)
        # Fig. 9 left, redrawn
        d = tdata('fig9.json')
        k2 = ramp(t, 19.0, 0.8)
        if k2 > 0:
            ax = Axes(1100, 330, 680, 500, (0, 60000), (3.8, 4.4))
            ax.draw(c, k2, [0, 20000, 40000, 60000], [3.8, 4.0, 4.2, 4.4], fmt='{:.1f}', xfmt='{:g}')
            fz = np.array(d['loss_frozen']); ep = np.array(d['loss_epigen'])
            pr = ramp(t, 19.5, 2.5, e_io)
            n = max(2, int(len(fz) * pr))
            draw_poly(c, ax.pts(fz[:n, 0], fz[:n, 1]), 'muted', k2, 4)
            text(c, 'frozen writer', 1790, ax.px(0, fz[-1, 1])[1] - 14, 22, 600, 'muted', ramp(t, 22.0, 0.6), 'right')
            ke = ramp(t, 26.5, 0.8)
            if ke > 0:
                m = max(2, int(len(ep) * ramp(t, 26.5, 2.5, e_io)))
                draw_poly(c, ax.pts(ep[:m, 0], ep[:m, 1]), 'f', ke * 0.9, 3)
                text(c, 'writer that changes (EpiGen)', 1790, ax.px(0, ep[-1, 1])[1] + 34, 22, 600, 'f', ke, 'right')
            text(c, 'student’s error on the writer’s text', 1100, 310, 22, 500, 'muted', k2, kind='mono')
            text(c, 'training step', 1780, 890, 18, 500, 'muted', k2, 'right', kind='mono')
            src(c, 'Fig. 9 (left), redrawn', 1100, 1000, k2)
        rich(c, '{y:Hold that thought.}', 1100, 960, 30, 700, t, 31.0, 0.05, 0.5)


# ======================================================================= THREE REWARDS
class HowToReward(Scene):
    """The three rewards compared in Sec. 4.1 / Table 2: PPL, NoBuffer, EpiGen (Eq. 6)."""
    dur = 20.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (3.0, 'pop'), (6.5, 'pop'), (11.5, 'pop')]
    CARDS = [('easy text', 'reward text that’s {c:easy to predict}', 'c', 3.0, 'the paper’s PPL'),
             ('one batch', 'reward the student’s {x:error drop on the batch} it just studied', 'x', 6.5, 'the paper’s NoBuffer'),
             ('scrapbook', 'reward the drop on that batch {f:and on everything written so far}', 'f', 11.5, 'the paper’s EpiGen')]

    def draw(self, c, t):
        hdr(self, c, t, '02', 'the setup', 'Three *rewards*')
        cw, gap, y0, ch = 520, 50, 340, 440
        for i, (lab, body, colr, t0, name) in enumerate(self.CARDS):
            k = ramp(t, t0, 0.9, e_expo)
            if k <= 0:
                continue
            x = MX + 20 + i * (cw + gap)
            with layer(c, k):
                with xform(c, 0, (1 - k) * 40):
                    panel(c, x, y0, cw, ch, stroke=colr)
                    line(c, x + 32, y0 + 1, x + 150, y0 + 1, colr, 1, 4, cap='butt')
                    text(c, lab, x + 32, y0 + 96, 44, 400, 'ink', 1, kind='italic')
                    rich(c, body, x + 32, y0 + 180, 32, cw - 64, t, t0 + 0.3, 0.03, 0.45)
                    text(c, name, x + 32, y0 + ch - 36, 20, 500, colr, 1, kind='mono')
        src(c, 'Sec. 4.1, Table 2', W - MX, 1000, ramp(t, 3.0, 0.8), 'right')


# ======================================================================= OUR TOY
class OurToy(Scene):
    """Our toy run (lab/writer_lab.py): 12 letters, a random Markov chain (the language); bigram writer and student,
    both copies of it; same loop and rewards; 3,000 rounds, 3 seeds; advantage divided by a running std."""
    dur = 34.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (8.0, 'draw'), (16.0, 'draw'), (25.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '02', 'the setup', 'Our *toy*', sub='a tiny version we ran ourselves')
        d = tdata('ours_writer.json')
        ka = ramp(t, 0.6, 0.8)
        tag(c, TOY, MX + 40, 330, ka)
        # the language: a 12 x 12 transition table, computed by the toy's own seed-0 recipe
        k1 = ramp(t, 8.0, 0.8)
        if k1 > 0:
            rng = np.random.default_rng(0)
            P = rng.dirichlet(np.full(12, 0.35), size=12)
            x0, y0, cs = MX + 60, 410, 32
            for i in range(12):
                text(c, 'abcdefghijkl'[i], x0 - 22, y0 + i * cs + 24, 20, 500, 'muted', k1, 'center', kind='mono')
                text(c, 'abcdefghijkl'[i], x0 + i * cs + cs / 2, y0 - 12, 20, 500, 'muted', k1, 'center', kind='mono')
                for j in range(12):
                    kk = ramp(t, 8.0 + 0.04 * (i * 12 + j), 0.4)
                    rrect(c, x0 + j * cs + 2, y0 + i * cs + 2, cs - 4, cs - 4, 3, fill='y', fa=k1 * kk * min(1, P[i, j] * 2.2) + 0.04)
            text(c, 'which letter tends to follow which', x0, y0 + 12 * cs + 44, 22, 500, 'muted', k1, kind='mono')
            letters(c, d['world_text_seed0'][0][:30], x0, y0 + 12 * cs + 110, 28, k1, 'ink', reps=False,
                    prog=ramp(t, 10.0, 3.0, e_lin))
            text(c, 'text in the made-up language', x0, y0 + 12 * cs + 150, 20, 500, 'muted', k1, kind='mono')
        k2 = ramp(t, 16.0, 0.8)
        if k2 > 0:
            x1 = 1000
            bot(c, x1 + 120, 520, 0.85, 'y', k2, 'writer', t=t)
            bot(c, x1 + 520, 520, 0.85, 'g', k2, 'student', t=t + 1.7)
            text(c, 'both: tables like this one, starting as exact copies', x1, 700, 26, 500, 'ink', k2)
        k3 = ramp(t, 25.5, 0.8)
        if k3 > 0:
            panel(c, 1000, 760, 760, 200, k3)
            text(c, 'same loop, same three rewards', 1030, 812, 28, 600, 'ink', k3)
            text(c, '3,000 rounds · 3 seeds · bigram models', 1030, 860, 24, 500, 'muted', k3, kind='mono')
            text(c, 'advantage divided by a running spread', 1030, 900, 24, 500, 'muted', k3, kind='mono')
            text(c, 'script: projects/epiguide/lab/writer_lab.py', 1030, 940, 18, 500, 'muted', k3 * 0.8, kind='mono')
