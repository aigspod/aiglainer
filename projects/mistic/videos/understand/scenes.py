"""Scenes for `understand`: the orchestra picture is ours and labelled; maps are crops of the paper's figures; charts are typed
from the tables named in each docstring. Iterate with `make preview P=mistic/videos/understand SCENE=X T="2 8 14"`."""
from orchkit import *


class ColdOpen(Scene):
    """A warm Pacific, rain and wind joining in (illustration)."""
    dur = 36.0
    fade_in = 0.8
    cues = [(0.4, 'whoosh_soft'), (11.0, 'draw'), (22.0, 'pop'), (28.0, 'whoosh_soft')]

    def draw(self, c, t):
        x, y, w = 150, 220, 1620
        real = window(t, 1.0, 10.6, 2.0, .8)
        ai = ramp(t, 21.0, 3.0)
        kin = ramp(t, 11.0, 1.0)
        seats(c, x, y, w, ramp(t, 0.1, 1.2), 'ocean', max(real, ai), t)
        if kin > 0:
            rrect(c, x - 30, y - 30, w + 60, w * SEAT_H + 60, 26, stroke='g', sw=5, a=kin)
            rrect(c, x + 24, y - 54, text_width('inside the AI', 26, 600, 'mono') + 40, 48, 10, fill='#f5efe3', fa=kin)
            text(c, 'inside the AI', x + 44, y - 21, 26, 600, 'g', kin, kind='mono')
        px, py = seat_xy(225, 0, x, y, w)
        kp = window(t, 15.5, 24.5, .8, .8)
        if kp > 0:
            yy = py - 150 + 60 * ramp(t, 17.5, 1.6, e_io)
            arrow(c, px, yy - 130, px, yy + 40, HOT, kp, 12, head=34)
            rrect(c, px - 150, yy - 196, 300, 62, 14, fill='#f5efe3', fa=.94 * kp)
            text(c, 'a warm Pacific', px, yy - 152, 42, 400, HOT, kp, 'center', kind='italic')
        for k in (window(t, 3.5, 10.6, 1.0, .6), ramp(t, 23.5, 1.0)):
            cx, cy = seat_xy(192 + 8 * math.sin(t * .3), 26, x, y, w)
            cloud(c, cx, cy, 1.5, k, t)
            for j in range(3):
                ax, ay = seat_xy(176, -14 - 7 * j, x, y, w)
                arrow(c, ax + 60, ay, ax - 40, ay, GUST, k * .9, 5, head=16, dash=[10, 9])
        kl = window(t, 4.0, 10.6, .8, .5)
        text(c, 'El Niño', px + 60, py + 170, 60, 400, HOT, kl, 'center', kind='italic')
        kq = ramp(t, 28.2, .8)
        if kq > 0:
            panel(c, 340, 905, 1240, 110, kq, stroke='y', fa=.96)
            text(c, 'Did it work that out?', 400, 976, 40, 600, 'ink', kq)
            text(c, 'Or did they hand it the answer?', 1520, 976, 42, 400, 'y', kq * ramp(t, 31.0, .7), 'right', kind='italic')
        tag(c, ILLUS, x, 880, ramp(t, 1.5, .8))


class Title(TitleCard):
    LINE1, LINE2, SIZE = 'Does this AI', 'understand El Niño?', 96

    def art(self, c, t):
        sheets(c, 1130, 740, 560, ramp(t, .1, 1.0), {0: ('ocean', ramp(t, .6, 1.5)), 1: ('rain', ramp(t, 1.6, 1.5)), 2: ('wind', ramp(t, 2.2, 1.5))}, t,
               gap=125, lift=ramp(t, .4, 2.0, e_io), labels=False)
        tag(c, ILLUS, 1480, 900, ramp(t, 1.5, .8), 'center')


class Package(Scene):
    """The loop: warm water, rain, winds (textbook background; illustration)."""
    dur = 37.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (5.0, 'pop'), (16.0, 'pop'), (21.4, 'pop'), (29.0, 'draw')]

    def draw(self, c, t):
        header(c, t, '01', 'the push', 'Why does it *matter?*', out=11.8)
        ks = window(t, 1.0, 11.8, .7, .5)
        for x, s1, s2, colr, t0 in ((MX, 'knows how the parts connect', 'new weather? it can work it out', WET, 6.0), (1000, 'knows what usually comes next', 'new weather? who knows', 'muted', 8.5)):
            kk = ks * ramp(t, t0, .7)
            panel(c, x, 430, 800, 260, kk, stroke=colr, fa=.97)
            text(c, s1, x + 50, 545, 44, 700, colr, kk); text(c, s2, x + 50, 615, 34, 400, 'ink', kk, kind='italic')
        t = t - 12.0
        if t < 0:
            return
        header(c, t, '01', 'the push', 'El Niño is a *package*')
        nodes = [((860, 420), 'warm water', 'spreads east', HOT, 1.0), ((1220, 800), 'rain', 'moves with it', WET, 4.5), ((500, 800), 'winds', 'weaken', GUST, 9.5)]
        links = [(0, 1, 5.5), (1, 2, 10.5), (2, 0, 12.5)]
        for i, j, t0 in links:
            (x0, y0), (x1, y1) = nodes[i][0], nodes[j][0]
            d = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / d, (y1 - y0) / d
            k = ramp(t, t0, 1.0, e_io)
            g = .5 + .5 * math.sin(2.5 * t - 2 * i) if t > 14 else 1
            arrow(c, x0 + ux * 155, y0 + uy * 155, x1 - ux * 155, y1 - uy * 155, 'muted', k * (.55 + .45 * g), 6, head=22, prog=k)
        for (x, y), s1, s2, colr, t0 in nodes:
            k = ramp(t, t0, .8, e_expo)
            if k <= 0:
                continue
            with layer(c, k):
                circle(c, x, y, 128, fill='#fffdf7'); circle(c, x, y, 128, stroke=colr, sw=6)
                text(c, s1, x, y + 2, 40, 700, colr, 1, 'center')
                text(c, s2, x, y + 42, 26, 500, 'muted', 1, 'center')
        kq = ramp(t, 17.0, .8)
        if kq > 0:
            rich(c, '{y:Move one part…}', 1400, 400, 44, 440, t, 17.1, .05, .5, kq)
            rich(c, '…and the rest should follow, if it knows the links.', 1400, 470, 32, 400, t, 19.5, .05, .5, kq)
        tag(c, 'illustration', MX, 980, ramp(t, 1, .8))


class Orchestra(Scene):
    """Aurora learns by guessing six hours ahead; its inside as an orchestra seated like a map (Sec. 2.1)."""
    dur = 34.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (11.0, 'draw'), (20.0, 'whoosh_soft'), (26.0, 'pop')]

    def draw(self, c, t):
        header(c, t, '01', 'the push', 'An orchestra, seated like a *map*')
        k1 = window(t, 0.6, 10.8, .8, .5)
        if k1 > 0:
            for i, (lab, x) in enumerate((('the weather now', 170), ('six hours later', 1290))):
                kk = k1 * ramp(t, .8 + i * 4.0, .8)
                seats(c, x, 400, 460, kk, 'rain', .7 + .3 * i, t + i, sheet=True)
                text(c, lab, x + 230, 630, 30, 600, 'ink', kk, 'center')
            ka = k1 * ramp(t, 2.5, .8)
            rrect(c, 790, 380, 340, 210, 26, fill='panel', fa=ka, stroke='g', sw=5, a=ka)
            text(c, 'Aurora', 960, 500, 54, 400, 'g', ka, 'center', kind='italic')
            arrow(c, 660, 485, 770, 485, 'muted', ka, 5, head=18); arrow(c, 1150, 485, 1260, 485, 'muted', ka, 5, head=18)
            text(c, 'guess, check, adjust, over decades of past weather', 960, 760, 36, 400, 'y', k1 * ramp(t, 6.0, .7), 'center', kind='italic')
        k2 = ramp(t, 11.0, 1.2)
        if k2 > 0:
            lift = ramp(t, 23.5, 3.5, e_io)
            f = {0: ('ocean', .75 * ramp(t, 12, 2)), 1: ('rain', .7), 2: ('wind', .8), 3: ('rain', .3)}
            sheets(c, 420, 700, 1000, k2, f, t * 1.6, gap=125, lift=lift)
            kb = window(t, 13.5, 20.0, .7, .5)
            text(c, '132.7 million numbers at one stage', 1800, 980, 26, 600, 'muted', ramp(t, 12.5, .7), 'right', kind='mono')
            text(c, 'louder', 1600, 600, 44, 400, HOT, kb, kind='italic')
            text(c, 'softer', 1600, 670, 32, 400, CHILL, kb, kind='italic')
            ks = window(t, 20.5, 24.0, .6, .5)
            if ks > 0:
                for lab, u, v in (('Peru', 284 / 360, (68 + 10) / 132), ('Indonesia', 115 / 360, (68 + 2) / 132)):
                    x, y = sheet_xy(u, v, 0, 420, 700, 1000, 125)
                    circle(c, x, y, 16, stroke='y', sw=5, a=ks)
                    line(c, x, y - 18, x, y - 130, 'y', ks, 3)
                    text(c, lab, x, y - 142, 34, 600, 'y', ks, 'center')
            tag(c, 'illustration (our picture); the map seating is real', MX, 980, k2)


class Slips(Scene):
    """The probe (a listener) and the push (slips), repeated at 20 steps (Sec. 2.3, 3.2, 4.1)."""
    dur = 28.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (12.0, 'draw'), (14.5, 'pop'), (20.0, 'tick'), (23.0, 'pop')]

    def draw(self, c, t):
        header(c, t, '01', 'the push', 'A listener, then *slips*')
        X, Y, WW = 330, 640, 900
        push = ramp(t, 20.0, 5.0, e_lin)
        sheets(c, X, Y, WW, ramp(t, .4, .9), {0: ('ocean', .3 + .9 * push), 1: ('rain', .25 + .85 * push), 2: ('wind', .2 + .8 * push), 3: ('wind', .25 * push)},
               t * 1.5, gap=118)
        k1 = window(t, 1.5, 11.8, .8, .5)
        if k1 > 0:
            lx, ly = 1640, 520
            for j in range(4):
                u = (t * .45 + j / 4) % 1
                p = paint('y', k1 * (1 - u) * .8, stroke=5)
                c.drawArc(skia.Rect.MakeXYWH(lx - 220 + 150 * u, ly - 70, 60, 140), -70, 140, False, p)
            circle(c, lx + 30, ly, 78, fill='#fffdf7', a=k1); circle(c, lx + 30, ly, 78, stroke='y', sw=6, a=k1)
            text(c, 'listener', lx + 30, ly + 10, 30, 600, 'y', k1, 'center')
            kk = k1 * ramp(t, 6.0, .8)
            text(c, 'how warm is', lx + 30, 660, 30, 500, 'muted', kk, 'center')
            text(c, "Aurora's Pacific?", lx + 30, 702, 34, 400, HOT, kk, 'center', kind='italic')
        k2 = ramp(t, 12.0, .8)
        if k2 > 0:
            rng = np.random.default_rng(4)
            for i in range(30):
                n = i % 4
                u, v = .42 + .34 * rng.random(), .32 + .4 * rng.random()
                x, y = sheet_xy(u, v, n, X, Y, WW, 118)
                t0 = 12.6 + i * .16
                kk = ramp(t, t0, 1.1, e_io)
                a = ramp(t, t0, .3) * (1 - .55 * ramp(t, 20, 1))
                up = not (n and u < .52)
                slip(c, lerp(1640, x, kk), lerp(380, y - 14, kk) - 120 * math.sin(math.pi * kk), .78, (rng.random() - .5) * 26, a, up)
            kl = window(t, 13.0, 19.8, .7, .5)
            slip(c, 1520, 700, 1.0, -5, kl, True); text(c, 'a bit louder', 1570, 712, 32, 500, 'ink', kl)
            slip(c, 1520, 790, 1.0, 4, kl, False); text(c, 'a bit softer', 1570, 802, 32, 500, 'ink', kl)
        k3 = ramp(t, 20.0, .8)
        if k3 > 0:
            text(c, 'every step, for five days', 1440, 480, 32, 600, 'ink', k3)
            for i in range(20):
                on = push * 20 > i
                rrect(c, 1440 + (i % 10) * 36, 510 + (i // 10) * 36, 28, 28, 6, fill=HOT if on else 'faint', fa=k3)
            text(c, '20 steps of 6 hours', 1440, 620, 22, 500, 'muted', k3, kind='mono')
            kt = ramp(t, 23.0, .7)
            rich(c, 'listener = a {yi:probe}', 1440, 710, 34, 420, t, 23.0, .04, .5, kt)
            rich(c, 'the push = {yi:steering}', 1440, 765, 34, 420, t, 24.5, .04, .5, kt)
        tag(c, ILLUS, MX, 980, ramp(t, 1, .8))


# Fig. 6 panels as fractions of the whole figure (observed, steered; El Niño row) and their colour bars
P6A, P6C = (.044, .099, .349, .407), (.686, .099, .991, .407)
B6A, B6C = (.036, .836, .356, .925), (.676, .836, .996, .925)


class Followed(Scene):
    """Fig. 6a, c (moisture); Table C7 (0.88, 6/6); App. C3 and Table C6 (8.3 K vs 1.35 K, ratio ours)."""
    dur = 38.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (4.5, 'pop'), (9.5, 'ping'), (16.0, 'draw'), (26.5, 'pop')]

    def draw(self, c, t):
        header(c, t, '01', 'the push', 'What *followed*')
        ww = 780
        for (P, B, x, lab, t0) in ((P6A, B6A, MX + 10, 'real El Niño days, compared with ordinary days', .6), (P6C, B6C, 1010, 'what the push changed by day five', 4.5)):
            k = ramp(t, t0, .9)
            text(c, lab, x, 312, 30, 600, 'ink', k)
            w, h = figcard(c, 'fig6', x, 340, w=ww, a=k, src=P)
            figcard(c, 'fig6', x + 60, 340 + h + 30, w=ww - 120, a=k, src=B, pad=6)
            kb = window(t, 16.0, 26.0, .5, .5)
            rrect(c, x + 46, 340 + h + 16, ww - 92, 118, 12, stroke='y', sw=5, a=kb)
        note(c, f'Fig. 6a, c: moisture in the air (total column water vapour)  ·  {ARXIV}', MX, 1015, ramp(t, 1, .8), 16)
        k2 = window(t, 9.5, 15.8, .7, .5)
        if k2 > 0:
            panel(c, 1330, 160, 470, 100, k2, stroke='f', fa=.95)
            text(c, '0.88', 1360, 230, 60, 760, 'f', k2); text(c, 'match in shape', 1530, 205, 26, 600, 'ink', k2); text(c, '1 perfect, 0 none', 1530, 238, 22, 500, 'muted', k2, kind='mono')
        k3 = window(t, 18.5, 26.2, .7, .5)
        if k3 > 0:
            panel(c, 960, 160, 840, 110, k3, stroke='y', fa=.95)
            for i, (lab, v, colr) in enumerate((('average El Niño  1.35 °C', 1.35, 'muted'), ('the push, day five  8.3 °C', 8.3, HOT))):
                kk = ramp(t, 19.5 + i * 1.2, 1.0)
                text(c, lab, 985, 205 + i * 42, 24, 600, 'ink', k3)
                rrect(c, 1330, 187 + i * 42, 440 * v / 8.3 * kk, 24, 5, fill=colr, fa=k3)
        k4 = ramp(t, 26.5, .7)
        if k4 > 0:
            panel(c, 1180, 160, 620, 100, k4, stroke='f', fa=.95)
            for i in range(6):
                kk = ramp(t, 27.0 + i * .35, .5, e_back)
                circle(c, 1225 + i * 46, 210, 17 * kk, fill='f', a=k4)
            text(c, 'six regions of six', 1510, 220, 30, 600, 'ink', k4)


class WhoGot(Scene):
    """App. B1: 38 % of squared probe weight at the surface, 27 + 16 + 19 in the air (3 of 4 levels); the blend argument is ours."""
    dur = 39.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (6.5, 'pop'), (17.0, 'draw'), (28.0, 'ping')]

    def draw(self, c, t):
        header(c, t, '02', 'who got the slips', 'Who got the *slips?*')
        pill(c, 1350, 190, 'our reading, not the paper’s', 'y', ramp(t, 2.5, .7), size=20)
        X, Y, WW = 340, 660, 880
        k = ramp(t, .4, .9)
        sheets(c, X, Y, WW, k, {0: ('ocean', .9 * ramp(t, 7.5, 1.0)), 1: ('rain', .95 * ramp(t, 11.5, 1.0)), 2: ('wind', .95 * ramp(t, 13.0, 1.0)), 3: ('wind', .3 * ramp(t, 13.5, 1.0))}, t * 1.4, gap=122)
        ka = window(t, 6.5, 16.8, .8, .5)
        if ka > 0:
            text(c, 'in an El Niño', 1460, 400, 46, 400, HOT, ka, kind='italic')
            for i, (s, colr, t0) in enumerate((('the ocean', HOT, 8.0), ('the rain', WET, 11.5), ('the wind', GUST, 13.0))):
                kk = ramp(t, t0, .6) * ka
                circle(c, 1476, 470 + i * 62, 13, fill=colr, a=kk); text(c, s, 1506, 481 + i * 62, 34, 600, colr, kk)
            text(c, 'all shift together', 1460, 680, 30, 500, 'muted', ka * ramp(t, 14.0, .6))
        kb = ramp(t, 17.0, .8)
        if kb > 0:
            rng = np.random.default_rng(9)
            i = 0
            for n, m in ((0, 19), (1, 14), (2, 8), (3, 9)):        # 50 slips split 38 / 27 / 16 / 19 %, rounded
                for _ in range(m):
                    u, v = .40 + .36 * rng.random(), .28 + .46 * rng.random()
                    x, y = sheet_xy(u, v, n, X, Y, WW, 122)
                    t0 = (21.0 if n == 0 else 23.5) + (i % 25) * .06
                    kk = ramp(t, t0, .8, e_out)
                    slip(c, x, y - 12 - 90 * (1 - kk), .62, (rng.random() - .5) * 24, ramp(t, t0, .3), rng.random() > .3)
                    i += 1
            bx, bw = 1400, 400
            for lab, frac, y, t0, s1, s2 in (('share of the chairs', .25, 400, 17.5, '1 in 4', '3 in 4'), ('share of the push', .38, 560, 22.0, '38%', '62%')):
                kk = ramp(t, t0, .9)
                text(c, lab, bx, y - 16, 30, 600, 'ink', kk)
                rrect(c, bx, y, bw * frac * kk, 60, 6, fill=HOT, fa=.9); rrect(c, bx + bw * frac + 4, y, (bw * (1 - frac) - 4) * kk, 60, 6, fill=GUST, fa=.9)
                text(c, s1, bx + bw * frac / 2, y + 40, 25, 700, '#ffffff', kk, 'center'); text(c, s2, bx + bw * (1 + frac) / 2, y + 40, 25, 700, '#ffffff', kk, 'center')
            kl = ramp(t, 18.2, .6)
            circle(c, bx + 10, 672, 10, fill=HOT, a=kl); text(c, 'surface', bx + 30, 681, 26, 600, HOT, kl)
            circle(c, bx + 190, 672, 10, fill=GUST, a=kl); text(c, 'air', bx + 210, 681, 26, 600, GUST, kl)
            note(c, 'push = squared probe weight, App. B1', bx, 722, ramp(t, 22.5, .6), 15)
        kc = ramp(t, 28.0, .8)
        if kc > 0:
            rich(c, 'It {g:knows} the link?', bx, 830, 38, 480, t, 28.2, .05, .5, kc)
            rich(c, 'Or the push changed {y:the air directly}?', bx, 885, 38, 420, t, 32.5, .05, .5, kc)
        tag(c, ILLUS, MX, 980, k)


# Table C3, mean pattern correlation over the tropical Pacific (12 variables): block, toward La Niña, toward El Niño
C3 = [('enc.0.0', .62, .71), ('enc.0.5', .60, .71), ('enc.1.0', .57, .69), ('enc.1.9', .59, .68), ('enc.2.0', .61, .70), ('enc.2.7', .63, .71),
      ('dec.0.0', .63, .71), ('dec.1.0', .65, .70), ('dec.2.0', .66, .70)]
# Table C8: ordinary days pushed toward El Niño, dec.2.0
SURF = [('air pressure', .91), ('east-west wind', .76)]        # the best and weakest of four; moisture .90, temperature .88
HIGH = [('east-west wind, ~12 km up', .27), ('500 hPa height, ~5.5 km up', .26)]


class CaseFor(Scene):
    dur = 32.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (5.0, 'count'), (15.0, 'draw')]

    def draw(self, c, t):
        header(c, t, '03', 'two cases', 'Case one: it *worked it out*')
        k = ramp(t, .6, .8)
        text(c, 'pushed at nine stages, first to last', MX, 320, 32, 600, 'ink', k)
        x0, y0, hh = 180, 800, 400
        for v in (0, .5, 1.0):
            line(c, x0 - 10, y0 - v * hh, x0 + 780, y0 - v * hh, 'faint', k, 2)
            text(c, f'{v:g}', x0 - 24, y0 - v * hh + 8, 22, 500, 'muted', k, 'right', kind='mono')
        for i, (lab, ln, en) in enumerate(C3):
            kk = ramp(t, 4.5 + i * .45, .8)
            for d, v, colr in ((0, en, HOT), (32, ln, CHILL)):
                rrect(c, x0 + 14 + i * 85 + d, y0 - v * hh * kk, 29, v * hh * kk, 4, fill=colr, fa=.9 * k)
        text(c, 'first stage', x0 + 14, y0 + 36, 23, 600, 'ink', k); text(c, 'main push', x0 + 755, y0 + 36, 23, 600, 'y', k, 'right')
        legend_item(c, x0 + 14, 880, HOT, 'toward El Niño', k); legend_item(c, x0 + 310, 880, CHILL, 'toward La Niña', k)
        note(c, f'match in shape, averaged over 12 variables (1 = perfect), Table C3  ·  {ARXIV}', MX, 960, k, 15)
        k2 = ramp(t, 15.0, .9)
        if k2 > 0:
            x = 1060
            text(c, 'stop pushing, and most of the warmth stays', x, 320, 32, 600, 'ink', k2)
            w, h = figcard(c, 'figC4', x, 360, w=600, a=k2, src=(0, 0, .364, 1), label='Fig. C4a')
            rich(c, '{b:Black}: pushed at every step.', x, 360 + h + 88, 27, 740, t, 16.5, .03, .5, k2)
            rich(c, '{y:Colours}: push stopped early. Down about a quarter, then nearly level.', x, 360 + h + 128, 27, 740, t, 18.5, .03, .5, k2)


class CaseAgainst(Scene):
    """Tables C7 and C8."""
    dur = 29.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (3.0, 'count'), (12.0, 'pop'), (21.0, 'draw')]

    def draw(self, c, t):
        header(c, t, '03', 'two cases', 'Case two: we *handed it in*')
        k = ramp(t, .6, .8)
        bx, bw = 560, 520

        def bars(rows, y, colr, t0):
            for i, (lab, v) in enumerate(rows):
                kk = ramp(t, t0 + i * .4, .9)
                text(c, lab, bx - 24, y + i * 58 + 30, 27, 500, 'ink', k * ramp(t, t0 + i * .4, .4), 'right')
                rrect(c, bx, y + i * 58, bw, 40, 6, fill='faint', fa=.45 * k)
                rrect(c, bx, y + i * 58, bw * v * kk, 40, 6, fill=colr, fa=k)
                text(c, f'{v:.2f}', bx + bw + 14, y + i * 58 + 30, 25, 700, colr, kk)
        text(c, 'at the surface', MX, 330, 30, 600, 'f', k)
        bars(SURF, 360, 'f', 7.0)
        kh = ramp(t, 9.5, .7)
        text(c, 'higher up', MX, 560, 30, 600, 'r', kh)
        if kh > 0:
            bars(HIGH, 590, 'r', 9.8)
        note(c, 'match with observed El Niño days, ordinary days pushed toward El Niño, day five', MX, 780, k, 16)
        note(c, f'(1 = perfect, 0 = none), Table C8  ·  {ARXIV}', MX, 808, k, 16)
        k2 = ramp(t, 12.0, .8)
        if k2 > 0:
            panel(c, 1260, 330, 540, 330, k2, stroke=CHILL, fa=.95)
            text(c, 'pushed toward La Niña', 1300, 390, 30, 600, CHILL, k2)
            cloud(c, 1390, 490, 1.2, k2, t, 0)
            text(c, '−0.05', 1500, 520, 76, 760, 'r', k2 * ramp(t, 16, .6))
            text(c, 'clouds: no match (Table C7)', 1300, 590, 27, 500, 'ink', k2); text(c, 'moisture: 0.75', 1300, 626, 27, 500, 'f', k2)
        k3 = ramp(t, 21.0, .8)
        if k3 > 0:
            text(c, 'but five days may be too short', 1260, 760, 38, 400, 'y', k3, kind='italic')
            text(c, 'Neither case wins.', 1260, 830, 46, 700, 'ink', ramp(t, 25.0, .7))


class TheTest(Scene):
    """Our suggestion; not run in the paper."""
    dur = 27.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (3.0, 'pop'), (10.0, 'draw'), (18.0, 'pop')]

    def draw(self, c, t):
        header(c, t, '04', 'the test', 'Slips for the *ocean* only')
        pill(c, 1235, 190, 'our suggestion, not run in the paper', 'y', ramp(t, 1.5, .7), size=20)
        a1 = ramp(t, .4, .9)
        split = ramp(t, 10.0, 1.6, e_io)
        rng = np.random.default_rng(3)
        pts = [(.46 + .3 * rng.random(), .36 + .3 * rng.random(), (rng.random() - .5) * 24, i) for i in range(14)]
        for side in (0, 1):
            if side and split <= 0:
                continue
            w = lerp(900, 620, split)
            X = lerp(480, 200 if side == 0 else 1070, split); Y = lerp(680, 690, split); gap = lerp(122, 105, split)
            a = a1 * (1 if side == 0 else split * ramp(t, 11.0, 1.0))
            join = ramp(t, 12.5, 2.5) if side == 0 else 0
            ow = ramp(t, 5.5, 1.5)
            sheets(c, X, Y, w, a, {0: ('ocean', ow), 1: ('rain', join), 2: ('wind', join)}, t * 1.4, gap=gap, labels=split < .02)
            for u, v, r, i in pts:
                x, y = sheet_xy(u, v, 0, X, Y, w, gap)
                kk = ramp(t, 3.0 + i * .12, .9, e_out)
                slip(c, x, y - 12 - 110 * (1 - kk), .68 * (1 - .2 * split), r, ramp(t, 3.0 + i * .12, .3) * a, True)
        kn = window(t, 5.5, 9.8, .6, .4)
        text(c, 'the air: no slips', 1580, 500, 32, 600, 'muted', kn)
        text(c, 'in practice: change only the ocean’s temperature, and keep it warm', 1800, 1010, 24, 500, 'muted', ramp(t, 6.0, .7), 'right')
        ky = ramp(t, 11.5, .8)
        text(c, 'the rain comes in by itself', 560, 890, 36, 600, WET, ky, 'center')
        text(c, 'points to a link Aurora learned', 560, 938, 32, 400, 'ink', ramp(t, 14.0, .7), 'center', kind='italic')
        kz = ramp(t, 18.0, .8)
        text(c, 'the rain stays quiet', 1430, 890, 36, 600, 'muted', kz, 'center')
        text(c, 'the push may have carried the answer', 1430, 938, 32, 400, 'ink', ramp(t, 20.5, .7), 'center', kind='italic')
        tag(c, ILLUS, MX, 1010, a1)


class Verdict(Scene):
    dur = 23.0
    chapter = 3
    cues = [(0.2, 'whoosh_soft'), (6.0, 'pop'), (14.0, 'stamp_soft')]

    def draw(self, c, t):
        header(c, t, '04', 'the test', 'Does it *understand?*')
        sheets(c, 1180, 700, 560, ramp(t, .4, .9), {0: ('ocean', .9), 1: ('rain', .9), 2: ('wind', .9)}, t * 1.4, gap=115, labels=False)
        rich(c, 'We can’t say {y:yet}.', MX, 380, 56, 900, t, 2.5, .06, .5)
        rich(c, 'Something like it is in there. Push it, and much of the weather {f:comes along}.', MX, 480, 35, 1000, t, 6.1, .05, .5)
        k = ramp(t, 14.0, .9, e_expo)
        if k > 0:
            panel(c, MX, 650, 940, 240, k, stroke='y', fa=.97)
            rich(c, 'A push tells you what a machine {f:worked out}', MX + 44, 750, 40, 880, t, 14.3, .05, .5, k)
            rich(c, 'only if you know what you {y:handed it}.', MX + 44, 820, 40, 880, t, 17.0, .05, .5, k)
        tag(c, ILLUS, 1480, 900, ramp(t, 1, .8), 'center')


class End(Scene):
    dur = 20.0
    fade_out = 1.6
    cues = [(0.3, 'whoosh_soft'), (12.0, 'pop')]

    def draw(self, c, t):
        kicker(c, 'a question to think about', MX, 250, ramp(t, .2, .7), 'y', 22)
        rich(c, 'Would {y:five days} convince you?', MX, 360, 62, 1300, t, 2.0, .05, .5)
        rich(c, 'Or what else would you want to {g:see}?', MX, 450, 50, 1300, t, 5.0, .05, .5)
        sheets(c, 1080, 780, 600, ramp(t, .5, 1.0), {n: (f, .5 + .5 * math.sin(t * .9 + n * 1.7)) for n, f in enumerate(('ocean', 'rain', 'wind', 'rain'))}, t, gap=72, labels=False)
        k = ramp(t, 12.0, .8)
        text(c, 'Bommer et al., December 2026 (preprint)', MX, 760, 30, 600, 'ink', k)
        text(c, 'arxiv.org/abs/2612.16160', MX, 806, 30, 500, 'g', k, kind='mono')
        text(c, 'an unofficial explainer, not made by the authors', MX, 852, 22, 500, 'muted', k, kind='mono')
