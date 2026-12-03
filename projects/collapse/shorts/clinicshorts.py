"""Native 9:16 scenes for the clinic video's shorts (dials, pill, moredata, hide). Box 720 x 700, origin top-left (see ../../docs/SHORTS.md).
Needs SOURCES = ['collapse/videos/stove', 'collapse/videos/clinic'] (clinickit, stovekit). Charted numbers: the topic's data/paper_figs.json
(Table 1, Fig. 14) and our made-up clinic (videos/clinic/data/clinic.json). Curves and maps in `dials` are illustrations.

  pill      PillClinic (our clinic: +3 vs +10), PillPlanet (34 %, Table 1)
  moredata  DataPlanet (34 -> 37 %, Table 1), DataClinic (400 -> 6,800 simulated patients)
  hide      HideStrip (one moment of our run, averaged; Fig. 14), HideWhy
  dials     DialsTogether, DialsRandom (Clark et al. 2026, arXiv:2606.07928)
"""
from clinickit import *

CO2 = '#b596ff'


def foot(c, s, a=1.0): text(c, s, 360, 690, 19, 400, 'muted', a, 'center', kind='mono')


def caxes(h=430, y=64): return Axes(40, y, 660, h, (-.5, 5.5), (-24, 114))


def frame(c, ax, a):
    line(c, ax.x, ax.y + ax.h, ax.x + ax.w, ax.y + ax.h, 'muted', a, 3); line(c, ax.x, ax.y, ax.x, ax.y + ax.h, 'muted', a, 3)
    text(c, '↑ better by tomorrow', ax.x + 4, ax.y - 18, 26, 600, 'muted', a); text(c, 'more pills →', ax.x + ax.w, ax.y + ax.h + 34, 26, 600, 'muted', a, 'right')


def bar(c, y, name, v, colr, k, w=560, x=30, h=62):
    if k <= 0: return
    text(c, name, x, y, 28, 600, 'ink', min(1, 2 * k)); rrect(c, x, y + 14, w, h, 8, fill='panel2', fa=.85 * min(1, 2 * k))
    rrect(c, x, y + 14, max(5, w * v / 100 * k), h, 8, fill=colr, fa=.95); text(c, f'{v * k:.0f}%', x + w + 14, y + 60, 42, 700, colr, min(1, 2 * k), kind='mono')


# ------------------------------------------------------------------ pill
class PillClinic(Scene):
    vertical = True
    dur = 30.0
    cues = [(5.5, 'draw'), (13.0, 'pop'), (17.5, 'stamp_soft')]

    def draw(self, c, t):
        hook = 1 - ramp(t, 4.6, .6)
        if hook > 0:
            with layer(c, hook):
                bot(c, 170, 330, 1.35, 1, t, (12, 0)); chartpage(c, 330, 40, .62, 1, 4, -6); chartpage(c, 390, 60, .62, 1, 5, 5, 2)
                capsule(c, 540, 480, 230 * ramp(t, .3, .6, e_back), -20)
                text(c, '“hardly helps”', 360, 625, 54, 400, 'c', ramp(t, 2.4, .5), 'center', kind='italic')
        k = ramp(t, 5.0, .6)
        if k > 0:
            ax = caxes(); d = cdata(); frame(c, ax, k)
            dots(c, ax, k, ramp(t, 20.5, 1.4), 0, ramp(t, 5.4, 2.4, e_lin), r=6)
            fitline(c, ax, d['record']['fit'], REC, 1 - .55 * ramp(t, 22.5, .6), ramp(t, 12.6, 1.2, e_io), 9)
            for i, s in enumerate((-1.3, 0, 1.3)):
                ks = ramp(t, 22.8 + .4 * i, 1.0, e_io)
                if ks > 0: fitline(c, ax, (10, 20 - 13 * s), sickcol(s), 1, ks, 9, xr=((-.3, 2.6), (.6, 4.4), (2.4, 5.3))[i])
            k3 = ramp(t, 13.2, .6); k10 = ramp(t, 17.5, .7, e_back)
            text(c, '+3', 60, 620, 84, 760, REC, k3); text(c, 'say the charts', 60, 654, 24, 600, 'ink', k3)
            text(c, '+10', 330, 620, 84, 760, TRU, k10); text(c, 'the truth, per pill', 330, 654, 24, 600, 'ink', k10)
            ks = ramp(t, 21.0, .6); text(c, 'hardly sick', 690, 590, 25, 700, WELL, ks, 'right'); text(c, 'very sick', 690, 626, 25, 700, SICK, ks, 'right')
        foot(c, 'our made-up clinic: simulated patients')


class PillPlanet(Scene):
    vertical = True
    dur = 20.0
    cues = [(0.4, 'pop'), (5.0, 'draw')]

    def draw(self, c, t):
        ring(c, 360, 190, 175, t, ramp(t, 0, .5), 1)
        bar(c, 440, 'this AI’s response to its ocean', pdata()['fig7']['cnn'][0], S1, ramp(t, 4.6, 1.0)); text(c, '100% = right', 590, 548, 23, 600, TRU, ramp(t, 4.6, .5), 'right')
        for i, (l, r, colr, t0) in enumerate((('patient', 'the air', 'g', 8.5), ('pill', 'the ocean', HOT, 10.0))):
            k = ramp(t, t0, .6); y = 590 + i * 46; text(c, l, 270, y, 32, 600, 'muted', k, 'right'); arrow(c, 295, y - 10, 350, y - 10, 'y', k, 5, head=15); text(c, r, 375, y, 34, 700, colr, k)
        foot(c, 'Table 1, arXiv:2612.03601 · planet: our run')


# ------------------------------------------------------------------ moredata
class DataPlanet(Scene):
    vertical = True
    dur = 20.0
    cues = [(0.3, 'draw'), (8.5, 'draw'), (13.0, 'stamp_soft')]

    def draw(self, c, t):
        T = pdata(); k = ramp(t, 0, .4); g = ramp(t, .3, 1.6, e_io)
        rrect(c, 30, 40, 66, 46, 7, fill=S1, a=k); text(c, 'the planet’s history', 116, 74, 28, 600, 'ink', k)
        for i in range(17):
            ki = clamp(g * 17 - i); rrect(c, 30 + (i % 9) * 74, 130 + (i // 9) * 56, 66, 46, 7, fill=S1, a=ki)
        text(c, '→  17× more', 690, 74, 34, 760, 'y', ramp(t, 1.6, .5), 'right')
        bar(c, 330, 'response to the ocean, before', T['fig7']['cnn'][0], S1, ramp(t, 8.6, 1.0))
        bar(c, 470, 'with 17× more history', T['table1']['17x more data'][0], S1, ramp(t, 13.0, 1.0))
        kt = ramp(t, 6.0, .6); line(c, 590, 300, 590, 560, TRU, kt, 4, dash=[10, 8]); text(c, 'right: 100%', 590, 596, 27, 700, TRU, kt, 'center')
        foot(c, 'Table 1, arXiv:2612.03601 (one snapshot)')


class DataClinic(Scene):
    vertical = True
    dur = 24.0
    cues = [(0.3, 'pop'), (9.0, 'draw'), (13.0, 'pop')]

    def draw(self, c, t):
        ax = caxes(); d = cdata(); k = ramp(t, 0, .5); frame(c, ax, k)
        big = ramp(t, 8.6, 2.2, e_lin)
        if big > 0:
            B = d['big']; n = int(len(B['d']) * big); X, Y = ax.px(B['d'][:n] + d['jbig'][:n], B['y'][:n])
            c.drawPoints(skia.Canvas.kPoints_PointMode, [skia.Point(float(p), float(q)) for p, q in zip(X, Y)], paint('#9db4d8', .4, stroke=4.5))
        sk = ramp(t, 2.0, .8) * (1 - ramp(t, 8.0, .6)); dots(c, ax, k * (1 - .6 * big), sk, r=6)
        fitline(c, ax, d['big' if big > .6 else 'record']['fit'], REC, 1, ramp(t, 4.4, 1.0, e_io), 9)
        kt = ramp(t, 12.8, .7); fitline(c, ax, (10, 20), TRU, kt, 1, 7, dash=[16, 12], glow=0)
        text(c, f'{int(lerp(400, 6800, big)):,} patients', 50, 600, 46, 760, 'ink', k)
        text(c, 'charts: +3 a pill', 690, 590, 27, 700, REC, ramp(t, 5.0, .5), 'right'); text(c, 'truth: +10', 690, 626, 27, 700, TRU, kt, 'right')
        text(c, 'surer, but still wrong', 50, 646, 34, 400, 'y', ramp(t, 13.2, .6), kind='italic')
        foot(c, 'our made-up clinic: simulated patients')


# ------------------------------------------------------------------ hide
class HideStrip(Scene):
    """Fig. 14, 1-state: 102.6, ~80, 34.0, ~20."""
    vertical = True
    dur = 27.0
    cues = [(8.0, 'pop'), (13.5, 'pop'), (18.5, 'pop'), (21.5, 'pop')]
    T = (8.0, 13.5, 18.5, 21.5)

    def draw(self, c, t):
        y = rdata()['y'][60][:64]; ax = Axes(30, 50, 660, 200, (0, 64), (-.7, 1.0)); k = ramp(t, 0, .4); panel(c, 18, 40, 684, 220, k)
        st = sum(ramp(t, q, .9, e_io) for q in self.T[1:]); hook = 3 * ramp(t, .8, 1.4, e_io) * (1 - ramp(t, 4.4, .7)); st = max(st, hook)
        F = (1, 2, 4, 8); i = min(int(st), 2); f = st - i; avg = lambda n: np.repeat(y.reshape(-1, n).mean(1), n); v = avg(F[i]) * (1 - f) + avg(F[i + 1]) * f
        xs = np.repeat(np.arange(65), 2)[1:-1]
        draw_poly(c, ax.pts(xs, np.repeat(y, 2)), 'muted', k * .35 * min(1, st), 2); draw_poly(c, ax.pts(xs, np.repeat(v, 2)), 'g', k, 5, glow=3)
        text(c, 'what the AI sees of the air', 30, 26, 27, 600, 'muted', k); text(c, ('every detail', 'pairs', 'fours', 'eights')[int(round(st))], 690, 26, 30, 700, 'g', k, 'right')
        S = pdata()['fig14']['s1']; base, hh = 610, 270; kb = ramp(t, 6.6, .6)
        line(c, 30, base, 690, base, 'muted', kb, 3); line(c, 30, base - hh, 690, base - hh, TRU, kb, 4, dash=[12, 9]); text(c, 'right response', 690, base - hh - 14, 27, 700, TRU, kb, 'right')
        for j in range(4):
            kj = ramp(t, self.T[j] + .5, .8, e_out)
            if kj <= 0: continue
            h = hh * S[j] / 100 * kj; x = 46 + j * 165
            rrect(c, x, base - h, 138, h, 7, fill=S1, fa=.95); text(c, ('~100%', '~80%', '34%', '~20%')[j], x + 69, base - h + (50 if j < 3 else -16), 42, 760, 'bg0' if j < 3 else S1, kj, 'center', kind='mono')
            text(c, ('all detail', 'pairs', 'fours', 'eights')[j], x + 69, base + 34, 26, 600, 'ink', kj, 'center')
        foot(c, 'Fig. 14, arXiv:2612.03601 · strip: our run')


class HideWhy(Scene):
    vertical = True
    dur = 20.0
    cues = [(0.4, 'pop'), (8.0, 'stamp_soft')]

    def draw(self, c, t):
        k = ramp(t, 0, .5); y = 190
        rrect(c, 30, y - 70, 190, 140, 18, fill=HOT, fa=.9 * k); text(c, 'ocean', 125, y + 12, 38, 700, 'bg0', k, 'center')
        rrect(c, 500, y - 70, 190, 140, 18, fill='#8a93b4', fa=.5 * k); rrect(c, 500, y - 70, 190, 140, 18, stroke='ink', sw=3, a=.6 * k); text(c, 'hidden', 595, y - 4, 34, 700, 'ink', k, 'center'); text(c, 'detail', 595, y + 36, 34, 700, 'ink', k, 'center')
        p = ramp(t, .8, .8); circle(c, 360, y, 54, fill='g', a=k); text(c, 'air', 360, y + 12, 36, 700, 'bg0', k, 'center')
        arrow(c, 228, y, 296, y, 'y', p, 9, head=24); q = ramp(t, 2.0, .8); arrow(c, 492, y, 424, y, 'c', q, 9, head=24)
        text(c, 'tends to push back', 580, y + 110, 26, 600, 'c', q, 'center')
        kk = ramp(t, 4.4, .7); text(c, 'so a higher ocean is also a clue', 360, 400, 36, 600, 'ink', kk, 'center'); text(c, 'about what’s hidden', 360, 444, 38, 400, 'y', kk, 'center', kind='italic')
        for i, (s, colr, t0, r) in enumerate((('forecasts', TRU, 9.0, 'better'), ('what-ifs', 'c', 10.4, 'wrong'))):
            ki = ramp(t, t0, .6, e_back); x = 40 + i * 330
            rrect(c, x, 500, 310, 130, 16, fill='panel2', stroke=colr, sw=4, fa=min(1, ki), a=min(1, ki)); text(c, s, x + 155, 552, 32, 600, 'ink', ki, 'center'); text(c, r, x + 155, 604, 44, 760, colr, ki, 'center')
        foot(c, 'illustration of Sec. 3.4.2, arXiv:2612.03601')


# ------------------------------------------------------------------ dials
def dials(c, t, rnd, k, p=1.0, y=96, h=300):
    ax = Axes(30, y, 660, h, (0, 10), (0, 10)); panel(c, 18, y - 10, 684, h + 20, k)
    u = np.linspace(.2, 9.8, 240); o = 2 + .55 * u + .25 * np.sin(u * 2.1); both = 1.2 + .57 * u + .15 * np.sin(u * 1.7 + 1)
    st = np.random.default_rng(8).uniform(.8, 9.2, 16)[np.clip((u / 10 * 16).astype(int), 0, 15)]
    draw_poly(c, ax.pts(u, lerp(both, st, rnd)), CO2, k, 7, prog=p); draw_poly(c, ax.pts(u, o), HOT, k, 8, prog=p)
    text(c, 'ocean temperature', 30, y - 28, 29, 700, HOT, k); text(c, 'carbon dioxide', 690, y - 28, 29, 700, CO2, k, 'right')


class DialsTogether(Scene):
    vertical = True
    dur = 18.0
    cues = [(1.0, 'pop'), (2.8, 'stamp_soft'), (6.4, 'draw')]

    def draw(self, c, t):
        o = 1 - ramp(t, 5.4, .6)
        if o > 0:
            with layer(c, o):
                globe(c, 360, 250, 215, t, 1, ramp(t, .2, .9)); text(c, 'ocean: +4°', 360, 560, 54, 760, HOT, ramp(t, .4, .5), 'center'); text(c, 'land: colder?', 360, 630, 54, 760, 'g', ramp(t, 2.6, .5, e_back), 'center')
        k = ramp(t, 5.8, .6)
        dials(c, t, 0, k, ramp(t, 6.4, 2.4, e_io)) if k > 0 else None
        text(c, 'in its training: always together', 360, 490, 37, 600, 'ink', ramp(t, 8.5, .6), 'center')
        text(c, 'so which one does what?', 360, 556, 42, 400, 'y', ramp(t, 12.5, .6), 'center', kind='italic')
        foot(c, 'Clark et al. 2026, arXiv:2606.07928 · illustration')


class DialsRandom(Scene):
    vertical = True
    dur = 26.0
    cues = [(2.4, 'whoosh_soft'), (9.0, 'stamp_soft')]

    def draw(self, c, t):
        r = ramp(t, 2.6, 1.6, e_io); dials(c, t, r, 1)
        kd = ramp(t, 3.0, .6)
        for i in range(2): die(c, 300 + i * 120, 472, 84, (5, 2)[i] if t > 4.6 else int(t * 12 + 2 * i) % 6 + 1, kd, (8, -10)[i] + 500 * (1 - clamp((t - 3) / 1.6)))
        o = 1 - ramp(t, 8.6, .5); text(c, 'carbon dioxide, at random', 360, 590, 38, 600, DIC, kd * o, 'center')
        k = ramp(t, 9.0, .7, e_back)
        rrect(c, 40, 540, 640, 106, 16, fill='panel2', stroke=TRU, sw=4, fa=min(1, k), a=min(1, k)); text(c, 'the new model closely matches', 360, 584, 33, 600, 'ink', k, 'center'); text(c, 'the physics simulation', 360, 626, 36, 760, TRU, k, 'center')
        foot(c, 'Clark et al. 2026, arXiv:2606.07928 · illustration')
