"""Switched off, loose ends, zero is not neutral, our guess, non-meteorological, what would settle it, questions, end
(arXiv:2611.25119v1 Figs. 1, 5, 6, §3.1, §6, App. C). Bars of global means are typed from Fig. 6; the activation
histogram is an illustration; our guess and our suggestions are labelled ours."""
from meshkit import *

# Fig. 6 global-mean added z500 error (m) at +48 h, feature removed
FIG6 = [(2954, 1.98), (2075, 0.07), (407, 0.26), (2585, 0.36), (2989, 0.17), (3535, -0.09)]
# fig1.png: panels a+b of Fig. 1 (fractions of the render)
F1_AB = (0.02, 0.04, 0.67, 0.60)
F5_BARS_2954 = (0.515, 0.050, 0.850, 0.196)
F5_BARS_2585 = (0.515, 0.452, 0.850, 0.590)
F6_HEAT_2954 = (0.545, 0.118, 0.818, 0.222)

# ======================================================================= SWITCHED OFF
class SwitchedOff(Scene):
    """App. C (set to zero, +48 h, six 2020 starts outside training), Fig. 1 / §3.1 (+1.50 m = 19 %; 3404 +0.00 m),
    Fig. 5 (2954: z500 ~ +19 %, MSLP ~ +25 %, others ~1-2 %), Fig. 6 (global means)."""
    dur = 42.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (11.0, 'pop'), (21.0, 'pop'), (27.5, 'draw'), (34.0, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'switched off', 'Remove one, and the forecast *slips*', sub='each feature set to zero at every step of a 48-hour forecast')
        # left: Fig. 1 a+b, then the Fig. 6 bar chart
        ka = window(t, 0.6, 33.4, 0.8, 0.6)
        fw, fh = figcard(c, 'fig1', MX + 30, 330, 820, ka, 'Fig. 1a, 1b', k=ka, src=F1_AB)
        if ka > 0:
            # highlight panels a and b
            ha = window(t, 11.0, 20.5, 0.4, 0.4)
            rrect(c, MX + 24, 324, fw / 2 + 6, fh + 12, 12, stroke='y', sw=3, a=ka * ha)
            hb = window(t, 21.0, 27.0, 0.4, 0.4)
            rrect(c, MX + 30 + fw / 2, 324, fw / 2 + 6, fh + 12, 12, stroke='muted', sw=3, a=ka * hb)
        kb = ramp(t, 34.0, 0.8)
        if kb > 0:
            ax = Axes(MX + 140, 360, 700, 470, (-0.5, 5.5), (-0.3, 2.2))
            ax.draw(c, kb, [], [0, 1, 2], fmt='{:g}', grid=True)
            text(c, 'added 500 hPa height error, m', MX + 30, 340, 20, 500, 'muted', kb, kind='mono')
            for i, (f, v) in enumerate(FIG6):
                X, Y0 = ax.px(i, 0)
                _, Y1 = ax.px(i, v * ramp(t, 34.3 + 0.12 * i, 0.8, e_expo))
                colr = 'y' if f == 2954 else 'muted'
                rrect(c, X - 40, min(Y0, Y1), 80, abs(Y1 - Y0) + 0.01, 5, fill=colr, fa=0.8 * kb)
                text(c, f'{v:+.2f}', X, min(Y0, Y1) - 12 if v >= 0 else Y0 + abs(Y1 - Y0) + 30, 22, 600, colr, kb, 'center', kind='mono')
                text(c, str(f), X, ax.y + ax.h + 40, 20, 500, 'muted', kb, 'center', kind='mono')
            note(c, 'feature', MX + 140, ax.y + ax.h + 74, kb, 16)
            src(c, 'Fig. 6, global means', MX + 30, 990, kb)
        # right column
        x0 = 1040
        kr = window(t, 0.6, 27.0, 0.8, 0.5)
        if kr > 0:
            for i, s in enumerate(['set to zero at every step', '48-hour forecasts', 'six start dates in 2020']):
                text(c, s, x0, 360 + i * 46, 26, 500, 'ink', kr * ramp(t, 1.5 + 0.6 * i, 0.6), kind='mono')
            stat(c, x0, 640, '+1.5 m', '500 hPa height error, global, at 48 h', 'y', kr * ramp(t, 11.0, 0.8, e_expo), 86)
            rich(c, '= {y:19%} of the error it started with', x0, 760, 32, 760, t, 13.5, 0.04, 0.5, kr)
            stat(c, x0, 900, '+0.00 m', 'a fixed land pattern, similar coverage', 'muted', kr * ramp(t, 21.0, 0.8, e_expo), 70)
        kf = ramp(t, 27.5, 0.8)
        if kf > 0:
            figcard(c, 'fig5', x0, 340, 600, kf, 'Fig. 5, feature 2954 vs its matched control', k=kf, src=F5_BARS_2954)
            rich(c, 'Height {y:+19%}, sea-level pressure {y:+25%}. Temperature, wind, moisture: about {m:1-2%}.', x0, 800,
                 28, 760, t, 28.0, 0.03, 0.5)
            rich(c, 'Only {y:one} of the six matters much. Its lattice twin, 3535: {m:−0.09 m}.', x0, 900, 30, 780, t, 34.0, 0.04, 0.5)

# ======================================================================= LOOSE ENDS
class Loose(Scene):
    """Fig. 1 / §3.1 +1.50 m vs Fig. 6 +1.98 m (same removal); Fig. 5 feature 2585: T850 ~ -11 %, T2m ~ -5 % vs control."""
    dur = 17.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (3.5, 'pop'), (9.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'switched off', 'Two *loose ends*', sub='in the paper’s own figures, not discussed in its text')
        k1 = ramp(t, 3.5, 0.8, e_expo)
        x1, x2 = MX + 40, 1000
        if k1 > 0:
            figcard(c, 'fig6', x1, 340, 760, k1, 'Fig. 6, feature 2954 removed', k=k1, src=F6_HEAT_2954)
            rich(c, 'Fig. 1 and §3.1: {y:+1.50 m}.  Fig. 6: {c:+1.98 m}.', x1, 840, 32, 800, t, 4.5, 0.04, 0.5)
            text(c, 'the same removal; the paper doesn’t say why they differ', x1, 900, 22, 500, 'muted', k1, kind='mono')
        k2 = ramp(t, 9.5, 0.8, e_expo)
        if k2 > 0:
            figcard(c, 'fig5', x2, 340, 760, k2, 'Fig. 5, feature 2585 vs its matched control', k=k2, src=F5_BARS_2585)
            rich(c, 'Temperature error {c:lower} with this triangle feature removed than with its control removed.', x2, 870,
                 28, 780, t, 10.5, 0.03, 0.5)

# ======================================================================= ZERO IS NOT NEUTRAL
class ZeroIsNotNeutral(Scene):
    """Zero-ablation vs a feature's usual range (illustration); mean ablation and patching are the missing tests (ours)."""
    dur = 32.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (4.0, 'draw'), (13.0, 'pop'), (19.5, 'pop'), (23.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'what it means', 'Zero is not *neutral*', sub='how you switch something off matters')
        ax = Axes(MX + 80, 330, 900, 420, (-0.1, 1.6), (0, 1.15))
        ka = ramp(t, 4.0, 0.8)
        if ka > 0:
            ax.draw(c, ka, [0, 0.5, 1.0, 1.5], [], xfmt='{:g}', grid=False)
            xs = np.linspace(0.0, 1.6, 200)
            ys = np.exp(-0.5 * ((xs - 0.95) / 0.16) ** 2)
            pts = ax.pts(xs, ys * ramp(t, 4.2, 1.2, e_expo))
            path = skia.Path(); path.moveTo(*ax.px(0, 0))
            for x_, y_ in pts:
                path.lineTo(x_, y_)
            path.lineTo(*ax.px(1.6, 0)); path.close()
            c.drawPath(path, paint('g', 0.25 * ka))
            draw_poly(c, [tuple(p) for p in pts], 'g', ka, 3)
            text(c, 'its values in normal running', ax.px(0.95, 1.05)[0], ax.px(0, 1.08)[1], 24, 500, 'g', ka, 'center', kind='mono')
            text(c, 'feature activation', ax.x + ax.w, ax.y + ax.h + 74, 20, 500, 'muted', ka, 'right', kind='mono')
            kz = ramp(t, 4.3, 0.6)
            X0, _ = ax.px(0, 0)
            line(c, X0, ax.y + 20, X0, ax.y + ax.h, 'c', kz, 4)
            text(c, 'zero', X0 + 14, ax.y + 50, 26, 600, 'c', kz, kind='mono')
            tag(c, ILLUS, ax.x, ax.y + ax.h + 74, ka)
            # alternatives (ours)
            km = ramp(t, 19.5, 0.6)
            Xm, _ = ax.px(0.95, 0)
            line(c, Xm, ax.y + 60, Xm, ax.y + ax.h, 'y', km, 3, dash=[10, 8])
            text(c, 'its usual value', Xm + 12, ax.y + 120, 22, 600, 'y', km, kind='mono')
            kp = ramp(t, 23.0, 0.6)
            Xp, _ = ax.px(1.2, 0)
            line(c, Xp, ax.y + 160, Xp, ax.y + ax.h, 'f', kp, 3, dash=[10, 8])
            text(c, 'another date', Xp + 12, ax.y + 235, 22, 600, 'f', kp, kind='mono')
        x0 = 1160
        k1 = ramp(t, 13.0, 0.8)
        if k1 > 0:
            text(c, 'the damage could be', x0, 360, 24, 500, 'muted', k1, kind='mono')
            pill(c, x0, 390, 'the shock of an impossible input', 'c', ramp(t, 13.4, 0.6, e_back), size=22)
            text(c, 'or', x0, 480, 24, 500, 'muted', k1, kind='mono')
            pill(c, x0, 500, 'lost information', 'g', ramp(t, 15.0, 0.6, e_back), size=22)
        k2 = ramp(t, 19.5, 0.8)
        if k2 > 0:
            panel(c, x0, 620, 640, 250, k2)
            rich(c, 'Cleaner tests: replace it with its {y:usual value}, or with {f:another date’s} value.', x0 + 28, 690, 28, 590,
                 t, 19.5, 0.03, 0.5)
            text(c, 'the paper doesn’t run them', x0 + 28, 830, 22, 500, 'muted', k2, kind='mono')
            tag(c, SUGG, x0, 910, k2)

# ======================================================================= OUR GUESS
class OurGuess(Scene):
    """Our guess (labelled): the shapes as bookkeeping of the multimesh hierarchy; mass fields and long links. The
    paper's routing idea (§3.1) and its preliminary joint-ablation test (§6)."""
    dur = 34.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (3.5, 'draw'), (14.5, 'pop'), (23.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'what it means', 'Our guess: *bookkeeping*', sub='only a guess; the paper doesn’t claim it')
        g = Globe(1450, 610, 330, 20 + 2 * t, 15)
        ka = ramp(t, 0.6, 1.0)
        V6, EL, deg = multimesh()
        L = vert_level(6)
        with layer(c, ka):
            g.outline(c, 1)
            g.dots(c, V6, np.where(L == 6)[0][::3], 'muted', 0.35, 1.0)
            kh = ramp(t, 3.5, 1.0)
            g.edges(c, V6, EL[0], 'y', 0.95 * kh, 2.6)
            g.edges(c, V6, EL[1], 'y', 0.55 * kh, 1.6)
            g.dots(c, V6[:12], None, 'y', kh, 7)
            g.dots(c, V6[12:42], None, 'c', kh, 4.5)
        tag(c, GUESS + '  ·  mesh ' + EXACT, 1450, 1000, ka, 'center')
        x0 = MX + 40
        rich(c, 'Where a point sits in the hierarchy decides {y:which links it has}.', x0, 360, 34, 900, t, 3.5, 0.03, 0.5)
        rich(c, 'Triangles and dots could be the model {y:keeping track} of that: its own bookkeeping.', x0, 470, 34, 900, t, 9.0, 0.03, 0.5)
        k2 = ramp(t, 14.5, 0.8)
        if k2 > 0:
            panel(c, x0, 590, 900, 150, k2)
            rich(c, 'Height and sea-level pressure: {y:large patterns}, the kind of signal {y:long links} carry.', x0 + 28, 650, 28, 850,
                 t, 14.5, 0.03, 0.5)
        k3 = ramp(t, 23.0, 0.8)
        if k3 > 0:
            panel(c, x0, 770, 900, 210, k3, stroke='g')
            text(c, 'the paper’s idea (§3.1)', x0 + 28, 815, 20, 500, 'g', k3, kind='mono')
            rich(c, 'mesh-locked features carry signals between regions', x0 + 28, 860, 28, 850, t, 23.5, 0.03, 0.5)
            rich(c, 'first test (§6): removing feature 2954 barely changed a storm experiment.  {m:Still open: maybe bookkeeping, maybe not.}', x0 + 28, 920, 24, 850,
                 t, 26.0, 0.03, 0.5, base='muted')

# ======================================================================= NON-METEOROLOGICAL
class NotNonPhysical(Scene):
    """§2: the rotation moves the atmospheric input only; latitude, land, mountains and the mesh stay."""
    dur = 24.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (5.0, 'pop'), (15.0, 'draw')]
    STAY = ['latitude', 'land and sea', 'mountains', 'the mesh']

    def draw(self, c, t):
        hdr(self, c, t, '05', 'what it means', 'Non-*meteorological*', sub='what the rotation test moves, and what it doesn’t')
        x0, y0 = MX + 40, 340
        ka = ramp(t, 0.6, 0.8)
        panel(c, x0, y0, 1640, 120, ka, stroke='g')
        text(c, 'moves:', x0 + 28, y0 + 72, 26, 500, 'muted', ka, kind='mono')
        sh = 260 * ramp(t, 1.2, 3.0, e_io)
        for i in range(5):
            xx = x0 + 240 + ((i * 230 + sh) % 1100)
            circle(c, xx, y0 + 60, 26, fill='g', a=ka * 0.6)
        text(c, 'the atmosphere', x0 + 1610, y0 + 72, 28, 600, 'g', ka, 'right')
        text(c, 'stays:', x0 + 28, y0 + 230, 26, 500, 'muted', ramp(t, 5.0, 0.6), kind='mono')
        for i, s in enumerate(self.STAY):
            k = ramp(t, 5.0 + 0.6 * i, 0.6, e_back)
            pill(c, x0 + 200 + i * 360, y0 + 196, s, 'y', k, size=26)
        rich(c, 'A feature that stays put could be tied to {y:any} of these.', x0, 700, 36, 1600, t, 10.5, 0.04, 0.5)
        rich(c, '{y:Non-meteorological}, not non-physical: part of {y:how} the machine computes.', x0, 830, 40, 1640, t, 15.0, 0.04, 0.5)

# ======================================================================= WHAT WOULD SETTLE IT
class Settle(Scene):
    """Our suggestions (labelled)."""
    dur = 24.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (4.0, 'pop'), (8.5, 'pop'), (12.5, 'pop'), (18.0, 'pop')]
    CARDS = [('mean ablation', 'its {y:usual value} instead of zero', 4.0),
             ('patching', 'its value from {y:another date}', 8.5),
             ('level by level', 'does the damage {y:follow the hubs}?', 12.5),
             ('another grid', 'the same thing in a model on a {y:different mesh}?', 18.0)]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'what it means', 'What would *settle* it', sub='our suggestions, not the paper’s')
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
    chapter = 5
    cues = [(0.2, 'whoosh'), (2.5, 'pop'), (9.5, 'pop'), (15.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '06', 'questions', 'To think *about*')
        question_cards(c, t, [
            ('If part of a model {y:matters but means nothing} to us, should an auditor care more, or less?', 2.5),
            ('Should we expect learned models to grow their own {y:numerical machinery}?', 9.5),
            ('How would you tell {y:bookkeeping} from {y:computation}?', 15.0)])

# ======================================================================= END
class End(EndCard):
    TAKE = 'A model’s {y:scaffolding} can matter for its forecast. Reading a weather model means reading {y:the machine}, not just the weather.'
    STATS = [('6', 'features stuck to the mesh', 'y'), ('+19%', '48 h height error, one removed', 'c'),
             ('1 of 6', 'matters much', 'ink')]
