"""Cold open, title, the room (analogy), the toy planet (Sec. 2.1, Fig. 2; our own run), the usual exam (Fig. 5),
the poke (Fig. 7), the swap (Fig. 9)."""
from stovekit import *


class ColdOpen(Scene):
    dur = 35.0
    fade_in = 0.8
    cues = [(0.4, 'whoosh_soft'), (14.5, 'pop'), (28.5, 'riser')]

    def draw(self, c, t):
        k = ramp(t, 0.2, 1.2)
        wk = ramp(t, 14.5, 1.5)
        globe(c, 620, 470, 290, t, k, wk)
        # snapshots stepping forward
        for i in range(4):
            ki = window(t, 4.5 + i * 1.5, 13.0, 0.6, 1.0)
            if ki > 0:
                x = 1070 + i * 200
                globe(c, x, 470, 74, t * 1.0 + i * 5, ki)
                arrow(c, x - 122, 470, x - 86, 470, 'y', ki, 4, head=13)
                text(c, f'+{(i + 1) * 6} h', x, 590, 26, 500, 'muted', ki, 'center', kind='mono')
        # the hand on the dial, and the question mark over the air
        if wk > 0:
            arrow(c, 560, 900, 590, 560, 'y', wk, 8, head=26, prog=wk, glow=8)
            text(c, 'warm the ocean', 560, 945, 34, 600, 'y', wk, 'center')
        k3 = ramp(t, 17.0, 0.8)
        if k3 > 0:
            rich(c, 'and watch what {y:the air} does', 1060, 400, 52, 760, t, 17.0, 0.05, 0.5, window(t, 17.0, 20.2, .5, .5))
        k4 = window(t, 20.8, 28.3, 0.6, 0.5)
        if k4 > 0:
            rich(c, '{f:forecasts beautifully}', 1060, 400, 56, 780, t, 21.8, 0.05, 0.5, k4)
            rich(c, '{c:hardly listens to the ocean}', 1060, 500, 56, 800, t, 25.0, 0.05, 0.5, k4)
        rich(c, 'Right about what comes next,', 1040, 400, 54, 820, t, 28.7, 0.05, 0.5)
        rich(c, 'wrong about what {y:causes} it?', 1040, 480, 54, 820, t, 31.0, 0.05, 0.5)
        tag(c, 'illustration', W - MX, 1000, k, 'right')


class Title(TitleCard):
    dur = 9.0


class TheRoom(Scene):
    """Our analogy. Predict, compare, adjust = one-step training (Sec. 2.2)."""
    dur = 46.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (7.5, 'pop'), (23.0, 'pop'), (30.5, 'riser')]

    def draw(self, c, t):
        hdr(self, c, t, '01', 'the room', 'A room, a stove, and a *guesser*')
        heat = 0.55 + 0.2 * math.sin(t * 0.22)
        temp = 0.5 + 0.17 * math.sin(t * 0.22 - 0.8)
        room(c, MX, 320, 1.08, ramp(t, 0.4, 1.0), t, heat, temp, body=ramp(t, 7.2, .8), hand=ramp(t, 32.5, .9))
        x = 1290
        if t < 23.6:
            for i, (s, ti) in enumerate((('guess', 11.0), ('check', 12.0), ('adjust', 13.0))):
                ki = window(t, ti, 23.0, 0.5, 0.5)
                yy = 420 + i * 130
                if ki > 0:
                    panel(c, x, yy - 60, 420, 96, ki, stroke='y' if int((t - 14) * 1.6) % 3 == i and t > 14 else 'line')
                    text(c, s, x + 210, yy + 2, 42, 500, 'ink', ki, 'center')
            n = int(clamp((t - 14) / 7) ** 2 * 9000)
            kn = window(t, 14.0, 23.0, .5, .5)
            if kn > 0:
                text(c, f'{n:,} times', x + 210, 830, 34, 600, 'y', kn, 'center', kind='mono')
        k = window(t, 23.2, 36.0, .6, .5)
        if k > 0:
            text(c, 'room', x, 440, 50, 500, 'ink', k); text(c, '=  atmosphere', x + 170, 440, 50, 500, 'g', k)
            text(c, 'stove', x, 540, 50, 500, 'ink', k); text(c, '=  ocean', x + 170, 540, 50, 500, HOT, k)
            rich(c, 'What if {y:I} turn it up?', x, 700, 46, 560, t, 32.5, .05, .5, k)
        k = ramp(t, 36.3, .7)
        if k > 0:
            panel(c, x - 20, 380, 520, 190, k, stroke='f')
            text(c, 'watching', x + 12, 445, 44, 400, 'f', k, kind='italic'); text(c, 'what happens next?', x + 12, 510, 34, 500, 'ink', k)
        k = ramp(t, 39.0, .7)
        if k > 0:
            panel(c, x - 20, 610, 520, 190, k, stroke='y')
            text(c, 'acting', x + 12, 675, 44, 400, 'y', k, kind='italic'); text(c, 'what if I change it?', x + 12, 740, 34, 500, 'ink', k)
        tag(c, ILLUS, MX, 975, ramp(t, 1, .8))


class ToyPlanet(Scene):
    """Sec. 2.1, Eqs. 1-2, Fig. 2: 8 X, 256 y, averaged in groups of 4. The moving states are our own run."""
    dur = 45.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (11.0, 'pop'), (14.5, 'draw'), (24.0, 'pop'), (29.5, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '02', 'the toy planet', 'A planet with an *answer key*', sub='two-scale Lorenz-96')
        blur = ramp(t, 31.0, 1.6, e_io)
        k = window(t, .3, 6.0, .7, .6)
        if k > 0:
            globe(c, 560, 660, 250, t, k, ramp(t, 1.8, .8) * (1 - ramp(t, 3.2, .8)))
            for i, (w, ti) in enumerate((('nudge', 1.6), ('rewind', 2.6), ('compare', 3.5))):
                ki = k * ramp(t, ti, .5); n = text(c, w, 1120, 520 + i * 130, 64, 600, 'ink', ki)
                line(c, 1110, 500 + i * 130, 1110 + (n + 20) * ramp(t, ti + .4, .4), 500 + i * 130, 'c', ki, 7)
            tag(c, 'illustration', MX, 1010, k)
        k = window(t, 6.2, 10.8, .7, .5)
        if k > 0:
            ring(c, 560, 660, 285, t, k, air=0, ghost=1)
            text(c, 'a toy planet', 1120, 590, 60, 400, 'y', k, kind='italic')
            text(c, 'equations from Edward Lorenz', 1120, 660, 36, 500, 'ink', k * ramp(t, 7.4, .6))
        pk = window(t, 22.5, 29.2, .6, .6) * (0.6 + 0.4 * math.sin(t * 4))
        ring(c, 560, 660, 285, t, ramp(t, .4, 1), blur, air=ramp(t, 14.5, 2.5, e_io), ocean=ramp(t, 10.6, 1.8, e_lin), poke=pk,
             pushes=window(t, 18.0, 29.0, .6, .6))
        x = 1120
        k = ramp(t, 11.0, .7)
        if k > 0:
            circle(c, x + 14, 396, 14, fill=HOT, a=k); text(c, '8 slow numbers: the ocean', x + 50, 408, 36, 500, 'ink', k)
            circle(c, x + 64, 450, 9, fill=COLD, a=k); text(c, 'low', x + 84, 458, 24, 500, 'muted', k)
            circle(c, x + 160, 450, 9, fill=HOT, a=k); text(c, 'high', x + 180, 458, 24, 500, 'muted', k)
        k = ramp(t, 14.5, .7)
        if k > 0:
            rng = np.random.default_rng(4)
            draw_poly(c, [(x + i * 2.4, 510 + 11 * rng.standard_normal()) for i in range(13)], 'ink', k, 3)
            text(c, '256 fast numbers: the air', x + 50, 522, 36, 500, 'ink', k)
        k = ramp(t, 22.5, .7)
        if k > 0:
            panel(c, x - 10, 580, 640, 120, k, stroke='y')
            rich(c, 'nudge one piece → {y:compute} the answer', x + 22, 652, 29, 600, t, 23.0, .03, .4)
        k = ramp(t, 30.0, .7)
        if k > 0:
            text(c, 'the AI’s view: averaged in fours', x, 780, 36, 500, S1, k)
            text(c, 'the finest details are hidden', x, 828, 30, 400, 'muted', k)
        k = ramp(t, 38.3, .7)
        if k > 0:
            rich(c, 'air now + ocean now → {y:air, one step later}', x, 915, 35, 720, t, 38.5, .04, .5)
        tag(c, 'our run of the paper’s equations (Sec. 2.1)', MX, 1010, ramp(t, 11, .8))


class PassesTests(Scene):
    """Fig. 5a printed labels: mean squared error, % of Y variance."""
    dur = 33.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (5.5, 'pop'), (9.0, 'pop'), (19.0, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '02', 'the toy planet', 'The usual *exam*', sub='squared error after one step, % of the air’s variance  (smaller is better)')
        f = pdata()['fig5']['coarse_1step']
        base, hh, vmax = 880, 470, 3.5
        line(c, MX, base, 1200, base, 'muted', ramp(t, .5, .8), 2)
        def bar(x, v, colr, ti, lab, outline=False):
            k = ramp(t, ti, .9, e_out)
            if k <= 0: return
            h = hh * v / vmax * k
            rrect(c, x, base - h, 180, h, 5, fill=colr, a=k, fa=k * (.28 if outline else .92))
            if outline: rrect(c, x, base - h, 180, h, 5, stroke=colr, sw=4, a=k)
            text(c, f'{v:.2f}', x + 90, base - h - 16, 34, 700, colr, k, 'center')
            text(c, lab, x + 90, base + 38, 25, 500, 'ink' if not outline else 'muted', k, 'center')
        bar(200, f['s1'], S1, 5.5, 'sees the ocean'); bar(400, f['s1_noX'], S1, 19.5, 'never sees it', True)
        bar(760, f['s2'], S2, 9.0, 'sees the ocean'); bar(960, f['s2_noX'], S2, 20.5, 'never sees it', True)
        text(c, 'one snapshot', 390, base + 86, 32, 600, S1, ramp(t, 5.5, .6), 'center')
        text(c, 'two snapshots', 950, base + 86, 32, 600, S2, ramp(t, 9.0, .6), 'center')
        kg = ramp(t, 17.0, 1.2)
        ring(c, 1530, 560, 225, t, ramp(t, 3.0, .8), 1, ghost=kg)
        text(c, 'what the model is shown', 1530, 872, 26, 500, 'muted', ramp(t, 3.0, .8) * (1 - kg), 'center')
        text(c, 'ocean hidden', 1530, 872, 34, 600, 'y', kg, 'center')
        rich(c, 'Throw away the driver, {y:and hardly notice?}', 1530, 925, 34, 460, t, 25.2, .04, .5, 1, 'center')
        src(c, 'Fig. 5a', MX, 1015, ramp(t, 3, .8))


class ThePoke(Scene):
    """Table 1 / Fig. 7: 34.0 and 11.5; sweeps all below half (coarse view)."""
    dur = 34.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (3.0, 'pop'), (12.5, 'pop'), (16.5, 'impact')]

    def draw(self, c, t):
        hdr(self, c, t, '03', 'the poke', 'Nudge the ocean, *hold* the air')
        pk = ramp(t, 2.5, .6) * (0.65 + 0.35 * math.sin(t * 3.5))
        ring(c, 430, 630, 265, 4.0, ramp(t, .4, .9), 1, poke=pk)
        arrow(c, 430, 285, 430, 345, 'y', ramp(t, 2.5, .6), 7, head=20, glow=6)
        x0, w, vmax = 1040, 600, 100
        xk = x0 + w
        k = ramp(t, 9.0, .8)
        if k > 0:
            line(c, xk, 360, xk, 930, 'f', k, 4, dash=[14, 10]); line(c, x0, 360, x0, 930, 'muted', k, 2)
            text(c, 'correct response: 100%', xk + 20, 345, 28, 600, 'f', k, 'right')
        hbar(c, x0, 395, w, 84, 34.0, vmax, S1, t, 12.5, 'one snapshot', size=52)
        hbar(c, x0, 510, w, 84, 11.5, vmax, S2, t, 16.5, 'two snapshots', fmt='{:.1f}%', size=52)
        rich(c, 'better forecaster, {y:worse experimenter}', x0 + 24, 652, 32, 660, t, 23.2, .05, .5)
        F = pdata()['fig7']
        for i, (key, lab) in enumerate((('cnn_sweep', 'same design, resized'), ('transformer', 'transformers'), ('fno', 'Fourier networks'))):
            ki = ramp(t, 27.0 + i * .5, .6)
            yy = 735 + i * 68
            if ki > 0:
                text(c, lab, x0 - 24, yy + 8, 25, 500, 'ink', ki, 'right')
                line(c, x0, yy, xk, yy, 'line', ki, 1.5)
                circle(c, x0 + w * F[key][0] / 100, yy, 13, fill=S1, a=ki); circle(c, x0 + w * F[key][1] / 100, yy, 13, fill=S2, a=ki)
        k = ramp(t, 27.5, .6)
        if k > 0:
            line(c, x0 + w / 2, 690, x0 + w / 2, 920, 'muted', k * .8, 2, dash=[6, 8]); text(c, 'half', x0 + w / 2 + 10, 918, 24, 500, 'muted', k, kind='mono')
            text(c, 'causal collapse', 430, 975, 48, 400, 'y', ramp(t, 30.0, .7), 'center', kind='italic')
        src(c, 'Table 1, Fig. 7 (models that see the blurred air)', W - MX, 1015, ramp(t, 9, .8), 'right')


def swap_chart(c, t, t_truth, t_std, t_shuf=None, a=1.0, x=MX + 90, y=350, w=1500, h=540, t_old=0.5):
    """Fig. 9b, redrawn (means of 492 swaps; 1-state emulators)."""
    f = pdata()['fig9']
    ax = Axes(x, y, w, h, (-40, 200), (-0.23, 0.34))
    ax.draw(c, a, [0, 50, 100, 150, 200], [], zero=False, grid=False)
    X0, _ = ax.px(0, 0)
    c.drawRect(skia.Rect.MakeLTRB(x, y, float(X0), y + h), paint('panel2', a * .6))
    line(c, X0, y - 10, X0, y + h, 'y', a * ramp(t, t_old + 2.0, .6), 3)
    text(c, 'swap', float(X0) + 12, y + 6, 28, 600, 'y', a * ramp(t, t_old + 2.0, .6))
    text(c, 'steps after the swap', x + w, y + h + 76, 24, 500, 'muted', a, 'right', kind='mono')
    text(c, 'air', x - 22, y + h / 2, 26, 500, 'muted', a, 'right', kind='mono')
    def cv(key, colr, ti, d, lw, dash=None, al=1.0):
        p = np.array(f[key]); pr = ramp(t, ti, d, e_io)
        if pr > 0: draw_poly(c, ax.pts(p[:, 0], p[:, 1]), colr, a * al, lw, prog=pr, dash=dash)
    cv('Y_truth_noswap', 'muted', t_old, 2.0, 3, al=.75)
    cv('Y_truth_swap', 'ink', t_truth, 2.6, 5, [14, 10])
    cv('Y_standard', S1, t_std, 4.0, 6)
    if t_shuf is not None: cv('Y_shuffled', DIC, t_shuf, 3.0, 6)
    return ax


class TheSwap(Scene):
    dur = 24.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (5.0, 'impact'), (8.5, 'draw'), (13.0, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '03', 'the poke', 'Swap the *whole ocean*')
        ax = swap_chart(c, t, 8.5, 13.0, a=ramp(t, .5, .8), t_old=2.0)
        k = ramp(t, 16.5, .8)
        if k > 0:
            a0, a1 = float(ax.px(0, 0)[0]), float(ax.px(50, 0)[0])
            rrect(c, a0, 350, a1 - a0, 540, 0, fill=S1, fa=.13 * k)
            text(c, '~50 steps', (a0 + a1) / 2, 870, 36, 700, S1, k, 'center')
        legend_item(c, 1230, 388, 'muted', 'truth, if nothing had changed', ramp(t, 3, .6), size=26)
        legend_item(c, 1230, 430, 'ink', 'truth after the swap', ramp(t, 9, .6), dash=True, size=26)
        legend_item(c, 1230, 472, S1, 'the model (one snapshot)', ramp(t, 13.5, .6), size=26)
        src(c, 'Fig. 9b, redrawn (mean of 492 swaps)', MX, 1015, ramp(t, 2, .8))
