"""The mark (Route 1, Fig. 12), the hidden window (Route 2, our analogy), pulled away (Fig. 15), the fixes (Table 1, Fig. 17),
the dice (Sec. 2.4), coupled runs (Fig. 19), the catch (Fig. S6), the real Earth (Sec. 4.2), questions, end."""
from stovekit import *
from scenes1 import swap_chart


class TheMark(Scene):
    dur = 38.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (11.0, 'draw'), (15.0, 'draw'), (26.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'why, part one', 'The ocean leaves a *mark*')
        ka = window(t, .4, 10.8, .8, .6)
        if ka > 0:
            room(c, 420, 320, 1.08, ka, t, .85, .5 + .4 * ramp(t, 1, 6, e_io), look=1)
            rich(c, 'a warm room {y:gives the stove away}', W / 2, 985, 38, 1300, t, 6.0, .05, .5, ka, 'center')
        kb = ramp(t, 11.0, .8)
        if kb > 0:
            d = rdata(); ax = Axes(MX + 60, 380, 1130, 480, (0, 800), (-9, 16))
            line(c, ax.x, ax.y + ax.h, ax.x + ax.w, ax.y + ax.h, 'muted', kb, 2); line(c, ax.x, ax.y, ax.x, ax.y + ax.h, 'muted', kb, 2)
            xs = np.arange(len(d['read_true'])) * 2
            draw_poly(c, ax.pts(xs, d['read_true']), HOT, kb, 6, prog=ramp(t, 11.3, 3, e_io))
            draw_poly(c, ax.pts(xs, d['read_pred']), 'ink', kb, 3.5, prog=ramp(t, 15.5, 3.5, e_io), dash=[12, 9])
            legend_item(c, ax.x + 20, 350, HOT, 'the toy’s ocean (one piece)', ramp(t, 12, .6), size=28)
            legend_item(c, ax.x + 560, 350, 'ink', 'guessed from the air alone', ramp(t, 16, .6), dash=True, size=28)
            text(c, 'time →', ax.x + ax.w, ax.y + ax.h + 40, 24, 500, 'muted', kb, 'right', kind='mono')
            tag(c, 'curves: our run and our simple readout, not the paper’s network', ax.x, 985, kb)
        k = ramp(t, 24.5, .9, e_back)
        if k > 0:
            text(c, '94%', 1560, 560, 170, 760, 'y', k, 'center')
            text(c, 'of the ocean’s ups and downs,', 1560, 620, 29, 500, 'ink', k, 'center')
            text(c, 'read from the blurred air', 1560, 660, 29, 500, 'ink', k, 'center')
            note(c, 'Fig. 12 (one snapshot)', 1560, 705, k, 17, 'muted', 'center')
        text(c, 'the imprint', 1560, 800, 54, 400, 'y', ramp(t, 29.5, .7), 'center', kind='italic')
        rich(c, 'the ocean is {y:old news}', 1560, 880, 36, 600, t, 33.0, .05, .5, 1, 'center')


class HiddenWindow(Scene):
    """Route 2 in pictures: at fixed observed Y, X is a clue about what's hidden (Sec. 3.4.2, Fig. S11). Analogy ours."""
    dur = 52.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (5.5, 'pop'), (20.0, 'pop'), (31.0, 'riser')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'why, part two', 'The window it *can’t see*')
        act = ramp(t, 31.0, 1.0)
        heat = lerp(.95, .35 + .6 * ramp(t, 33.0, 1.5), act)
        temp = lerp(.42, .42 + .48 * ramp(t, 37.0, 4.0, e_io), act)
        draft = ramp(t, 14.0, 1.5) * (1 - act)
        kr = ramp(t, .4, .9) * (1 - ramp(t, 43.0, .8))
        room(c, MX, 320, 1.08, kr, t, heat, temp, draft=draft, window_a=ramp(t, 5.2, .8), hand=window(t, 32.0, 42.5, .8, .5))
        x = 1260
        k = window(t, 9.5, 18.0, .6, .5)
        if k > 0:
            text(c, 'stove:', x, 430, 42, 500, 'muted', k); text(c, 'roaring', x + 180, 430, 48, 700, HOT, k)
            text(c, 'room:', x, 520, 42, 500, 'muted', k); text(c, 'only 18°', x + 180, 520, 48, 700, 'ink', k)
            rich(c, 'so the window is {g:probably open}', x, 640, 40, 540, t, 14.5, .05, .5, k)
        k = window(t, 18.5, 30.6, .6, .5)
        if k > 0:
            text(c, 'at the same reading', x, 410, 30, 500, 'muted', k, kind='mono')
            rich(c, 'a hotter stove is also {y:a clue}', x, 490, 44, 560, t, 19.0, .05, .5, k)
            rich(c, 'stove’s push  −  likely draft', x, 660, 38, 580, t, 23.5, .05, .5, k)
            rich(c, '=  {g:a little warming}', x, 725, 42, 580, t, 25.5, .05, .5, k)
        k = window(t, 31.2, 43.0, .6, .5)
        if k > 0:
            rich(c, 'now {y:you} turn the dial', x, 430, 46, 560, t, 32.0, .05, .5, k)
            rich(c, 'the window hasn’t moved', x, 520, 38, 560, t, 34.0, .05, .5, k)
            rich(c, '{c:much more warming}', x, 680, 48, 560, t, 39.0, .05, .5, k)
        tag(c, ILLUS, MX, 975, kr)
        k = ramp(t, 43.4, .9)
        if k > 0:
            ring(c, 520, 640, 260, 4, k, 0); ring(c, 1400, 640, 260, 4, k, 1)
            arrow(c, 860, 640, 1060, 640, 'muted', k, 5, head=18); text(c, 'blur', 960, 615, 32, 500, 'muted', k, 'center', kind='mono')
            text(c, 'what’s there', 520, 975, 36, 500, 'ink', k, 'center'); text(c, 'what the AI sees', 1400, 975, 36, 500, S1, k, 'center')
            tag(c, 'our run of the toy planet', W - MX, 1020, k, 'right')


class PulledAway(Scene):
    """Fig. 15, Sec. 3.4.3: 97 % -> about 58 % within 1-4 epochs (coarse, 1-state); only the two endpoints are data."""
    dur = 23.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (6.0, 'pop'), (11.5, 'impact')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'why, part two', 'Practice pulled it *away*')
        x0, w, y = MX + 120, 1400, 560
        k = ramp(t, .6, .8)
        line(c, x0, y, x0 + w, y, 'muted', k, 4)
        for v in (0, 50, 100):
            xx = x0 + w * v / 100
            line(c, xx, y - 14, xx, y + 14, 'muted' if v < 100 else 'f', k, 4)
            text(c, f'{v}%', xx, y + 62, 32, 500, 'muted' if v < 100 else 'f', k, 'center', kind='mono')
        text(c, 'correct response', x0 + w, y + 104, 26, 600, 'f', k, 'center')
        v = lerp(97, 58, ramp(t, 11.5, 3.2, e_io)); kb = ramp(t, 6.0, .8, e_back)
        if kb > 0:
            px = x0 + w * v / 100
            if v < 96.5:
                line(c, x0 + w * .97, y, px, y, S1, .5, 12); circle(c, x0 + w * .97, y, 18, stroke=S1, sw=4, a=.8)
            circle(c, px, y, 30 * kb, fill=S1, glow=14)
            text(c, f'about {v:.0f}%', px, y - 62, 64, 760, S1, kb, 'center')
        rich(c, 'the truth made {y:slightly worse forecasts}', W / 2, 800, 48, 1500, t, 17.5, .05, .5, 1, 'center')
        src(c, 'Sec. 3.4.3, Fig. 15 (start and end of the slide)', MX, 1015, k)


class FixesFail(Scene):
    """Table 1 (1-state), Fig. 17b, c."""
    dur = 41.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (4.5, 'pop'), (11.5, 'pop'), (19.0, 'draw'), (32.0, 'pop')]
    ROWS = [('17x more data', '17× longer record'), ('one network for both', 'one model for air and ocean'), ('no feedback (AMIP-style)', 'air can’t push the ocean'),
            ('separate branch for X', 'a separate path for the ocean'), ('only the unexplained part of X', 'show only what’s new in the ocean'),
            ('reweighted loss', 'practice harder on odd cases')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'the fix', 'Six *sensible* ideas')
        T = pdata()['table1']; x0, w = 720, 900
        dim = 1 - .65 * ramp(t, 18.5, .8)
        k = ramp(t, .8, .8)
        line(c, x0, 320, x0, 955, 'muted', k, 2); line(c, x0 + w, 320, x0 + w, 955, 'f', k, 4, dash=[14, 10])
        text(c, 'correct: 100%', x0 + w, 306, 27, 600, 'f', k, 'center')
        kh = ramp(t, 11.5, .7)
        line(c, x0 + w / 2, 320, x0 + w / 2, 955, 'muted', kh, 2.5, dash=[7, 9]); text(c, 'half', x0 + w / 2, 306, 27, 600, 'muted', kh, 'center')
        for i, (key, lab) in enumerate(self.ROWS):
            hbar(c, x0, 336 + i * 68, w, 46, T[key][0], 100, S1, t, (4.5, 6.5, 8.6, 9.0, 9.4, 9.8)[i], lab, dim, size=32, inside=True)
        F = pdata()['fig17']
        hbar(c, x0, 780, w, 58, F['known_plus_X'][0], 100, 'y', t, 26.0, None, size=40, inside=True)
        hbar(c, x0, 872, w, 58, F['known'][0], 100, 'f', t, 33.0, None, size=42)
        text(c, 'a perfect helper, ocean in view', x0 - 24, 820, 27, 600, 'y', ramp(t, 18.8, .7), 'right')
        text(c, 'a perfect helper, ocean hidden', x0 - 24, 912, 27, 600, 'f', ramp(t, 32.0, .7), 'right')
        src(c, 'Table 1, Fig. 17 (one snapshot)', MX, 1015, k)


class Dice(Scene):
    dur = 46.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (4.0, 'pop'), (20.0, 'draw'), (30.0, 'pop'), (34.0, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'the fix', 'Roll the *dice*')
        ka = window(t, .4, 19.6, .8, .6)
        if ka > 0:
            rng = np.random.default_rng(int(t * 1.0)); h = float(rng.random()); tt = .5 + .12 * math.sin(t * .9)
            room(c, 420, 320, 1.08, ka, t, h if t > 3.5 else .5, tt, draft=.6, window_a=1, dice=ramp(t, 3.5, .6), look=lerp(1, -1, ramp(t, 16.5, .8)))
            tag(c, ILLUS, 420, 975, ka)
            rich(c, 'now you {y:have to look at the stove}', W / 2, 1000, 38, 1300, t, 16.5, .05, .5, ka, 'center')
        kb = window(t, 20.0, 29.2, .7, .6)
        if kb > 0:
            X = rdata()['X'][::8, 0][:24]; n = len(X); perm = np.random.default_rng(3).permutation(n); kk = ramp(t, 22.0, 2.4, e_io)
            cw = 62; x0 = W / 2 - n * cw / 2
            for i in range(n):
                xx = lerp(x0 + i * cw, x0 + perm[i] * cw, kk); lift = math.sin(math.pi * kk) * (60 if i % 2 else -60)
                rrect(c, xx + 4, 430 + lift, cw - 8, 150, 8, fill=xcol(X[i] * 1.2), a=kb)
            text(c, 'the ocean’s history, one moment per card', x0, 400, 30, 500, 'muted', kb * (1 - kk))
            text(c, 'shuffled', x0, 400, 34, 600, DIC, kb * kk)
            arrow(c, W / 2, 610, W / 2, 680, 'y', kb * ramp(t, 25, .6), 6, head=20)
            text(c, 're-run the air’s equations, then train on the new record', W / 2, 750, 40, 500, 'ink', kb * ramp(t, 25.2, .6), 'center')
            tag(c, 'illustration of Sec. 2.4', MX, 1015, kb)
        kc = ramp(t, 29.6, .8)
        if kc > 0:
            ax = swap_chart(c, t, 29.0, 29.0, 34.5, a=kc, x=MX + 90, w=1020, h=500, y=370, t_old=26.0)
            legend_item(c, 925, 385, 'ink', 'truth after the swap', kc, dash=True, size=25)
            legend_item(c, 925, 425, S1, 'trained on history', kc, size=25); legend_item(c, 925, 465, DIC, 'trained on dice', ramp(t, 34.5, .6), size=25)
            text(c, '34%', 1400, 560, 80, 700, S1, kc, 'center'); arrow(c, 1490, 535, 1560, 535, 'muted', kc, 5, head=16)
            text(c, '97%', 1690, 560, 120, 760, DIC, ramp(t, 31.0, .8, e_back), 'center')
            text(c, 'of the correct response, one step later', 1560, 630, 27, 500, 'muted', kc, 'center')
            rich(c, 'you can’t shuffle {y:real history}', 1560, 780, 40, 620, t, 39.2, .05, .5, 1, 'center')
            src(c, 'Fig. 17e, Fig. 9b (one snapshot)', MX, 1015, kc)


class Coupled(Scene):
    """Fig. 19a-c: 2-state emulators coupled both ways to the X equations."""
    dur = 24.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (8.0, 'pop'), (11.0, 'impact'), (17.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'the fix', 'When both sides *push back*')
        F = fig19(); w, h, y = 500, 520, 360
        for i, (key, lab, colr, ti) in enumerate((('truth', 'the true planet', 'ink', 7.8), ('standard', 'trained on history', S2, 11.0), ('shuffled', 'trained on dice', DIC, 17.5))):
            k = ramp(t, ti, .8)
            if k <= 0:
                continue
            x = MX + 20 + i * (w + 80); ax = Axes(x, y, w, h, (-13, 19), (-1.45, 2.45))
            panel(c, x, y, w, h, k)
            for b in np.arange(0.05, 1.0, .1):
                P = [ax.px(q[0], q[1]) for q in F[key] if b - .05 <= q[2] < b + .05]
                p = paint(mix('#4a5f9a', '#f7e3b0', b * 1.15), k)
                for X, Y in P:
                    c.drawRect(skia.Rect.MakeXYWH(float(X) - 3.4, float(Y) - 3.6, 6.8, 7.2), p)
            for v in (-.35, .66):
                _, Y = ax.px(0, v); line(c, x, Y, x + w, Y, 'muted', k * .8, 1.6, dash=[8, 8])
            text(c, lab, x + w / 2, y - 18, 32, 600, colr, k, 'center')
            text(c, 'ocean →', x + w, y + h + 34, 22, 500, 'muted', k, 'right', kind='mono')
            text(c, 'air ↑', x + 12, y + 32, 22, 500, 'muted', k, kind='mono')
        k = window(t, .8, 7.6, .6, .5)
        if k > 0:
            ring(c, W / 2, 630, 290, t, k, 1, pushes=1)
        tag(c, 'bright = often visited  ·  dashed = the range of the air in the true run', MX + 20, 965, ramp(t, 8.5, .8))
        src(c, 'Fig. 19a–c, redrawn (two snapshots)', MX + 20, 1010, ramp(t, 8, .8))


LAB_B = (1, 5, 20, 40, 100, 200)


class TheCatch(Scene):
    """Fig. S6 printed labels, coarse emulators: first step -> equilibrated, % of truth. Then our re-run (lab/l96_lab.py):
    1-state, the ocean's history shuffled in pieces of B steps, 3 seeds each (dots)."""
    dur = 44.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (9.0, 'draw'), (18.0, 'impact'), (30.0, 'draw'), (34.0, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'the fix', 'The *catch*', sub='one patch of ocean, held one notch higher')
        if t > 24.2:
            self.ours(c, t)
        out = 1 - ramp(t, 24.0, .7)
        if out <= 0:
            return
        with layer(c, out):
            self.paper(c, t)

    def ours(self, c, t):
        R = [ldata()['runs'][f'shuffle{b}-1state'] for b in LAB_B]; k = ramp(t, 24.8, .8)
        ax = Axes(MX + 110, 350, 1060, 500, (-.4, 5.4), (0, 165)); n = np.arange(6.0)
        ax.draw(c, k, [], [0, 50, 100, 150], fmt='{:.0f}%', zero=False, grid=False)
        x0, y1 = (float(v) for v in ax.px(-.4, 100)); line(c, x0, y1, ax.x + ax.w, y1, 'f', k, 4, dash=[14, 10])
        text(c, 'true response', float(ax.px(.25, 0)[0]), y1 - 14, 26, 600, 'f', k)
        for i, b in enumerate(LAB_B):
            kb = k if i == 0 else ramp(t, 29.5 + .15 * i, .6)
            text(c, str(b), float(ax.px(i, 0)[0]), ax.y + ax.h + 42, 28, 500, 'ink', kb, 'center', kind='mono')
        text(c, 'length of each shuffled piece of ocean history, in steps', ax.x + ax.w / 2, ax.y + ax.h + 88, 27, 500, 'muted', ramp(t, 29.5, .8), 'center')
        for key, seeds, colr, t1 in (('equil', 'equil_seeds', DIC, 30.5), ('R', 'R', S1, 33.5)):
            v = [float(np.mean(r[key])) for r in R]
            draw_poly(c, ax.pts(n, v), colr, k, 6, prog=ramp(t, t1, 2.4, e_io))
            for i, r in enumerate(R):
                ki = k if i == 0 else ramp(t, t1 + .45 * i, .4)
                for s in r[seeds]:
                    X, Y = ax.px(i, s); circle(c, float(X), float(Y), 5, fill=colr, a=ki * .45)
                X, Y = ax.px(i, v[i]); circle(c, float(X), float(Y), 12, fill=colr, a=ki)
        x = 1370
        text(c, 'after hundreds of steps', x, 420, 33, 600, DIC, k); text(c, '139%  →  96%', x, 470, 36, 700, DIC, ramp(t, 32.5, .7))
        text(c, 'first step', x, 600, 33, 600, S1, k); text(c, '96%  →  47%', x, 650, 36, 700, S1, ramp(t, 35.5, .7))
        rich(c, 'no setting {y:got both right}', x, 770, 36, 460, t, 37.0, .05, .5)
        tag(c, 'our small re-run, one snapshot: 3 runs per setting (small dots), noisy in the long run', MX, 1015, k)

    def paper(self, c, t):
        S = pdata()['figS6']; x0, w, vmax = 640, 1060, 165
        px = lambda v: x0 + w * v / vmax
        k = ramp(t, 1.5, .8)
        line(c, x0, 380, x0, 800, 'muted', k, 2); line(c, px(100), 380, px(100), 800, 'f', k, 4, dash=[14, 10])
        text(c, 'true response', px(100), 362, 28, 600, 'f', k, 'center')
        rows = (('std1', 'one snapshot', S1, 4.0, 9.5), ('std2', 'two snapshots', S2, 4.4, 10.5), ('shuf1', 'one snapshot, dice', DIC, 16.5, 19.0), ('shuf2', 'two snapshots, dice', DIC, 16.9, 20.0))
        for i, (key, lab, colr, t0, t1) in enumerate(rows):
            yy = 440 + i * 100; ka, kb = ramp(t, t0, .7), ramp(t, t1, 1.8, e_io)
            if ka <= 0:
                continue
            a0, a1 = S[key]; v = lerp(a0, a1, kb)
            text(c, lab, x0 - 26, yy + 10, 30, 500, 'ink', ka, 'right')
            line(c, px(a0), yy, px(v), yy, colr, ka * .8, 8); circle(c, px(a0), yy, 15, stroke=colr, sw=5, a=ka)
            if kb > 0: circle(c, px(v), yy, 18, fill=colr, a=ka, glow=8)
            text(c, f'{v:.0f}%', px(v) + 32, yy + 14, 40, 700, colr, ka * (1 if kb > 0 else .9))
        circle(c, x0 + 20, 852, 11, stroke='muted', sw=4, a=k); text(c, 'first step', x0 + 44, 862, 26, 500, 'muted', k)
        circle(c, x0 + 230, 852, 13, fill='muted', a=k); text(c, 'after hundreds of steps', x0 + 254, 862, 26, 500, 'muted', k)
        src(c, 'Fig. S6', MX, 1015, k)


class RealModels(Scene):
    dur = 37.0
    chapter = 5
    cues = [(0.2, 'whoosh'), (11.5, 'pop'), (16.0, 'pop'), (20.0, 'pop')]
    CARDS = [(11.8, 'c', 'weak El Niño', 'an AI atmosphere coupled to a full ocean model', 'Antonio et al. 2026'),
             (17.5, 'c', 'too little warming', 'several AI atmospheres, given a warmer ocean', 'Henn et al. 2026'),
             (21.0, 'f', 'surface warming matched', 'NeuralGCM, which keeps physics inside', 'Henn et al. 2026')]

    def draw(self, c, t):
        hdr(self, c, t, '06', 'the real world', 'And the *real* Earth?')
        k = window(t, .6, 11.2, .8, .6)
        if k > 0:
            ring(c, 560, 630, 260, t, k, 0); globe(c, 1360, 630, 240, t, k)
            text(c, '?', 960, 680, 150, 300, 'y', k, 'center', kind='italic')
            text(c, 'toy planet', 560, 970, 34, 500, 'muted', k, 'center'); text(c, 'Earth', 1360, 970, 34, 500, 'muted', k, 'center')
        for i, (ti, colr, big, small, ref) in enumerate(self.CARDS):
            ki = ramp(t, ti, .8, e_expo)
            if ki > 0:
                x = MX + i * 570
                with layer(c, ki):
                    with xform(c, 0, (1 - ki) * 30):
                        panel(c, x, 350, 540, 300, stroke=colr); line(c, x + 30, 351, x + 150, 351, colr, 1, 5, cap='butt')
                        rich(c, '{%s:%s}' % (colr, big), x + 32, 435, 42, 490); rich(c, small, x + 32, 520, 32, 480)
                        note(c, ref, x + 32, 620, 1, 19)
        text(c, 'signs that fit, not proof', MX, 710, 30, 400, 'muted', ramp(t, 23.0, .7), kind='italic')
        rich(c, 'Any of them {y:could} have it. The usual tests wouldn’t show it.', MX, 850, 46, 1650, t, 29.5, .05, .5)
        note(c, 'as cited in Sec. 4.2  ·  arXiv:2612.03601', MX, 1015, ramp(t, 13, .8), 17)


class Questions(Scene):
    dur = 20.0
    chapter = 6
    cues = [(0.2, 'whoosh'), (2.5, 'pop'), (9.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '07', 'questions', 'To *think* about')
        question_cards(c, t, [('Near-perfect predictions, wrong what-ifs. {y:Has it learned how the world works?}', 2.5),
                              ('Only a handful of experiments on a climate model: {y:which dial would you touch first?}', 9.5)])


class End(Scene):
    dur = 17.0
    fade_out = 2.0
    cues = [(0.2, 'chime'), (14.0, 'outro')]

    def draw(self, c, t):
        room(c, 460, 150, 1.0, ramp(t, .2, 1), t, .8, .6, look=lerp(1, -1, ramp(t, 9.0, .9, e_io)))
        rich(c, 'A superb forecaster can be a {y:poor laboratory}.', W / 2, 810, 48, 1600, t, 2.0, .05, .5, 1, 'center')
        rich(c, 'Make it turn around, and look at the stove.', W / 2, 875, 40, 1600, t, 9.0, .05, .5, 1, 'center')
        k = ramp(t, 4, .9)
        text(c, CITE, W / 2, 950, 21, 500, 'muted', k, 'center'); text(c, ARXIV + '   ·   an unofficial explainer, not made by the authors', W / 2, 990, 21, 500, 'g', k, 'center', kind='mono')
