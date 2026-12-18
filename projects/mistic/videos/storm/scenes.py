"""Scenes for `storm` (mistic): the gentle hurricane, the push, the patch, the rivals, the pressure, the satellite. Drawn storms and dials
are illustrations and say so; maps are crops of the paper's figures; charts are typed from the tables named in each scene.
Iterate with `make preview P=mistic/videos/storm SCENE=X T="2 8 14"`."""
from stormkit import *

S1 = ('peak wind, a day ahead', 'better', BETTER)
S2 = ('vs a random start', 'no better', SAME)
S3 = ('vs a straight line', 'too close, or loses', WORSE)
S4 = ('wind and pressure', 'move together', BETTER)
S5 = ('map vs satellite', 'worse', WORSE)


class ColdOpen(Scene):
    dur = 38.0
    fade_in = .8
    cues = [(0.4, 'whoosh_soft'), (12.5, 'pop'), (31.0, 'whoosh_soft')]

    def draw(self, c, t):
        k = ramp(t, .2, 1.4)
        cx, cy, r = 1380, 520, 350
        radar(c, cx, cy, r + 30, t, k)
        weak = ramp(t, 14.5, 2.0) - .9 * ramp(t, 31.0, 1.5)
        vortex(c, cx, cy, r, t, k, .95 - .75 * weak)
        tag(c, 'illustration', cx, 960, k, 'center')
        x = MX + 20
        a = window(t, .6, 12.2, .8, .5)
        text(c, 'Board up?', x, 420, 92, 700, 'ink', a)
        text(c, 'Or leave?', x, 530, 92, 400, 'y', a * ramp(t, 4.0, .6), kind='italic')
        text(c, 'how hard will it blow?', x, 660, 38, 500, 'muted', a * ramp(t, 7.6, .7))
        a = window(t, 12.5, 20.7, .8, .5)
        text(c, 'AI forecasters:', x, 420, 60, 700, 'ink', a)
        text(c, 'strong storms,', x, 530, 76, 700, 'ink', a * ramp(t, 15.5, .6))
        text(c, 'too gentle', x, 625, 76, 400, 'y', a * ramp(t, 16.5, .6), kind='italic')
        a = window(t, 21.0, 30.7, .8, .5)
        text(c, 'Fix it', x, 450, 92, 700, 'ink', a)
        text(c, 'from the inside?', x, 560, 92, 400, 'y', a * ramp(t, 22.5, .6), kind='italic')
        a = ramp(t, 31.0, .8)
        text(c, 'One number: closer.', x, 450, 62, 700, 'g', a)
        text(c, 'The whole storm…', x, 560, 62, 400, 'y', a * ramp(t, 34.0, .7), kind='italic')


class Title(TitleCard):
    LINE1, LINE2, SIZE = 'This AI fixed the hurricane.', 'The satellite disagreed.', 80

    def art(self, c, t):
        k = ramp(t, 0, 1.4)
        radar(c, 1510, 600, 320, t, k * .8)
        vortex(c, 1510, 600, 280, t, k * .85, .8)


class Aurora(Scene):
    dur = 41.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (12.0, 'pop'), (17.5, 'draw'), (30.0, 'count')]

    def draw(self, c, t):
        header(c, t, '01', 'the problem', 'A good forecaster, *gentle* storms')
        a = window(t, .6, 17.2, .8, .5)
        if a > 0:
            for i in range(5):
                k = ramp(t, .8 if i == 0 else 6.5 if i == 1 else 12.0 + (i - 2) * .7, .8, e_expo) * a
                x = MX + 60 + i * 340
                rrect(c, x, 400, 260, 260, 20, fill='panel', fa=.9 * k)
                rrect(c, x, 400, 260, 260, 20, stroke='g', sw=2, a=k)
                vortex(c, x + 80 + i * 26, 570 - i * 22, 74, t + i, k, .45)
                text(c, ['now', '+6 hours', '+12', '…', '5 days'][i], x + 130, 710, 28, 500, 'ink', k, 'center', kind='mono')
                if i:
                    arrow(c, x - 70, 530, x - 12, 530, 'y', k, 4, head=14)
            tag(c, 'illustration', W / 2, 800, a, 'center')
        a = window(t, 17.5, 26.7, .8, .5)
        if a > 0:
            gx, gy, s = 480, 340, 64
            for i in range(15):
                for j in range(8):
                    d = math.hypot(i - 9.5, j - 3.5)
                    k = ramp(t, 17.6 + (i + j) * .07, .5) * a
                    rrect(c, gx + i * s + 4, gy + j * s + 4, s - 8, s - 8, 10, fill='g', fa=k * (.12 + .75 * max(0, 1 - d / 3.2) * ramp(t, 23.5, 1.0)))
                    for q in range(3):
                        circle(c, gx + i * s + 18 + q * 14, gy + j * s + 32, 3, fill='ink', a=.5 * k)
            vortex(c, gx + 10 * s, gy + 4 * s, 170, t, a * ramp(t, 23.5, 1.0), .6)
            text(c, 'every spot on the map has its own numbers', W / 2, 920, 32, 600, 'ink', a * ramp(t, 19.5, .7), 'center')
            tag(c, 'illustration', W / 2, 962, a, 'center')
        a = ramp(t, 27.0, .8)
        if a > 0:
            text(c, 'the miss, a day ahead', W / 2, 400, 32, 500, 'muted', a, 'center', kind='mono')
            text(c, 'about 10 m/s', W / 2, 560, 140, 700, 'y', a * ramp(t, 29.5, .8), 'center')
            text(c, 'over 20 miles an hour', W / 2, 650, 48, 500, 'ink', a * ramp(t, 33.5, .7), 'center')
            text(c, 'for strong storms, usually too low', W / 2, 750, 40, 400, 'c', a * ramp(t, 37.0, .7), 'center', kind='italic')
            note(c, 'average error in peak wind, North Atlantic, 9.5 m/s; Table D5', W / 2, 840, a * ramp(t, 30, .7), 17, 'muted', 'center')


class Push(Scene):
    dur = 47.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (15.0, 'stamp_soft'), (21.5, 'pop'), (34.0, 'draw')]

    def draw(self, c, t):
        header(c, t, '02', 'the push', 'A push that *misses*')
        a = window(t, .6, 21.2, .8, .5)
        if a > 0:
            for i in range(14):
                k = ramp(t, 1.0 + i * .08, .5) * a
                up = ramp(t, 5.5 + i * .06, .9, e_io) * (1 if i % 3 else 0)
                h = 90 + 55 * math.sin(i * 1.7) + 70 * up
                rrect(c, MX + 60 + i * 52, 700 - h, 34, h, 8, fill='y' if up > .2 else 'g', fa=.85 * k)
            text(c, 'the pattern that goes with strong storms', MX + 60, 760, 26, 500, 'muted', a)
            tag(c, 'illustration', MX + 60, 800, a)
            for i, (nm, v, colr, t0, sub) in enumerate([('El Niño', 'worked', 'g', 11.0, 'thousands of km wide'),
                                                        ('hurricanes', 'almost no difference', 'c', 16.0, 'average of six ocean regions, a day ahead (Table D2)')]):
                k = ramp(t, t0, .8, e_expo) * a
                panel(c, 1000, 360 + i * 220, 800, 180, k, stroke=colr)
                text(c, nm, 1040, 435 + i * 220, 40, 400, 'ink', k, kind='italic')
                text(c, v, 1760, 435 + i * 220, 44, 700, colr, k, 'right')
                note(c, sub, 1040, 495 + i * 220, k, 18)
        a = window(t, 21.5, 33.7, .8, .5)
        if a > 0:
            for i, (key, lab) in enumerate((('dots_ep', 'eastern Pacific storms'), ('dots_ni', 'northern Indian Ocean storms'))):
                k = a * ramp(t, 21.5 + i * 2.5, .8)
                x = MX + i * 860
                w, h = crop(c, key, x, 330, 820, k, f'Fig. B1{"ce"[i]}')
                text(c, lab, x + 410, 860, 30, 600, 'ink', k, 'center')
            text(c, 'dashed box = the right ocean', W / 2, 930, 32, 500, 'y', a * ramp(t, 29.5, .7), 'center')
        a = ramp(t, 34.0, .8)
        if a > 0:
            gx, gy, s = 400, 330, 70
            for i in range(17):
                for j in range(7):
                    rrect(c, gx + i * s + 3, gy + j * s + 3, s - 6, s - 6, 8, stroke='faint', sw=1.5, a=a)
            for i, j in ((2, 4), (3, 4), (3, 5), (2, 5), (4, 4)):
                rrect(c, gx + i * s + 3, gy + j * s + 3, s - 6, s - 6, 8, fill='y', fa=.75 * a)
            u = ramp(t, 35.0, 8.0, e_io)
            p = [(gx + 3 * s + 800 * q, gy + 5 * s - 260 * q ** 1.4) for q in [v / 40 * u for v in range(41)]]
            draw_poly(c, p, 'g', .8 * a, 4, dash=[12, 10])
            vortex(c, p[-1][0], p[-1][1], 130, t, a, .8)
            text(c, 'the spots stay', gx + 3.4 * s, gy + 7 * s + 46, 32, 600, 'y', a, 'center')
            text(c, 'the storm moves on', gx + 14 * s, gy + 7 * s + 46, 32, 600, 'g', a * ramp(t, 37.5, .7), 'center')
            tag(c, 'illustration', W / 2, 930, a, 'center')


def wind_key(c, x, y, a):
    """The wind colour key in words (the crops share one scale within each figure)."""
    for q in range(60):
        colr = mix('#440154', '#21918c', q / 30) if q < 30 else mix('#21918c', '#fde725', (q - 30) / 30)
        rrect(c, x + q * 5, y, 6, 16, 0, fill=colr, fa=a)
    note(c, 'calm', x - 12, y + 14, a, 17, 'muted', 'right')
    note(c, 'fierce', x + 314, y + 14, a, 17)


class Patch(Scene):
    dur = 33.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (12.0, 'pop'), (19.5, 'ping'), (25.5, 'count')]

    def draw(self, c, t):
        header(c, t, '03', 'the patch', 'A small *trained* patch')
        a = window(t, .6, 11.7, .8, .5)
        if a > 0:
            for i in range(9):
                on = i == 5
                k = ramp(t, .8 + i * .08, .5) * a
                rrect(c, 330 + i * 142, 420, 110, 210, 16, fill='panel', fa=.95 * k)
                rrect(c, 330 + i * 142, 420, 110, 210, 16, stroke='g', sw=2, a=k * .7)
                if on:
                    kk = ramp(t, 3.0, .8, e_expo) * a
                    rrect(c, 330 + i * 142 + 12, 470, 86, 110, 12, fill='y', fa=.95 * kk, glow=12)
                    text(c, 'patch', 330 + i * 142 + 55, 535, 25, 700, 'bg0', kk, 'center')
            text(c, 'the stages inside Aurora', W / 2, 690, 28, 500, 'muted', a, 'center')
            text(c, 'forecast a past storm → compare with the record → adjust', W / 2, 780, 36, 600, 'y', a * ramp(t, 6.5, .8), 'center')
            tag(c, 'illustration', W / 2, 830, a, 'center')
        a = ramp(t, 12.0, .8)
        if a > 0:
            w, h = crop(c, 'florence0', 240, 306, 470, a, 'Fig. 7c')
            k = ramp(t, 19.5, 1.0) * a
            crop(c, 'florence1', 780, 306, 470, k, 'Fig. 7d')
            text(c, 'Aurora', 1330, 350, 34, 600, 'g', a); text(c, '← left', 1330, 390, 24, 400, 'muted', a)
            text(c, 'with the patch', 1330, 470, 34, 600, 'y', k); text(c, '← right', 1330, 510, 24, 400, 'muted', k)
            text(c, 'Florence, 2018', 1330, 610, 30, 400, 'ink', a, kind='italic')
            note(c, 'same storm, a day ahead', 1330, 650, a, 17); note(c, '× = its real position', 1330, 680, a, 17)
            wind_key(c, 1390, 730, a)
            scorecard(c, t, [(*S1, 27.5)])
            text(c, 'miss cut by about a quarter (24 %, Table D2)', MX, 1004, 22, 500, 'g', ramp(t, 28.0, .7))


class Rivals(Scene):
    """Table D7 (matched, operational, pooled): probe start .21 / .15, random start .27 / .23. Table D9a: MOS and Probe-LoRA skill per basin."""
    dur = 41.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (6.5, 'pop'), (20.0, 'pop'), (31.0, 'count')]

    def draw(self, c, t):
        header(c, t, '03', 'the patch', 'Two *rivals*')
        scorecard(c, t, [(*S1, -2), (*S2, 13.5), (*S3, 34.5)])
        a = window(t, .6, 6.2, .6, .4)
        for i, (nm, sub, colr) in enumerate((('a random start', 'the same patch, without the head start', 'g'), ('a straight line', 'no patch at all', 'ink'))):
            k = ramp(t, 1.6 + i * 1.2, .7, e_expo) * a
            panel(c, 260 + i * 720, 420, 680, 230, k, stroke=colr)
            text(c, nm, 600 + i * 720, 535, 58, 400, colr, k, 'center', kind='italic')
            text(c, sub, 600 + i * 720, 600, 27, 500, 'muted', k, 'center')
        a = window(t, 6.4, 19.7, .6, .5)
        if a > 0:
            for i, (lab, p, r) in enumerate((('a day ahead', .21, .27), ('five days ahead', .15, .23))):
                x = 420 + i * 620
                base, sc = 730, 1150
                for j, (v, colr, nm) in enumerate(((p, 'y', 'head start'), (r, 'g', 'random start'))):
                    xx = x + j * 210
                    k = ramp(t, (8.0, 12.5)[j] + i * .4, 1.0) * a
                    rrect(c, xx, base - v * sc * k, 160, v * sc * k, 10, fill=colr, fa=.85 * a)
                    text(c, f'{round(v * 100)} %', xx + 80, base - v * sc * k - 18, 38, 700, colr, k, 'center')
                    text(c, nm, xx + 80, base + 36, 22, 500, colr, k, 'center', kind='mono')
                text(c, lab, x + 185, base + 78, 28, 600, 'ink', a, 'center')
            text(c, 'how much of the miss each patch removes', W / 2, 335, 30, 500, 'muted', a, 'center')
            note(c, 'Table D7, longer training; ranges overlap a day ahead', W / 2, 852, a, 16, 'muted', 'center')
        a = window(t, 20.0, 30.7, .8, .5)
        if a > 0:
            x0, y0 = 620, 780
            line(c, x0, y0, x0 + 700, y0, 'muted', a, 3); line(c, x0, y0, x0, y0 - 430, 'muted', a, 3)
            rr = np.random.RandomState(2)
            for q in range(34):
                u = rr.rand(); v = .18 + .78 * u + rr.randn() * .06
                circle(c, x0 + 40 + 600 * u * .75, y0 - 400 * min(v, 1), 7, fill='g', a=a * .75 * ramp(t, 21 + q * .05, .4))
            kk = ramp(t, 25.5, 1.4, e_io)
            line(c, x0 + 30, y0 - 66, x0 + 30 + 470 * kk, y0 - 66 - 330 * kk, 'y', a * min(1, kk * 5), 7, glow=8)
            text(c, "the AI's number", x0 + 350, y0 + 44, 26, 500, 'muted', a, 'center')
            text(c, 'what really blew', x0 - 24, y0 - 400, 26, 500, 'muted', a, 'right')
            tag(c, 'illustration', x0 + 700, y0 + 44, a, 'right')
        a = ramp(t, 31.0, .8)
        if a > 0:
            rows = [('N. Atlantic', .42, .19, 1), ('W. Pacific', .37, .16, 1), ('E. Pacific', .31, .29, 0), ('N. Indian', .32, -.03, 0),
                    ('S. Pacific', .24, .22, 0), ('S. Indian', -.02, .10, 0)]
            base, sc = 720, 780
            line(c, MX + 20, base, W - MX - 20, base, 'muted', .6 * a, 2)
            for i, (nm, m, l, win) in enumerate(rows):
                x = MX + 60 + i * 280
                k = ramp(t, (31.3 if win else 36.0) + i * .15, .9) * a
                if win:
                    rrect(c, x - 20, 330, 240, 460, 16, fill='y', fa=.08 * k); rrect(c, x - 20, 330, 240, 460, 16, stroke='y', sw=2, a=k)
                for j, (v, colr) in enumerate(((m, 'ink'), (l, 'y'))):
                    hh = v * sc * k
                    rrect(c, x + 10 + j * 95, base - max(hh, 0), 80, max(abs(hh), 2), 6, fill=colr, fa=.9 * a)
                text(c, nm, x + 98, 775, 26, 600, 'ink', a, 'center')
            legend_item(c, 1240, 290, 'ink', 'straight line', a); legend_item(c, 1500, 290, 'y', 'patch', a)
            note(c, 'share of the miss removed, 6 h to 5 days; boxed = a clear win. Table D9', W / 2, 840, a, 17, 'muted', 'center')


def dial(c, x, y, r, v, label, colr, a):
    """A gauge; v 0-1."""
    if a <= 0:
        return
    circle(c, x, y, r, fill='panel', stroke='line', sw=3, a=a)
    for q in range(11):
        b = math.radians(150 + 24 * q)
        line(c, x + r * .82 * math.cos(b), y + r * .82 * math.sin(b), x + r * .93 * math.cos(b), y + r * .93 * math.sin(b), 'muted', a, 3)
    b = math.radians(150 + 240 * v)
    line(c, x, y, x + r * .72 * math.cos(b), y + r * .72 * math.sin(b), colr, a, 8, glow=8)
    circle(c, x, y, 11, fill=colr, a=a)
    text(c, label, x, y + r * .62, 26, 600, 'ink', a, 'center')


class Pressure(Scene):
    dur = 31.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (11.5, 'pop'), (16.5, 'draw')]

    def draw(self, c, t):
        header(c, t, '03', 'the patch', 'One storm, *two* gauges')
        scorecard(c, t, [(*S1, -2), (*S2, -2), (*S3, -2), (*S4, 22.0)])
        a = window(t, .6, 11.2, .8, .5)
        if a > 0:
            vortex(c, W / 2, 560, 250, t, a, .85)
            text(c, 'low pressure', W / 2 - 330, 480, 36, 600, 'g', a * ramp(t, 5.0, .6), 'right')
            text(c, 'at its heart', W / 2 - 330, 524, 28, 400, 'muted', a * ramp(t, 5.0, .6), 'right')
            line(c, W / 2 - 315, 490, W / 2 - 18, 555, 'g', a * ramp(t, 5.0, .6), 3)
            text(c, 'fierce wind', W / 2 + 330, 480, 36, 600, 'y', a * ramp(t, 7.0, .6))
            text(c, 'around it', W / 2 + 330, 524, 28, 400, 'muted', a * ramp(t, 7.0, .6))
            line(c, W / 2 + 315, 490, W / 2 + 64, 535, 'y', a * ramp(t, 7.0, .6), 3)
            tag(c, 'illustration', W / 2, 845, a, 'center')
        a = ramp(t, 11.5, .8)
        if a > 0:
            for i, (nm, t0) in enumerate((('straight line', 11.8), ('patch', 16.8))):
                k = ramp(t, t0, .8) * a
                x = 230 + i * 760
                panel(c, x, 320, 700, 420, k, stroke='y' if i else 'line')
                text(c, nm, x + 350, 375, 34, 700, 'y' if i else 'ink', k, 'center')
                up = ramp(t, t0 + 1.2, 1.4, e_io)
                dial(c, x + 190, 560, 130, .35 + .35 * up, 'wind', 'y', k)
                dial(c, x + 510, 560, 130, .62 - .36 * up * i, 'pressure', 'g', k)
            text(c, 'pressure fell too in about 8 cases out of 10', W / 2, 800, 34, 600, 'g', ramp(t, 22.0, .7), 'center')
            note(c, '71-86 % by ocean, when wind rose 0.5 m/s or more; Table D9. Gauges: illustration', W / 2, 838, ramp(t, 22.0, .7), 16, 'muted', 'center')


class Satellite(Scene):
    dur = 49.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (13.0, 'pop'), (19.0, 'ping'), (29.0, 'count'), (38.0, 'stamp_soft')]

    def draw(self, c, t):
        header(c, t, '04', 'the satellite', 'The *whole* storm')
        a = window(t, .6, 28.7, .8, .5)
        if a > 0:
            for i, (key, lab, fg, t0, colr) in enumerate((('grace_sat', 'satellite radar', '8a', .8, 'ink'), ('grace0', 'Aurora', '8d', 13.0, 'g'),
                                                          ('grace1', 'with the patch', '8b', 19.0, 'y'))):
                k = ramp(t, t0, .9) * a
                x = MX + 20 + i * 570
                crop(c, key, x, 330, 520, k, f'Fig. {fg}')
                text(c, lab, x + 260, 308, 30, 600, colr, k, 'center')
            text(c, 'Hurricane Grace, Gulf of Mexico', MX, 944, 28, 400, 'ink', a, kind='italic')
            wind_key(c, 880, 928, a)
            note(c, '× = its recorded position', 1380, 942, a, 17)
        a = ramp(t, 29.0, .8)
        if a > 0:
            scorecard(c, t, [(*S1, -2), (*S2, -2), (*S3, -2), (*S4, -2), (*S5, 41.5)])
            for i, (nm, v0, v1, f, colr, t0, sub) in enumerate((
                    ('the strongest wind: the miss', '12', '10', 'm/s', 'g', 30.0, 'smaller is better'),
                    ('the whole map: the pattern match', '0.77', '0.58', '', 'c', 38.5, '1 is a perfect match'))):
                k = ramp(t, t0, .8, e_expo)
                x = MX + i * 860
                panel(c, x, 330, 820, 440, k, stroke=colr)
                text(c, nm, x + 410, 400, 32, 600, 'ink', k, 'center')
                text(c, v0, x + 220, 590, 108, 700, 'muted', k, 'center')
                kk = ramp(t, t0 + 2.5, .8) * k
                arrow(c, x + 365, 555, x + 450, 555, colr, kk, 6, head=20)
                text(c, v1, x + 610, 590, 108, 700, colr, kk, 'center')
                text(c, f, x + 610, 650, 30, 500, colr, kk, 'center')
                text(c, sub, x + 410, 715, 26, 500, 'muted', k, 'center')
            note(c, '127 satellite images, Section 4.3', W / 2, 825, a, 17, 'muted', 'center')


class Verdict(Scene):
    dur = 24.5
    chapter = 4
    cues = [(0.2, 'whoosh'), (5.0, 'stamp_soft'), (16.5, 'draw')]

    def draw(self, c, t):
        header(c, t, '05', 'verdict', 'Better number, *worse* picture')
        scorecard(c, t, [(*s, -2) for s in (S1, S2, S3, S4, S5)])
        a = window(t, .6, 16.2, .8, .5)
        for i, (key, lab) in enumerate((('grace_sat', 'what the satellite saw'), ('grace1', 'what the patch drew'))):
            k = ramp(t, 1.5 + i * 1.2, .9) * a
            crop(c, key, 420 + i * 600, 300, 480, k)
            text(c, lab, 660 + i * 600, 828, 26, 600, 'ink', k, 'center')
        note(c, 'Fig. 8a, b', 1530, 752, a, 16); note(c, ARXIV, 1530, 780, a, 16)
        a = ramp(t, 16.5, .8)
        if a > 0:
            text(c, 'a real repair: check all three', W / 2, 400, 40, 500, 'muted', a, 'center')
            for i, (s, colr) in enumerate((('the wind', 'y'), ('the pressure', 'g'), ('the shape', 'c'))):
                k = ramp(t, 20.0 + i * .8, .7, e_expo)
                panel(c, 270 + i * 480, 480, 420, 190, k, stroke=colr)
                text(c, s, 480 + i * 480, 595, 52, 400, colr, k, 'center', kind='italic')


class Questions(Scene):
    dur = 13.5
    chapter = 4
    cues = [(0.2, 'whoosh'), (3.5, 'pop')]

    def draw(self, c, t):
        header(c, t, '05', 'verdict', 'To *think* about')
        k = ramp(t, 0, 1.2)
        radar(c, 1500, 600, 270, t, k * .8)
        vortex(c, 1500, 600, 230, t, k, .7)
        rich(c, 'Grade an AI storm on {y:one thing}: what would you pick?', MX, 480, 60, 1000, t, 3.5, .06, .5, 1)
        rich(c, 'And what might it get wrong to please you?', MX, 720, 44, 1000, t, 8.0, .06, .5, 1, base='muted')


class End(Scene):
    dur = 7.5
    fade_out = 1.8
    cues = []

    def draw(self, c, t):
        k = ramp(t, .1, 1.0)
        radar(c, W / 2, 470, 300, t, k * .8)
        vortex(c, W / 2, 470, 260, t, k, .8)
        text(c, ARXIV, W / 2, 870, 44, 600, 'y', k, 'center', kind='mono')
        text(c, 'an unofficial explainer', W / 2, 925, 28, 400, 'muted', k, 'center')
