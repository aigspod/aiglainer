"""Old news (Route 1, Fig. 12), hide more (Route 2, Fig. 14), tell it (Fig. 17b-c), the trial (our simulation; MRC 1948), shuffle (Sec. 2.4,
Fig. 17e), the side effect (Fig. S6; our re-run), a real trial (Clark et al. 2026), questions, end."""
from clinickit import *


class OldNews(Scene):
    dur = 33.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (8.5, 'pop'), (18.5, 'whoosh_soft'), (26.0, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'why, part one', 'The ocean is *old news*')
        out = 1 - ramp(t, 18.2, .7)
        if out > 0:
            with layer(c, out):
                for i in range(3):
                    k = ramp(t, 5.4 + i * .9, .7, e_back); last = i == 2
                    chartpage(c, 180 + i * 350, 400, 1.0, k, 4, (-3, 2, -1)[i], 0, ramp(t, 8.4, .6) if last else 0)
                    text(c, ('two weeks ago', 'last week', 'today')[i], 330 + i * 350, 860, 32, 500, 'muted', k, 'center')
                x = 1290
                rich(c, 'the blood test {y:already shows} the pill', x, 500, 44, 500, t, 9.0, .05, .5)
                rich(c, 'so the number of pills {c:adds almost nothing new}', x, 680, 44, 500, t, 13.0, .05, .5)
                tag(c, 'illustration', MX, 1015)
        k = ramp(t, 18.8, .9)
        if k > 0:
            ring(c, 480, 640, 280, t, k, 1, pushes=ramp(t, 20.5, .8))
            text(c, 'the ocean keeps pushing on the air', 480, 975, 32, 500, 'muted', ramp(t, 20.5, .8), 'center')
            x, w, y = 950, 820, 560; kb = ramp(t, 25.6, 1.8, e_io)
            text(c, 'the ocean’s ups and downs', x, y - 40, 36, 500, 'ink', ramp(t, 24.8, .6))
            rrect(c, x, y, w, 110, 10, fill='panel2', a=ramp(t, 24.8, .6)); rrect(c, x, y, w, 110, 10, stroke='line', sw=2, a=ramp(t, 24.8, .6))
            rrect(c, x, y, max(6, w * .94 * kb), 110, 10, fill='g', a=min(1, kb * 4), fa=.85 * min(1, kb * 4))
            text(c, f'{94 * kb:.0f}%', x + 30, y + 78, 66, 760, 'bg0', clamp(kb * 3 - 1))
            text(c, 'can be read from the air alone', x + 210, y + 70, 36, 600, 'bg0', clamp(kb * 3 - 2))
            rich(c, 'the right answer is {y:hard to learn}', x, 780, 46, 800, t, 30.6, .05, .5)
            src(c, 'Fig. 12 (one snapshot of the averaged air)', x, 1015, ramp(t, 25, .7)); tag(c, 'planet: our run', MX, 1015, k)


FAC = (1, 2, 4, 8)


class HideMore(Scene):
    """Fig. 14 (1-state). The strip is one moment of our own run, averaged in groups of 1, 2, 4, 8."""
    dur = 48.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (17.0, 'pop'), (22.5, 'pop'), (26.5, 'pop'), (30.0, 'pop'), (33.5, 'riser')]
    T = (17.0, 22.3, 26.2, 30.0)

    def draw(self, c, t):
        hdr(self, c, t, '04', 'why, part two', 'What the record *leaves out*')
        k = window(t, 2.5, 11.4, .7, .5)
        if k > 0:
            capx = 520
            text(c, 'in the clinic', capx, 440, 34, 500, 'muted', k, 'center'); text(c, 'on the toy planet', 1400, 440, 34, 500, 'muted', k * ramp(t, 6.2, .6), 'center')
            text(c, 'how sick people were', capx, 560, 56, 700, SICK, k, 'center'); text(c, 'the fine detail of the air', 1400, 560, 56, 700, 'g', k * ramp(t, 6.2, .6), 'center')
            text(c, '=', 960, 560, 80, 400, 'y', k * ramp(t, 6.2, .6), 'center')
            rich(c, 'the model only sees {y:averages}', W / 2, 760, 50, 1500, t, 9.2, .05, .5, k, 'center')
        k = ramp(t, 11.8, .8)
        if k <= 0: return
        # the strip of air
        y = rdata()['y'][60][:64]; ax = Axes(MX, 360, 800, 340, (0, 64), (-.7, 1.15)); panel(c, ax.x - 10, ax.y - 14, ax.w + 20, ax.h + 28, k)
        stage = sum(ramp(t, ti, 1.1, e_io) for ti in self.T[1:]); i = min(int(stage), 2); f = stage - i
        def avg(n): return np.repeat(y.reshape(-1, n).mean(1), n)
        v = avg(FAC[i]) * (1 - f) + avg(FAC[i + 1]) * f
        draw_poly(c, ax.pts(np.repeat(np.arange(65), 2)[1:-1], np.repeat(y, 2)), 'muted', k * .35 * min(1, stage), 2)
        draw_poly(c, ax.pts(np.repeat(np.arange(65), 2)[1:-1], np.repeat(v, 2)), 'g', k, 4.5, glow=3)
        lab = ('every detail', 'averaged in pairs', 'averaged in fours', 'averaged in eights')[int(round(stage))]
        text(c, 'what the model sees:', ax.x, 780, 34, 500, 'muted', k); text(c, lab, ax.x + 345, 780, 40, 700, 'g', k)
        tag(c, 'one moment of the air, from our own run', ax.x, 1015, k)
        # Fig. 14
        bx, base, hh = 1080, 830, 430; F = pdata()['fig14']['s1']
        line(c, bx - 20, base, bx + 720, base, 'muted', k, 2); yy = base - hh; line(c, bx - 20, yy, bx + 720, yy, 'f', k, 4, dash=[14, 10]); text(c, 'correct response: 100%', bx + 720, yy - 50, 28, 600, 'f', k, 'right')
        for j, n in enumerate(FAC):
            kj = ramp(t, self.T[j] + .4, .9, e_out)
            if kj <= 0: continue
            h = hh * F[j] / 100 * kj; xx = bx + j * 180
            rrect(c, xx, base - h, 140, h, 6, fill=S1, fa=.92)
            text(c, f'{F[j]:.0f}%' if j in (0, 2) else f'~{round(F[j], -1):.0f}%', xx + 70, base - h - 16 if j else base - h + 62, 46, 760, S1 if j else 'bg0', kj, 'center')
            text(c, ('nothing', 'pairs', 'fours', 'eights')[j], xx + 70, base + 42, 30, 600, 'ink', kj, 'center')
        text(c, 'how much is hidden →', bx + 720, base + 88, 28, 500, 'muted', k, 'right')
        rich(c, 'the best forecast {y:prefers the wrong answer}', ax.x, 880, 42, 820, t, 42.5, .05, .5)
        src(c, 'Fig. 14 (one snapshot)', bx - 20, 1015, k)


def block(c, x, base, w, v, scale, color, k, label=None, size=54, lab_a=1.0):
    """A block of v points standing on `base` (down if v < 0)."""
    if k <= 0: return
    h = abs(v) * scale * k; y = base - h if v > 0 else base
    rrect(c, x, y, w, h, 8, fill=color, fa=.9)
    if label: text(c, label, x + w / 2, y + h / 2 + size * .36, size, 760, 'bg0', clamp(k * 2 - 1) * lab_a, 'center')


class TellIt(Scene):
    """Clinic: what is left to learn after +10 per pill is -7.15 per pill (make_clinic.py, helper). Planet: Fig. 17b 43.9, 17c 100.1."""
    dur = 46.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (5.0, 'pop'), (17.0, 'impact'), (20.5, 'pop'), (28.0, 'draw'), (36.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'a shortcut', 'Just *tell* it')
        out = 1 - ramp(t, 24.6, .7)
        if out > 0:
            with layer(c, out):
                s = 42; base = 830
                k = ramp(t, 4.6, .8, e_io); line(c, 190, base, 1180, base, 'muted', ramp(t, 3, .6), 3)
                block(c, 220, base, 240, 10, s, TRU, k, '+10', 70)
                text(c, 'built in,', 340, base + 48, 32, 600, TRU, k, 'center'); text(c, 'per pill', 340, base + 88, 32, 500, 'muted', k, 'center')
                k = ramp(t, 16.6, 1.0, e_io)
                if k > 0:
                    top = base - 10 * s; h = 7 * s * k; rrect(c, 570, top, 240, h, 8, fill='c', fa=.9); text(c, '−7', 690, top + h / 2 + 25, 70, 760, 'bg0', clamp(k * 2 - 1), 'center')
                    line(c, 460, top, 570, top, 'muted', k, 2, dash=[8, 8]); text(c, 'what the', 690, base + 48, 32, 600, 'c', k, 'center'); text(c, 'AI learns', 690, base + 88, 32, 600, 'c', k, 'center')
                k = ramp(t, 20.6, .9, e_io); block(c, 920, base, 240, 3, s, REC, k, '+3', 70)
                if k > 0: line(c, 810, base - 3 * s, 920, base - 3 * s, 'muted', k, 2, dash=[8, 8]); text(c, 'same as the charts', 1040, base + 48, 32, 600, REC, k, 'center')
                kb = ramp(t, 9.5, .7); bot(c, 1520, 520, 1.7, kb, t, (-14, 4))
                kp = ramp(t, 11.6, .6)
                for i in range(4): capsule(c, 1300 - (i % 2) * 70, 440 + i * 46, 74, -25, kp)
                text(c, 'it still sees the pills', 1520, 800, 38, 500, 'ink', kp, 'center'); text(c, 'and wants the best forecast', 1520, 852, 38, 400, 'y', ramp(t, 13.2, .6), 'center', kind='italic')
                tag(c, MADEUP, MX, 1015, 1)
        k = ramp(t, 25.0, .8)
        if k > 0:
            F = pdata()['fig17']; hid = ramp(t, 34.5, .9)
            ring(c, 440, 640, 280, t, k, 1, ghost=hid)
            text(c, 'ocean in view' if hid < .5 else 'ocean hidden from the model', 440, 975, 36, 600, HOT if hid < .5 else 'y', k, 'center')
            x, w = 880, 800
            line(c, x + w, 420, x + w, 860, 'f', k, 4, dash=[14, 10]); text(c, 'correct: 100%', x + w, 400, 28, 600, 'f', k, 'right')
            text(c, 'exact push built in, ocean in view', x, 470, 34, 600, 'ink', k)
            g = ramp(t, 27.0, .8); d = ramp(t, 30.0, 1.8, e_io); v = lerp(100, F['known_plus_X'][0], d)
            rrect(c, x, 490, w * g, 90, 8, fill='c', fa=.25 * g); rrect(c, x, 490, max(4, w * v / 100 * g), 90, 8, fill=S1, fa=.92 * g)
            text(c, f'{v:.0f}%', x + 26, 556, 60, 760, 'bg0', g); text(c, 'canceled by the model', x + w * .72, 546, 34, 600, 'c', ramp(t, 31.2, .6), 'center')
            g = ramp(t, 37.0, 1.1); text(c, 'only the built-in push', x, 690, 34, 600, 'ink', ramp(t, 35.6, .6))
            if g > 0: rrect(c, x, 710, max(4, w * g), 90, 8, fill=TRU, fa=.92); text(c, '100%', x + 26, 776, 60, 760, 'bg0', g)
            rich(c, 'but we had to {y:know the answer already}', x, 925, 42, 900, t, 40.5, .05, .5)
            src(c, 'Fig. 17b, c (one snapshot)  ·  planet: our run', x, 1015, k)


class TheTrial(Scene):
    """The 1948 MRC streptomycin trial (BMJ 2:769). Then our clinic: the same 400 patients, pills redrawn at random; fit 9.72 (se 0.43)."""
    dur = 45.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (9.5, 'impact'), (14.0, 'pop'), (23.5, 'whoosh'), (29.5, 'riser'), (38.0, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'the trial', 'Let chance *decide*')
        out = 1 - ramp(t, 23.0, .7)
        if out > 0:
            with layer(c, out):
                k = window(t, 1.0, 9.0, .7, .5)
                rich(c, 'Can you find the answer', W / 2, 560, 76, 1700, t, 1.0, .06, .5, k, 'center'); rich(c, '{y:without knowing it first?}', W / 2, 670, 76, 1700, t, 2.4, .06, .5, k, 'center')
                k = ramp(t, 9.4, .8)
                text(c, '1948', MX, 520, 170, 300, 'y', k, kind='italic'); text(c, 'a new drug for tuberculosis', MX, 600, 42, 600, 'ink', ramp(t, 11.0, .6)); text(c, 'Medical Research Council, Britain', MX, 655, 30, 500, 'muted', ramp(t, 11.0, .6))
                for i in range(6):
                    ki = ramp(t, 14.0 + i * .22, .6, e_back); op = ramp(t, 17.0 + i * .35, .7, e_io)
                    lab = ('drug', 'bed rest')[(1, 0, 0, 1, 0, 1)[i]]
                    xx, yy = 960 + (i % 3) * 290, 420 + (i // 3) * 290
                    envelope(c, xx, yy, 220, ki, None, op)
                    text(c, lab, xx + 110, yy - 28 * op + 8, 34, 700, TRU if lab == 'drug' else '#6d7690', clamp(op * 2 - 1) * ki, 'center')
                rich(c, 'often called the first modern {y:randomized trial}', MX, 800, 40, 720, t, 19.8, .05, .5)
                tag(c, 'illustration  ·  BMJ 1948; 2: 769', MX, 1015, k)
        k = ramp(t, 23.5, .8)
        if k > 0:
            ax = clinic_axes(); d = cdata(); draw_axes(c, ax, k); m = ramp(t, 29.6, 5.5, e_lin)
            dots(c, ax, k, 1, m)
            fitline(c, ax, d['record']['fit'], REC, k * (1 - .5 * ramp(t, 37, .8)), 1, 6)
            kt = ramp(t, 37.6, 1.6, e_io)
            if kt > 0:
                a0, a1 = d['record']['fit'], d['trial']['fit']; xm = 2.5; y0 = a0[0] * xm + a0[1]; y1 = a1[0] * xm + a1[1]; mm = lerp(a0[0], a1[0], kt); yy = lerp(y0, y1, kt)
                fitline(c, ax, (mm, yy - mm * xm), DIC, 1, 1, 9)
            x = 1330
            for i in range(2):
                roll = clamp((t - 27.5) / 2.5); spin = (1 - roll) * 500; die(c, x + 80 + i * 150, 440, 110, (5, 2)[i] if roll >= 1 else int(t * 12 + i * 2) % 6 + 1, ramp(t, 27.0, .5), spin + (8, -10)[i])
            text(c, 'dice pick the dose', x, 570, 38, 600, DIC, ramp(t, 28.0, .6))
            text(c, 'very sick', x, 650, 30, 600, SICK, ramp(t, 33.0, .6)); text(c, 'at every dose', x + 140, 650, 30, 500, 'ink', ramp(t, 33.0, .6))
            kv = ramp(t, 38.8, .7, e_back)
            text(c, 'almost', x, 750, 34, 500, 'muted', kv); slope_tag(c, x, 860, '+10', 'points a pill', DIC, kv, 120)
            tag(c, MADEUP, MX, 1015, k)


class Shuffle(Scene):
    """Sec. 2.4 with block length 1; Sec. 4.3 (reshuffling an existing record doesn't help); Fig. 17e: 96.6 %."""
    dur = 46.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (5.5, 'draw'), (10.0, 'pop'), (19.0, 'pop'), (28.0, 'whoosh'), (39.0, 'impact')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'the trial', 'Shuffle the *ocean*')
        out = 1 - ramp(t, 27.0, .7)
        if out > 0:
            with layer(c, out):
                X = rdata()['X'][::8, 0][:24]; n = len(X); perm = np.random.default_rng(3).permutation(n); kk = ramp(t, 5.2, 2.6, e_io); kb = ramp(t, 1.5, .7)
                cw = 66; x0 = W / 2 - n * cw / 2; dn = ramp(t, 18.2, .7)
                for i in range(n):
                    xx = lerp(x0 + i * cw, x0 + perm[i] * cw, kk); lift = math.sin(math.pi * kk) * (60 if i % 2 else -60)
                    rrect(c, xx + 4, 390 + lift, cw - 8, 130, 8, fill=xcol(X[i] * 1.2), a=kb * (1 - .6 * dn))
                text(c, 'the ocean’s history' if kk < .5 else 'shuffled', x0, 365, 34, 600, 'muted' if kk < .5 else DIC, kb)
                k = ramp(t, 10.0, .7) * (1 - .0 * dn)
                arrow(c, W / 2, 545, W / 2, 610, 'y', k, 6, head=20)
                rrect(c, W / 2 - 430, 626, 860, 90, 16, fill='panel2', stroke='y', sw=3, a=k); text(c, 'run the air’s equations again', W / 2, 685, 42, 700, 'ink', k, 'center')
                kt = ramp(t, 14.0, .6); arrow(c, W / 2, 730, W / 2, 790, 'y', kt * (1 - dn), 6, head=20); text(c, 'train a new model on what happens', W / 2, 840, 38, 500, 'ink', kt * (1 - dn), 'center')
                if dn > 0:
                    for i in range(3): chartpage(c, 400 + i * 100, 665, .5, dn, 1 + i * 2, (-8, 4, 10)[i], i)
                    text(c, 'shuffling the old charts', 920, 830, 40, 600, 'muted', dn); text(c, 'teaches you nothing new', 920, 884, 40, 400, 'c', ramp(t, 20.5, .6), kind='italic')
                    line(c, 470, 960, 840, 770, 'c', ramp(t, 20.5, .5), 12)
                    text(c, 'the patients have to take the new dose', 920, 950, 34, 600, DIC, ramp(t, 23.8, .6))
                tag(c, 'illustration of Sec. 2.4 and 4.3', MX, 1015, kb)
        k = ramp(t, 27.6, .8)
        if k > 0:
            shufring(c, 480, 640, 290, t, k)
            text(c, 'the ocean jumps at every step', 480, 985, 34, 500, 'muted', ramp(t, 29.5, .6), 'center')
            x = 960
            kk = window(t, 33.0, 60, .6, .5); rich(c, 'the air can’t give away {y:the ocean’s next move}', x, 450, 42, 860, t, 33.0, .05, .5, kk)
            kn = ramp(t, 38.4, .6)
            text(c, '34%', x + 100, 740, 120, 760, S1, kn, 'center'); arrow(c, x + 240, 700, x + 380, 700, 'muted', kn, 7, head=22)
            text(c, '97%', x + 590, 750, 200, 760, DIC, ramp(t, 39.8, .8, e_back), 'center')
            text(c, 'of the correct response, one step later', x, 850, 34, 500, 'muted', kn)
            src(c, 'Fig. 17e (one snapshot)  ·  planet: our run', x, 1015, k)


def _smooth(v, n=9):
    v = np.array(v); p = np.r_[v[:1].repeat(n // 2), v, v[-1:].repeat(n // 2)]; return np.convolve(p, np.ones(n) / n, 'valid')


class SideEffect(Scene):
    """Curves: our re-run (ours_lab.json 'green': region 0 raised by 1 and held; 3 seeds, 1-state). Long run: steps 400-800, % of truth.
    Paper: Fig. S6, shuffled 151 %, standard 60 %."""
    dur = 43.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (14.5, 'draw'), (17.5, 'draw'), (21.0, 'draw'), (28.5, 'impact')]
    N = 80

    def draw(self, c, t):
        hdr(self, c, t, '05', 'the trial', 'The *side effect*', sub='one patch of ocean, held a notch higher')
        L = ldata(); G = np.array(L['green_true']); R = L['runs']; n = self.N; xs = np.arange(1, n + 1)
        ax = Axes(MX + 70, 385, 1030, 495, (0, n), (0, .042)); k = ramp(t, 4.0, .8)
        ax.draw(c, k, [0, 20, 40, 60, 80], [], zero=False, grid=False); text(c, 'steps since the ocean was raised', ax.x + ax.w, ax.y + ax.h + 76, 28, 500, 'muted', k, 'right'); text(c, '↑  how much the air responds', ax.x, ax.y - 18, 28, 500, 'muted', k)
        for y, colr, t0, w, dash, lab, lx, ly in ((G, TRU, 14.6, 7, [16, 11], 'the truth', 0, 0), (R['standard-1state']['green'], S1, 17.4, 6, None, 'ordinary history', 0, 0), (R['shuffle1-1state']['green'], DIC, 21.0, 7, None, 'shuffled ocean', 0, 0)):
            v = np.r_[0, np.array(y)[:n]]; p = ramp(t, t0, 2.6, e_io)
            draw_poly(c, ax.pts(np.arange(n + 1), v), colr, 1, w, prog=p, dash=dash, glow=3 if dash is None else 0)
        x = 1310
        legend_item(c, x, 420, TRU, 'the truth', ramp(t, 14.6, .6), dash=True, size=34); legend_item(c, x, 480, S1, 'trained on history', ramp(t, 17.4, .6), size=34); legend_item(c, x, 540, DIC, 'trained on a shuffled ocean', ramp(t, 21.0, .6), size=34)
        kb = ramp(t, 28.6, .8, e_back)
        text(c, 'about 1½ times', x, 700, 66, 760, DIC, kb); text(c, 'the right response, in the paper', x, 750, 30, 500, 'ink', kb); text(c, '(151%, after hundreds of steps)', x, 792, 26, 500, 'muted', kb)
        text(c, 'why? an open question', x, 880, 40, 400, 'y', ramp(t, 33.0, .7), kind='italic')
        tag(c, 'our small re-run: average of 3 models, one snapshot (its long run: 139%)', MX, 1015, k); src(c, 'Fig. S6', x, 1015, kb)


CO2 = '#b596ff'


class RealTrial(Scene):
    """Clark et al. 2026, arXiv:2606.07928: ACE2-SHiELD vs ACE2S-SHiELD+ under +4 K SST (Fig. 6); random-CO2 runs (Sec. 2.1.3, Fig. 1)."""
    dur = 54.0
    chapter = 5
    cues = [(0.2, 'whoosh'), (13.0, 'pop'), (22.0, 'impact'), (27.0, 'draw'), (35.0, 'pop'), (47.5, 'riser')]

    def draw(self, c, t):
        hdr(self, c, t, '06', 'the real earth', 'A trial inside a *climate model*')
        k = window(t, .6, 12.4, .8, .6)
        if k > 0:
            globe(c, 560, 640, 240, t, k); text(c, 'one Earth, one history', 560, 955, 36, 500, 'muted', k, 'center')
            kk = k * ramp(t, 5.0, .7)
            for i in range(6):
                x, y = 1130 + (i % 3) * 250, 520 + (i // 3) * 250; globe(c, x, y, 92, t * 1.2 + i * 4, kk * ramp(t, 5 + i * .25, .6), (0, .9, .3, .7, 0, 1)[i])
            text(c, 'a climate model built from physics', 1380, 955, 36, 600, 'f', kk, 'center')
            text(c, 'run it as often as you like', 1380, 1000, 30, 400, 'muted', kk, 'center', kind='italic')
        k = ramp(t, 12.8, .8)
        if k <= 0: return
        rnd = ramp(t, 27.2, 1.6, e_io)
        # the two dials over time (illustration)
        ax = Axes(MX + 10, 455, 760, 385, (0, 10), (0, 10)); panel(c, ax.x - 10, ax.y - 20, ax.w + 20, ax.h + 40, k)
        u = np.linspace(.2, 9.8, 240); o = 2 + .55 * u + .25 * np.sin(u * 2.1); both = 1.2 + .57 * u + .15 * np.sin(u * 1.7 + 1)
        steps = np.random.default_rng(8).uniform(.8, 9.2, 16)[np.clip((u / 10 * 16).astype(int), 0, 15)]
        draw_poly(c, ax.pts(u, o), HOT, k, 7, prog=ramp(t, 13.4, 2, e_io)); draw_poly(c, ax.pts(u, lerp(both, steps, rnd)), CO2, k, 6, prog=ramp(t, 14.2, 2, e_io))
        text(c, 'ocean temperature', ax.x, ax.y - 44, 34, 700, HOT, k); text(c, 'carbon dioxide', ax.x + 400, ax.y - 44, 34, 700, CO2, k)
        text(c, 'time →', ax.x + ax.w, ax.y + ax.h + 62, 28, 500, 'muted', k, 'right')
        text(c, 'they rise together' if rnd < .5 else 'drawn at random', ax.x, ax.y + ax.h + 66, 40, 400, 'muted' if rnd < .5 else DIC, k, kind='italic')
        x = 1020
        text(c, 'the test: warm only the ocean, by 4°', x, 412, 36, 600, 'ink', ramp(t, 19.4, .6))
        for (ti, colr, a_, b_, y) in ((22.6, 'c', 'older AI', 'the land gets colder', 450), (34.6, 'f', 'trained with the random runs', 'closely matches the physics model', 640)):
            ki = ramp(t, ti, .8, e_expo)
            if ki > 0:
                with layer(c, ki):
                    panel(c, x, y, 780, 160, 1, stroke=colr); text(c, a_, x + 34, y + 58, 30, 500, 'muted'); text(c, b_, x + 34, y + 118, 46, 700, colr)
        rich(c, 'Somebody {y:ran the experiment}.', x, 870, 48, 780, t, 43.5, .05, .5, 1 - ramp(t, 47.0, .5))
        kq = ramp(t, 47.4, .7)
        text(c, 'How bad is it in today’s models?', x, 866, 40, 600, 'ink', kq); text(c, 'nobody knows yet', x, 920, 44, 400, 'y', ramp(t, 50.0, .6), kind='italic')
        note(c, 'Clark et al. 2026, arXiv:2606.07928 (Fig. 6)  ·  curves: illustration', MX, 1015, k, 17)


class Questions(Scene):
    dur = 20.0
    chapter = 6
    cues = [(0.2, 'whoosh'), (2.5, 'pop'), (10.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '07', 'questions', 'To *think* about')
        question_cards(c, t, [('If the experiments happen inside a physics model with flaws of its own, {y:what does the AI learn?}', 2.5),
                              ('Where else do we ask an AI “what if?”, {y:when all it has seen is “what happened”?}', 10.0)])


class End(Scene):
    dur = 17.0
    fade_out = 2.0
    cues = [(0.2, 'chime'), (14.0, 'outro')]

    def draw(self, c, t):
        k = ramp(t, .2, 1)
        for i in range(5): chartpage(c, 430 + i * 26, 230 - i * 14, 1.1, k, 1 + i, (-7, -3, 1, 4, -2)[i], i)
        kd = ramp(t, 9.0, .6)
        for i in range(2):
            roll = clamp((t - 9.0) / 1.8); die(c, lerp(1750, 1180 + i * 220, e_out(roll)), 470 - 160 * abs(math.sin(roll * 7)) * (1 - roll), 150, (6, 3)[i] if roll >= 1 else int(t * 12 + i * 2) % 6 + 1, kd, (1 - roll) * 600 + (9, -12)[i])
        rich(c, 'Every chart in the hospital, and {y:still no answer}.', W / 2, 810, 46, 1600, t, 2.0, .05, .5, 1, 'center')
        rich(c, 'Sometimes, you have to roll the dice.', W / 2, 875, 46, 1600, t, 9.0, .05, .5, 1, 'center')
        k = ramp(t, 4, .9)
        text(c, CITE, W / 2, 950, 21, 500, 'muted', k, 'center'); text(c, ARXIV + '   ·   an unofficial explainer, not made by the authors', W / 2, 990, 21, 500, 'g', k, 'center', kind='mono')
