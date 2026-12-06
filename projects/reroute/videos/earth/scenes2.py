"""The answer key (Sec. 4.2.1, App. C.1), the scoreboard (Fig. 3 numbers from pdata), what's missing, the real record (Fig. 4),
is zero right (our reasoning), cyclones (Fig. 8), the fine print (Sec. 3.4, App. A, App. E.1, App. D), verdict, questions, end."""
from rrkit import *
from scenes1 import hdr


class AnswerKey(Scene):
    dur = 28.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (9.5, 'pop'), (21.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '03', 'graded tests', 'A physics model as the *answer key*')
        k = ramp(t, .5, .8)
        if k > 0:
            panel(c, 160, 360, 560, 220, k, stroke=ERA)
            text(c, 'physics climate model', 200, 440, 34, 600, 'ink', k)
            text(c, 'its runs = the truth', 200, 500, 28, 500, 'muted', k, kind='mono')
            arrow(c, 740, 470, 900, 470, 'ink', k * ramp(t, 3.0, .6), 4, head=16)
            panel(c, 920, 360, 420, 220, k * ramp(t, 3.0, .6), stroke=BASE)
            text(c, 'the AI', 960, 440, 34, 600, BASE, k * ramp(t, 3.0, .6))
            text(c, 'graded against it', 960, 500, 28, 500, 'muted', k * ramp(t, 3.0, .6), kind='mono')
        kt = window(t, 9.5, 21.0, .7, .5)
        if kt > 0:
            text(c, 'the AI learned from:', 160, 680, 30, 500, 'muted', kt, kind='mono')
            text(c, '✓  recent history', 160, 740, 34, 600, 'ink', kt * ramp(t, 10.0, .5))
            text(c, '✓  steady climates at 2× and 4× CO₂', 160, 800, 34, 600, 'ink', kt * ramp(t, 13.0, .5))
            text(c, '✗  runs where CO₂ moved on its own', 160, 860, 34, 600, 'c', kt * ramp(t, 16.5, .5))
        k4 = ramp(t, 21.0, .7)
        if k4 > 0:
            names = ['recent history', 'CO₂ held fixed', 'CO₂ × 4 overnight', 'random CO₂']
            for i, n in enumerate(names):
                ki = k4 * ramp(t, 21.3 + i * .5, .5)
                x = 160 + i * 410
                panel(c, x, 700, 380, 140, ki, stroke=mix('#8fd0a8', '#f07a4f', i / 3))
                text(c, n, x + 190, 785, 30, 600, 'ink', ki, 'center')
            arrow(c, 180, 900, 1720, 900, 'muted', k4 * ramp(t, 23.0, .8), 3, head=14)
            text(c, 'ordinary', 180, 950, 24, 500, 'muted', k4, kind='mono')
            text(c, 'extreme', 1720, 950, 24, 500, 'muted', k4, 'right', kind='mono')


class Scoreboard(Scene):
    """Fig. 3 / App. F.1, printed values: alpha (channel-mean normalized RMSE), lower is better."""
    dur = 50.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (9.5, 'pop'), (15.0, 'pop'), (27.0, 'pop'), (35.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '03', 'graded tests', 'The *scoreboard*', sub='error, averaged over 51 quantities  (lower is better)')
        scoreboard(c, t, ramp(t, .4, .8))


def scoreboard(c, t, a, times=(9.5, 15.0, 27.0, 35.0), focus=None):
    if a <= 0:
        return
    f = pdata()['fig3']
    base, top, vmax = 900, 400, .20
    hh = base - top
    gx = [300, 690, 1080, 1470]
    with layer(c, a):
        line(c, 200, base, 1760, base, 'line', 1, 2)
        for v in (.05, .10, .15):
            yy = base - hh * v / vmax
            line(c, 200, yy, 1760, yy, 'faint', .6, 1, dash=[6, 10])
            text(c, f'{v:.2f}', 190, yy + 8, 20, 500, 'muted', 1, 'right', kind='mono')
        legend_item(c, 240, 330, BASE, 'original', 1, size=24)
        legend_item(c, 440, 330, RR, 'rerouted', 1, size=24)
        for i, (x, ti) in enumerate(zip(gx, times)):
            k = ramp(t, ti, 1.0, e_out)
            fa = 1.0 if focus is None or focus == i else .3
            text(c, f['tests'][i], x + 70, base + 48, 26, 600, 'ink', fa, 'center')
            text(c, f['sub'][i], x + 70, base + 82, 19, 500, 'muted', fa, 'center', kind='mono')
            if k <= 0:
                continue
            b, r = f['baseline'][i], f['reroute'][i]
            for j, (v, cl) in enumerate(((b, BASE), (r, RR))):
                bx = x + j * 80
                h = hh * v / vmax * k
                rrect(c, bx, base - h, 64, h, 6, fill=cl, fa=.9 * fa, a=fa)
                sdv = f['sd_4x'][j] if i == 2 else 0
                text(c, f'{v:.3f}', bx + 32, base - hh * (v + sdv) / vmax * k - 16, 20, 600, cl, k * fa, 'center', kind='mono')
            if i == 2:
                for j, (v, sd) in enumerate(zip((b, r), f['sd_4x'])):
                    bx = x + j * 80 + 32
                    y0, y1 = base - hh * (v - sd) / vmax, base - hh * (v + sd) / vmax
                    line(c, bx, y0, bx, y1, 'ink', k * fa * .8, 2); line(c, bx - 10, y1, bx + 10, y1, 'ink', k * fa * .8, 2)
            ch = (r - b) / b * 100
            lab = f'{ch:+.0f}%'
            kl = ramp(t, ti + 1.2, .6) * fa
            ytop = base - hh * (max(b, r) + (f['sd_4x'][0] if i == 2 else 0)) / vmax - 64
            text(c, lab, x + 70, ytop, 34, 700, 'c' if ch > 0 else 'g', kl, 'center')
    src(c, 'Fig. 3 / App. F.1 printed values; 4× bars show ± one standard deviation over 36 runs', 200, 1010, a)


class Missing(Scene):
    dur = 26.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (4.0, 'pop'), (15.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '03', 'graded tests', 'What’s *not* on the chart')
        scoreboard(c, 1e9, .25)
        for i, (s, s2, ti) in enumerate((('the model trained on the random runs', 'all the way, or part of the way?', 4.0),
                                         ('the same retraining, no rerouting', 'is it just extra practice?', 15.5))):
            k = ramp(t, ti, .8)
            if k > 0:
                yy = 420 + i * 260
                panel(c, 380, yy, 1160, 200, k, stroke='y', fill='bg0', fa=.92)
                rrect(c, 420, yy + 40, 64, 120, 6, stroke='y', sw=3, a=k)
                text(c, '?', 452, yy + 120, 54, 700, 'y', k, 'center')
                text(c, s, 540, yy + 90, 36, 600, 'ink', k)
                text(c, s2, 540, yy + 145, 30, 400, 'muted', k, kind='italic')


class RealRecord(Scene):
    """Sec. 4.2.2, Fig. 4: ACE2-ERA5, two 81-year runs, CO2 at 1940 vs historical, same SST and sea ice; time-mean 2 m temperature."""
    dur = 38.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (9.5, 'draw'), (22.5, 'pop'), (32.0, 'riser')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'the real record', 'No answer key at all', sub='an AI trained on the observed atmosphere since 1940')
        kr = window(t, 9.5, 22.0, .8, .6)
        if kr > 0:
            for i, (lab, cl) in enumerate((('real CO₂', 'ink'), ('CO₂ held at 1940', CO2C))):
                yy = 470 + i * 140
                text(c, lab, 200, yy + 10, 32, 600, cl, kr)
                draw_poly(c, [(560 + u * 10, yy) for u in range(101)], cl, kr, 5, prog=ramp(t, 10.5 + i * 1.2, 3.0, e_io))
                text(c, '1940', 560, yy + 50, 22, 500, 'muted', kr, 'center', kind='mono')
                text(c, '2020', 1560, yy + 50, 22, 500, 'muted', kr, 'center', kind='mono')
            text(c, 'same seas  ·  same ice  ·  then compare surface temperature', 200, 820, 30, 500, 'muted', kr * ramp(t, 15.0, .6), kind='mono')
        km = ramp(t, 22.0, .9)
        if km > 0:
            w, h = figcard(c, 'fig4', 170, 380, w=1580, a=km, label='Fig. 4: surface temperature, CO₂ held at 1940 minus real CO₂, mean of 1940-2020 (kelvin)')
            hl = window(t, 22.5, 27.5, .5, .5)
            if hl > 0:
                rrect(c, 160, 370, 730, h + 20, 14, stroke='y', sw=4, a=hl)
            hr = window(t, 27.5, 32.0, .5, .5)
            if hr > 0:
                rrect(c, 880, 370, 730, h + 20, 14, stroke='y', sw=4, a=hr)
            kq = ramp(t, 32.0, .7)
            if kq > 0:
                rich(c, 'The authors: {g:success}.  Is it?', W / 2, 950, 44, 1400, t, 32.2, .04, .5, kq, 'center')


class IsZeroRight(Scene):
    """Our reasoning and our AI reviewers' (topic AGENTS.md): land should cool slightly; a CO2-blind model gives exactly zero;
    CO2 cools the stratosphere. Bars are an illustration with no numbers."""
    dur = 57.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (13.0, 'pop'), (23.0, 'pop'), (35.0, 'draw'), (49.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'the real record', 'Is *zero* the right answer?')
        k = window(t, .4, 35.0, .8, .6)
        if k > 0:
            base = 560
            rows = [('expected', 'land a little cooler', -0.25, ERA, .6),
                    ('original model', 'much colder', -1.0, BASE, 2.0),
                    ('rerouted model', 'almost no difference', -0.02, RR, 4.0),
                    ('CO₂ covered, nothing handed in', 'exactly zero', 0.0, 'muted', 13.0)]
            Z = 1150
            line(c, Z, 360, Z, 860, 'line', k, 2)
            text(c, '0', Z, 345, 22, 500, 'muted', k, 'center', kind='mono')
            text(c, '← colder', Z - 20, 900, 22, 500, '#7fb2ee', k, 'right', kind='mono')
            for i, (lab, s2, v, cl, ti) in enumerate(rows):
                ki = k * ramp(t, ti, .7)
                if ki <= 0:
                    continue
                yy = 390 + i * 120
                text(c, lab, 200, yy + 30, 30, 600, cl if cl != 'muted' else 'ink', ki)
                text(c, s2, 200, yy + 68, 24, 500, 'muted', ki, kind='italic')
                wv = 480 * -v
                if wv > 2:
                    rrect(c, Z - wv * ramp(t, ti, 1.0, e_out), yy + 12, wv * ramp(t, ti, 1.0, e_out), 56, 6, fill=cl, fa=.85 * ki)
                else:
                    circle(c, Z, yy + 40, 10, fill=cl, a=ki)
            tag(c, 'illustration, no numbers: our reasoning', 200, 900, k)
            ks = window(t, 23.0, 35.0, .6, .5)
            if ks > 0:
                rrect(c, 180, 616, 1020, 236, 12, stroke='y', sw=3, a=ks)
                text(c, 'the map can’t tell these apart', 1240, 745, 32, 600, 'y', ks, kind='italic')
                text(c, 'graded test, same kind: +6%', 1240, 800, 26, 600, 'c', ks * ramp(t, 28.0, .6), kind='mono')
        k2 = window(t, 35.0, 49.0, .8, .6)
        if k2 > 0:
            x0, y0, w, h = 260, 340, 520, 600
            grad = [('stratosphere', '#2a3350'), ('weather', '#1e3a5c'), ('surface', '#244a3a')]
            for i, (lab, cl) in enumerate(grad):
                yy = y0 + i * h / 3
                rrect(c, x0, yy, w, h / 3 - 6, 10, fill=cl, fa=k2)
                text(c, lab, x0 + 24, yy + 50, 28, 600, 'ink', k2)
            text(c, 'more CO₂ → cooler up here', x0 + w + 40, y0 + 80, 34, 600, '#7fb2ee', k2 * ramp(t, 36.0, .6))
            rich(c, 'held at 1940 → {y:warmer} up here?', x0 + w + 40, y0 + 150, 34, 860, t, 40.0, .04, .5, k2)
            text(c, 'a model that wasn’t listening wouldn’t show it', x0 + w + 40, y0 + 230, 28, 500, 'muted', k2 * ramp(t, 42.0, .6), kind='italic')
            text(c, 'not reported in the paper', x0 + w + 40, y0 + 320, 32, 600, 'c', k2 * ramp(t, 45.0, .6))
            tag(c, 'illustration: standard physics, our suggestion', x0, y0 + h + 40, k2)
        k3 = ramp(t, 49.0, .8)
        if k3 > 0:
            panel(c, 360, 450, 1200, 260, k3, stroke='y')
            rich(c, 'The rerouted map looks {g:more plausible}.', W / 2, 560, 48, 1100, t, 49.2, .04, .5, k3, 'center')
            rich(c, 'How close is it? {y:Nobody knows yet.}', W / 2, 640, 40, 1100, t, 51.5, .04, .5, k3, 'center')


class Cyclones(Scene):
    """Fig. 8, App. E.2: tropical cyclones per year, 2001-2010, factual runs, same tracker."""
    dur = 28.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (7.0, 'pop'), (16.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'the real record', 'Tropical *cyclones*', sub='an ordinary run, nothing changed  ·  2001-2010')
        figcard(c, 'fig8', 170, 340, w=1580, a=ramp(t, .5, .8), label='Fig. 8: storm tracks')
        f = pdata()['fig8']
        k = ramp(t, 7.0, .7)
        if k > 0:
            for i, (lab, v, cl, ti) in enumerate((('original', f['baseline'], BASE, 7.0), ('real record', f['era5'], ERA, 9.5),
                                                   ('rerouted', f['reroute'], RR, 12.0))):
                hbar(c, 640, 720 + i * 80, 900, 56, v, 60, cl, t, ti, label=lab, a=k, fmt='{:.1f} a year', size=30)
        k2 = ramp(t, 16.0, .7)
        if k2 > 0:
            text(c, 'closer, but is it the rerouting or just more training?', W / 2, 1010, 32, 600, 'y', k2, 'center', kind='italic')


class FinePrint(Scene):
    """Sec. 3.4, App. A (A.5, Remark A.2, Lean), App. E.1 (one climatological-mean state), Sec. 5, App. D (cost)."""
    dur = 44.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (11.5, 'pop'), (25.0, 'pop'), (37.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'verdict', 'The fine *print*')
        cards = [('a proof, checked by computer', 'the logic, not the atmosphere', 'g', .6),
                 ('one condition does the lifting', 'records must pin down the answer: data alone can’t check it', 'y', 11.5),
                 ('the heating: one average atmosphere', 'if it’s off, the leftover can land on the seas (our reading)', 'c', 25.0),
                 ('cost', 'two graphics chips, less than a day', 'muted', 37.0)]
        for i, (h, s, cl, ti) in enumerate(cards):
            k = ramp(t, ti, .8)
            if k <= 0:
                continue
            yy = 340 + i * 165
            panel(c, MX + 40, yy, W - 2 * MX - 80, 140, k, stroke=cl if cl != 'muted' else 'line')
            text(c, h, MX + 90, yy + 60, 36, 600, 'ink', k)
            text(c, s, MX + 90, yy + 108, 28, 500, 'muted', k, kind='italic')


class Verdict(Scene):
    dur = 26.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (13.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'verdict', 'So, does it *work*?')
        k = ramp(t, .6, .8)
        if k > 0:
            panel(c, 180, 360, 740, 520, k, stroke=RR)
            text(c, 'with an answer key', 220, 430, 30, 500, 'muted', k, kind='mono')
            text(c, '✓  extreme tests: −18%, −32%', 220, 530, 34, 600, 'g', k * ramp(t, 3.0, .6))
            text(c, '✗  one mild test: +6%', 220, 610, 34, 600, 'c', k * ramp(t, 6.5, .6))
            text(c, 'cheap: under a day', 220, 690, 30, 500, 'muted', k * ramp(t, 8.5, .6), kind='italic')
        k2 = ramp(t, 13.0, .8)
        if k2 > 0:
            panel(c, 1000, 360, 740, 520, k2, stroke=ERA)
            text(c, 'without one', 1040, 430, 30, 500, 'muted', k2, kind='mono')
            text(c, '✓  a too-big cooling is gone', 1040, 530, 34, 600, 'g', k2 * ramp(t, 13.5, .6))
            text(c, '?  is what’s left right?', 1040, 610, 34, 600, 'y', k2 * ramp(t, 17.5, .6))
            text(c, 'nobody can grade it yet', 1040, 690, 30, 500, 'muted', k2 * ramp(t, 19.0, .6), kind='italic')


class Questions(Scene):
    dur = 28.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (3.0, 'pop'), (11.0, 'pop'), (18.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'questions', 'To *think* about')
        question_cards(c, t, [('What one result would convince you that an answer about {y:a history that never happened} is right?', 3.0),
                              ('If you could add {y:one comparison} to this paper, which would it be?', 11.0),
                              ('Where else do we know {y:the first thing} a cause does, but not the rest?', 18.5)])


class End(Scene):
    dur = 9.0
    fade_out = 2.0
    cues = [(0.2, 'chime'), (5.5, 'outro')]

    def draw(self, c, t):
        emulator(c, 410, 170, .95, ramp(t, .2, 1.0), t, tape=1, heat=1)
        rich(c, 'Hide the cause. Hand in its {y:first effect}. Check what you can.', W / 2, 800, 44, 1600, t, 1.0, .05, .5, 1, 'center')
        k = ramp(t, 2.0, .9)
        text(c, CITE, W / 2, 900, 21, 500, 'muted', k, 'center')
        text(c, ARXIV + '   ·   an unofficial explainer, not made by the authors', W / 2, 940, 21, 500, 'g', k, 'center', kind='mono')
