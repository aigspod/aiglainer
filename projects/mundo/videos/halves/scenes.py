"""Scenes for `halves`. The tank and its day are invented (illustration) and every split keeps its averages exactly. Iterate with
`make preview P=mundo/videos/halves SCENE=X T="2 8 14"`."""
from mundokit import *
from halveslook import WATER
look(**WATER)
VM = 3.6
TANK = VM * .92          # one scale for the big tank in every scene, so no water seems to vanish between two shots
NAMES = ('1 day', '2 × 12 hours', '4 × 6 hours', '8 × 3 hours', '24 × 1 hour')


def _fan(seed, jitter, n=7):
    """Invented versions of one invented day, each averaging 1: the showers' times and sizes vary by `jitter`."""
    r = np.random.default_rng(seed); out = []
    for _ in range(n):
        out.append(showers((8 + 3.4 * jitter * r.normal(), 2.3, .8 * np.exp(.5 * jitter * r.normal())), (17 + 3.4 * jitter * r.normal(), 2.6, 1.2 * np.exp(.5 * jitter * r.normal())), base=.12))
    return out


ACTUAL = showers((9.6, 2.2, .75), (15.6, 2.5, 1.25), base=.12)
BUNCHED, SPREAD = _fan(4, .22), _fan(8, .62)


def versions(c, t, V, x, y, w, h, a=1.0, t0=0.0, act=1.0):
    """A panel of hourly lines: the versions in colour, the actual day in white."""
    rrect(c, x, y, w, h, 18, fill='panel', fa=.55 * a, stroke='line', sw=2, a=a)
    P = lambda v: np.stack([x + 20 + (w - 40) * np.arange(24) / 23, y + h - 14 - (h - 30) * np.asarray(v) / 4.6], 1)
    for i, v in enumerate(V):
        thread(c, P(v), mix(LOOK['mid'], LOOK['low'], .6 * (i % 3) / 2), .75 * a, 3.5, ramp(t, t0 + .28 * i, 1.4, e_io), .6)
    thread(c, P(ACTUAL), 'ink', a * act, 6, 1, .5)


def fall(c, x, y0, y1, u, a=1.0, w=10):
    """A wall dropping in."""
    if u > 0:
        y = lerp(y0 - 500, y0, e_in(clamp(u)))
        rrect(c, x - w / 2, y, w, y1 - y0, w / 2, fill='y', a=a)


class ColdOpen(Scene):
    dur = 27.5
    fade_in = .9
    cues = [(0.3, 'whoosh_soft'), (5.4, 'draw'), (14.8, 'impact_soft'), (22.0, 'whoosh')]

    def draw(self, c, t):
        a = 1 - ramp(t, 10.6, .7)
        X, W_ = 160, 1600
        if a > 0:
            k = ramp(t, .1, .9) * a
            water(c, t, 560, 130, 800, 300, .78, k, r=22)
            big(c, 'one day of rain', 960, 310, 54, 'ground', k * ramp(t, .8, .7), 'center')
            kg = ramp(t, 4.4, 2.2, e_lin) * 25
            for i in range(24):
                q = e_back(clamp(kg - i)) * a
                if q > 0:
                    x = X + i * (W_ + 10) / 24; w = (W_ + 10) / 24 - 10
                    water(c, t, x, 560 + 40 * (1 - q), w, 320, 0, clamp(q), r=10)
                    text(c, '?', x + w / 2, 742 + 5 * math.sin(3 * t + i), 46, 500, 'y', clamp(q) * ramp(t, 7.2 + .05 * i, .5), 'center', kind='italic')
            hours_axis(c, X, 925, W_, a * ramp(t, 6.4, .7), 24, 10)
        b = ramp(t, 10.9, .9)
        if b > 0:
            u = ramp(t, 14.4, 5.2, e_io); deep = ramp(t, 21.8, 4.8, e_lin) * 3
            x, y, w, h = 260, 300, 1400, 480
            if deep <= 0:
                if t < 14.9:
                    water(c, t, x, y, w, h, 1 / TANK, b, r=12)
                else:
                    P, Q = DAY[0], DAY[1]; mv = e_io(clamp((t - 15.8) / 3.4))
                    for j in range(2):
                        water(c, t, x + j * (w / 2 + 4), y, w / 2 - 4, h, lerp(P[0], Q[j], mv) / TANK, b, r=12, lit=.6 * math.sin(math.pi * mv))
                fall(c, x + w / 2, y, y + h, ramp(t, 14.3, .6, e_lin), b, 12)
                for s, xx, tt in (('before noon', x + w / 4, 17.7), ('after noon', x + 3 * w / 4, 19.2)):
                    text(c, s, xx, y - 34, 46, 600, 'ink', b * ramp(t, tt, .7), 'center')
            else:
                lev = min(3, 1 + int(deep)); split(c, t, lev, clamp(deep - int(deep)) if deep < 3 else 1, x, y, w, h, TANK, b)
                big(c, 'one split at a time', 960, 925, 62, 'y', ramp(t, 23.0, .9), 'center')
        tag(c, ILLUS, MX, 1014, ramp(t, 1, 1))


class Title(TitleCard):
    LINE1, LINE2, SIZE = 'Watch this AI', 'split a day', 108

    def art(self, c, t):
        x, w = 1030, 790; k = ramp(t, .1, .8)
        for i in range(5):
            kk = k * ramp(t, .2 + .7 * i, .9); y = 120 + i * 168
            if i == 0:
                cells(c, t, DAY[0], x, y, w, 145, VM, kk, 6)
            else:
                split(c, t, i - 1, ramp(t, .3 + .7 * i, 1.5, e_lin), x, y, w, 145, VM, kk, 6)
        tag(c, 'illustration', x + w / 2, 1000, k, 'center', 16)


class Why(Scene):
    dur = 24.5
    chapter = 0
    cues = [(0.2, 'whoosh'), (5.6, 'draw'), (12.4, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '01', 'the missing hours', 'One number *per day*')
        a = 1 - ramp(t, 11.2, .7)
        if a > 0:
            # a week of days: every day's hours sink into one level
            r = np.random.default_rng(5); sq = ramp(t, 6.0, 2.6, e_io)
            for d in range(7):
                v = showers((r.uniform(3, 21), r.uniform(1.2, 3.5), r.uniform(.4, 1.6)), (r.uniform(3, 21), r.uniform(1.2, 3), r.uniform(.1, .9)), base=.12) * (.5 + 1.1 * r.random()); v = v * min(1, 4.4 / v.max())
                x = 120 + d * 243; k = a * ramp(t, .8 + .18 * d, .8); cw = 222 / 24
                for i in range(24):
                    q = lerp(v[i], v.mean(), sq); h = 90 * q
                    rrect(c, x + i * cw, 820 - h, cw + (.6 if sq > .9 else -1.6), h, 2, fill=mix(LOOK['mid'], LOOK['low'], .35), a=k)
                rrect(c, x - 8, 400, 238, 428, 14, stroke='y' if sq > .9 else 'line', sw=2.5, a=k)
                text(c, 'MTWTFSS'[d], x + 111, 880, 30, 600, 'muted', k, 'center', kind='mono')
                text(c, f'{v.mean():.1f}', x + 111, 800 - 90 * v.mean(), 46, 600, 'y', k * ramp(t, 8.0 + .12 * d, .5), 'center', kind='mono')
        text(c, 'average rainfall per hour, in millimeters', 960, 950, 34, 500, 'ink', .9 * a * ramp(t, 8.2, .7), 'center')
        b = ramp(t, 11.6, .9)
        if b > 0:
            cx = 960; y = 350
            L = [('the day’s averages', 12.8), ('the days around it', 14.6), ('the season', 16.0), ('the landscape', 17.2)]
            for i, (s, tt) in enumerate(L):
                k = b * ramp(t, tt, .7); yy = y + i * 130
                rrect(c, 120, yy, 520, 96, 20, fill='panel', fa=.9 * k, stroke='y' if i == 0 else 'faint', sw=2.5, a=k); text(c, s, 380, yy + 62, 40, 600, 'ink', k, 'center')
                draw_poly(c, [(646, yy + 48), (760, yy + 48), (850, 590)], 'y', .6 * k, 3, k)
                u = (t * .55 + i * .23) % 1; glow(c, lerp(700, 850, u), lerp(yy + 48, 590, u), 14, LOOK['warm'], k * math.sin(math.pi * u))
            ka = b * ramp(t, 12.2, .8); glow(c, 935, 590, 130 + 8 * math.sin(3 * t), LOOK['mid'], .55 * ka); circle(c, 935, 590, 74, fill='panel2', stroke='g', sw=4, a=ka); text(c, 'AI', 935, 608, 50, 700, 'ink', ka, 'center')
            arrow(c, 1020, 590, 1110, 590, 'y', b * ramp(t, 18.6, .6), 6, head=20)
            cells(c, t, DAY[4], 1140, 400, 660, 400, VM, b * ramp(t, 18.2, .5), 4, shown=ramp(t, 18.6, 2.4, e_lin) * 25)
            hours_axis(c, 1140, 845, 660, b * ramp(t, 19.4, .7), 21, 4)
        tag(c, ILLUS + ('; inputs: App. C.3' if t > 11.5 else ''), MX, 1014, ramp(t, 1, 1))


class Cut(Scene):
    dur = 24.5
    chapter = 1
    cues = [(0.2, 'whoosh'), (2.4, 'impact_soft'), (12.6, 'whoosh_soft'), (17.4, 'pop')]

    def draw(self, c, t):
        header(c, t, '02', 'the splits', 'The *first* split')
        x, y, w, h = 160, 330, 1600, 480; k = ramp(t, .4, .9)
        V2 = np.array([1.34, .66]); lean = ramp(t, 6.2, 3.2, e_io); alt = ramp(t, 12.6, 1.6, e_io) * (1 - ramp(t, 15.4, 1.4, e_io))
        v = lerp(np.ones(2), DAY[1], lean); v = lerp(v, V2, alt)
        if t < 2.5:
            water(c, t, x, y, w, h, 1 / TANK, k, r=12)
        else:
            for j in range(2):
                water(c, t, x + j * (w / 2 + 5), y, w / 2 - 5, h, v[j] / TANK, k, r=12, lit=.7 * math.sin(math.pi * lean) + .7 * math.sin(math.pi * alt))
        fall(c, x + w / 2, y, y + h, ramp(t, 1.9, .6, e_lin), k, 12)
        ya = y + h * (1 - 1 / TANK)
        line(c, x - 24, ya, x + w + 24, ya, 'y', ramp(t, 3.4, .9), 4, dash=[14, 10]); rrect(c, x + w - 270, ya - 62, 262, 48, 12, fill='ground', fa=.8 * ramp(t, 3.6, .8)); text(c, 'the day’s average', x + w - 20, ya - 28, 32, 500, 'y', ramp(t, 3.6, .8), 'right', kind='italic')
        for j, s in enumerate(('morning half', 'afternoon half')):
            text(c, s, x + w * (.25 + .5 * j), 868, 42, 600, 'ink', ramp(t, 3.0 + .3 * j, .7), 'center'); text(c, '12 hours', x + w * (.25 + .5 * j), 908, 28, 500, 'muted', ramp(t, 3.0 + .3 * j, .7), 'center')
        big(c, 'ask again: another way', 960, 290, 46, 'ink', window(t, 12.9, 16.8), 'center')
        kk = ramp(t, 17.6, .8)
        text(c, f'({v[0]:.2f} + {v[1]:.2f}) / 2 = 1.00', 1760, 250, 44, 600, 'f', kk, 'right', kind='mono')
        tag(c, ILLUS, MX, 1014, k)


class Cascade(Scene):
    """The hero: the same water, cut again and again, filling the frame."""
    dur = 37.0
    chapter = 1
    cues = [(1.2, 'impact_soft'), (8.2, 'impact_soft'), (15.4, 'impact_soft'), (23.6, 'whoosh')]

    def draw(self, c, t):
        s = ramp(t, 22.8, 1.8, e_io)
        us = [1, ramp(t, 1.0, 4.6, e_lin), ramp(t, 8.0, 4.6, e_lin), ramp(t, 15.2, 5.4, e_lin)]
        if s < 1:
            lev = 1 if t < 8 else 2 if t < 15.2 else 3
            x, y, w, h = lerp(110, 470, s), lerp(230, 846, s), lerp(1700, 1340, s), lerp(620, 132, s)      # the glasses shrink into the bottom row
            split(c, t, lev, us[lev], x, y, w, h, lerp(TANK, VM, s), 1, lerp(10, 5, s))
            n = (2, 4, 8, 24); cur = lev + (us[lev] > .1)
            big(c, NAMES[cur], 960, 190, 66, 'y', (1 - s) * ramp(t, (1.0 + .46, 8.0 + .46, 15.2 + .54)[lev - 1] if us[lev] > .1 else 0, .5), 'center')
            hours_axis(c, 110, 905, 1700, (1 - s) * ramp(t, 18.6, .8), 26, 10)
        if s > 0:
            for i in range(5):
                k = ramp(t, 24.3 + .18 * (4 - i), .7) if i < 4 else float(s >= 1); y = 150 + i * 174
                cells(c, t, DAY[i], 470, y, 1340, 132, VM, k, 6 if i < 4 else 5)
                text(c, NAMES[i], 430, y + 82, 36, 600, 'ink', k if i < 4 else ramp(t, 24.6, .5), 'right')
                if i:
                    kk = ramp(t, 25.0 + .7 * (i - 1), .7); hot = (i == 1 and 25.6 < t < 28.8) or (i == 4 and 28.8 < t < 33)
                    cy = y - 21
                    rrect(c, 150 - 70, cy - 27, 140, 54, 27, fill='y' if hot else 'panel2', stroke='y', sw=2.5, a=kk, fa=kk); text(c, f'AI {i}', 150, cy + 12, 32, 700, 'ground' if hot else 'y', kk, 'center')
        tag(c, 'illustration  ·  split sizes 2, 2, 2, 3 are the paper’s (Table 1)', MX, 1024, ramp(t, 1, 1), size=16)


class Promise(Scene):
    """Water runs back up the levels; every parent lights as its children settle."""
    dur = 24.5
    chapter = 1
    cues = [(0.2, 'whoosh'), (9.6, 'draw'), (18.6, 'impact_soft')]

    def draw(self, c, t):
        k = ramp(t, .1, .8)
        up = ramp(t, 9.6, 8.6, e_lin) * 4                        # 0..4: which level has been checked, from the bottom
        for i in range(5):
            y = 130 + i * 176; n = len(DAY[i]); X, W_, g = 200, 1520, 6
            lit = clamp(1 - abs(up - (4 - i)) * 1.1) if t > 9.4 else 0
            cells(c, t, DAY[i], X, y, W_, 130, VM, k, g, lit=lit)
            if i:
                p = len(DAY[i - 1]); pw = (W_ - g * (p - 1)) / p; q = clamp(up - (4 - i) + .4)
                for j in range(p):
                    x = X + j * (pw + g)
                    line(c, x + 4, y - 12, x + pw - 4, y - 12, 'y', .85 * k * e_out(q), 4)
                    if 0 < q < 1:
                        glow(c, x + pw / 2, y - 12 - 30 * q, 26, LOOK['warm'], math.sin(math.pi * q))
        # the promise: one trio, drawn big
        a = window(t, .6, 9.0, .8, .6)
        if a > 0:
            rrect(c, 0, 0, 1920, 1080, 0, fill='ground', fa=.95 * a)
            header(c, t, '02', 'the splits', 'The *promise*', out=8.8)
            m = .75 * math.sin(1.1 * t); m2 = .5 * math.sin(.83 * t + 1.4); v = np.array([1 + m, 1 + m2 - .35 * m, 1 - m2 - .65 * m])
            for j in range(3):
                water(c, t, 480 + j * 330, 330, 300, 480, v[j] / 2.5, a, r=14)
                d = round(v[j] - 1, 2) if j < 2 else -(round(v[0] - 1, 2) + round(v[1] - 1, 2)); text(c, f'{d:+.2f}', 630 + j * 330, 880, 48, 600, 'f' if d > 0 else 'c', a, 'center', kind='mono')
            ya = 330 + 480 * (1 - 1 / 2.5); line(c, 440, ya, 1480, ya, 'y', a, 4, dash=[14, 10])
            text(c, '= 0', 1500, 880, 48, 600, 'y', a, kind='mono')
        big(c, 'the day’s number, back again', 960, 192, 46, 'y', ramp(t, 18.4, .8), 'center')
        tag(c, ILLUS + '; the rule: Eqs. 9-11', MX, 1030, k, size=16)


class Race(Scene):
    """Table 3 bars, then the two kinds of motion drawn at their real jitter."""
    dur = 32.5
    chapter = 2
    cues = [(0.2, 'whoosh'), (4.0, 'whoosh_soft'), (16.4, 'impact_soft'), (21.8, 'draw')]

    def draw(self, c, t):
        a = 1 - ramp(t, 14.8, .7)
        header(c, t, '03', 'the race', 'All at once, or *split by split?*')
        if a > 0:
            p1 = ramp(t, 4.4, 1.2, e_io); p2 = ramp(t, 5.4, 4.6, e_lin) * 4
            for j, (s, x) in enumerate((('one go', 120), ('the splitter', 1000))):
                k = a * ramp(t, 2.4 + 1.2 * j, .8)
                text(c, s, x, 360, 44, 600, 'ink' if j == 0 else 'y', k)
                vv = ramp(t, 8.8, .8)
                if vv > 0:
                    versions(c, t, BUNCHED if j == 0 else SPREAD, x, 400, 800, 360, k * vv, 9.0, ramp(t, 8.8, .8))
                if vv >= 1:
                    continue
                k *= 1 - vv
                if j == 0:
                    cells(c, t, lerp(np.ones(24), DAY[4], p1), x, 400, 800, 360, VM, k, 5)
                else:
                    l = min(3, int(p2)); split(c, t, l, p2 - l if p2 < 4 else 1, x, 400, 800, 360, VM, k, 5)
            big(c, 'close to the actual day, and varied enough', 960, 870, 50, 'ink', a * ramp(t, 9.6, .8), 'center'); text(c, 'white: the actual day    green: seven versions', 960, 925, 30, 500, 'muted', a * ramp(t, 9.6, .8), 'center')
            tag(c, ILLUS, MX, 1014, a)
        b = ramp(t, 15.2, .8) * (1 - ramp(t, 20.8, .7))
        if b > 0:
            for j, (s, v, cc) in enumerate((('one go', .1089, LOOK['low']), ('the splitter', .0961, LOOK['mid']))):
                y = 400 + j * 190; k = ramp(t, 15.4 + .4 * j, 1.3, e_io); L_ = 1250 * v / .115
                text(c, s, 120, y + 78, 46, 600, 'y' if j else 'ink', b); rrect(c, 480, y, 1250, 124, 18, fill='panel', fa=.6 * b)
                rrect(c, 480, y, max(1, L_ * k), 124, 18, fill=cc, a=b)
            xa, xb = 480 + 1250 * .0961 / .115, 480 + 1250 * .1089 / .115
            kk = b * ramp(t, 17.6, .7); line(c, xb, 530, xb, 760, 'y', kk, 3, dash=[10, 8]); arrow(c, xb, 800, xa, 800, 'y', kk, 5, head=16, prog=kk); text(c, '12% less error', xa - 30, 815, 46, 600, 'y', kk, 'right')
            tag(c, 'error score (CRPS), past weather over Europe, daily averages kept: Table 3', MX, 1014, b)
        d = ramp(t, 21.4, .8)
        if d > 0:
            r = np.random.default_rng(7); n = 240; x = np.linspace(0, 1, n); base = np.sin(2 * np.pi * 1.6 * x + .4) + .45 * np.sin(2 * np.pi * 3.7 * x); made = .85 * np.sin(2 * np.pi * 1.6 * x + .95) + .5 * np.sin(2 * np.pi * 3.7 * x + .8)      # another plausible day, as smooth as the real one
            wob = nd.gaussian_filter1d(r.normal(size=n), 1.6); wob /= wob.std()
            pr = ramp(t, 21.8, 6.0, e_lin)
            for j, (s, amp, cc, lab) in enumerate((('one go', .17, 'c', 'too jumpy'), ('the splitter', .012, LOOK['mid'], 'as jumpy as real weather'))):
                y0 = 440 + j * 300; pts = np.stack([480 + 1250 * x, y0 - 82 * (made + amp * wob)], 1); tru = np.stack([480 + 1250 * x, y0 - 82 * base], 1)
                text(c, s, 120, y0 - 10, 46, 600, 'y' if j else 'ink', d); big(c, lab, 120, y0 + 48, 40, cc, d * ramp(t, 26.2 + 2.4 * j, .7))
                thread(c, tru, 'ink', .5 * d, 8, pr); thread(c, pts, cc, d, 4, pr, .8)
            text(c, 'white: real weather   ·   not where the line goes, but how much it jumps', 960, 930, 34, 500, 'ink', .9 * d * ramp(t, 23.4, .8), 'center')
            tag(c, 'illustration; jumpiness score, 1 is ideal: one go 1.19, the splitter 1.01 (Table 3)', MX, 1014, d)


class Catch(Scene):
    dur = 17.5
    chapter = 2
    cues = [(0.2, 'whoosh_soft'), (4.2, 'pop'), (10.0, 'draw')]

    def draw(self, c, t):
        header(c, t, '03', 'the race', 'But there’s a *catch*')
        for j in range(2):
            x0 = 480 if j == 0 else 1330
            n = 1 if j == 0 else 4
            for i in range(n):
                k = ramp(t, .9 if j == 0 else 3.4 + .55 * i, .8, e_back); s = 210
                x = x0 + (0 if n == 1 else (-118 if i % 2 == 0 else 118)); y = 590 + (0 if n == 1 else (-118 if i < 2 else 118))
                if k > 0:
                    glow(c, x, y, s * .8 * k, LOOK['mid'] if j else LOOK['low'], .35 * clamp(k)); rrect(c, x - s / 2 * k, y - s / 2 * k, s * k, s * k, 30, fill='panel2', stroke='y' if j else 'g', sw=4, a=clamp(k))
                    rr = np.random.default_rng(i + 10 * j)
                    P = [(x + (q - 1) * 62 * k, y + (m - 1) * 56 * k) for q in range(3) for m in range(3)]
                    for p in P[:6]:
                        for q in P[3:]:
                            if abs(q[0] - p[0] - 62 * k) < 1:
                                line(c, *p, *q, 'muted', .35 * clamp(k), 1.6)
                    for m, p in enumerate(P):
                        circle(c, *p, 9 * k, fill=mix(LOOK['mid'], LOOK['high'], .5 + .5 * math.sin(3 * t + m + i)), a=clamp(k))
            text(c, 'one go: 1 AI' if j == 0 else 'the splitter: 4 AIs', x0, 900, 44, 600, 'y' if j else 'ink', ramp(t, 1.4 if j == 0 else 4.2, .7), 'center')
        big(c, '4× bigger', 1330, 330, 56, 'c', ramp(t, 6.4, .7), 'center')
        big(c, 'splitting, or size?', 870, 608, 50, 'y', ramp(t, 10.0, .8), 'center')
        tag(c, '57 million numbers to learn in each: App. C.4', MX, 1014, ramp(t, 1, 1))


class Fluid(Scene):
    dur = 32.0
    chapter = 3
    fade_in = .6
    cues = [(0.2, 'whoosh'), (9.0, 'whoosh_soft'), (16.6, 'draw'), (24.4, 'pop')]

    def draw(self, c, t):
        a = 1 - ramp(t, 15.2, .8)
        if a > 0:
            big(c, 'A fairer race: swirling fluid', 120, 190, 62, 'ink', a * ramp(t, .4, .8))
            u = 2 - 2 * math.cos(.42 * t); m = ramp(t, 8.0, 1.6, e_io)
            s = lerp(700, 400, m); field(c, fluid('ns', 0, u), lerp(610, 120, m), lerp(250, 360, m), s, a * ramp(t, .1, .9), relief=.7)
            if m > 0:
                text(c, 'the fluid', 320, 815, 36, 600, 'ink', a * m, 'center')
                field(c, Z['ns_mean'], 580, 360, 400, a * ramp(t, 8.8, .8), frame='y', sw=4); text(c, 'only the average kept', 780, 815, 36, 600, 'y', a * ramp(t, 8.8, .8), 'center')
                kk = a * ramp(t, 11.0, .8)
                for i, n in enumerate((1, 2, 3, 4, 5)):
                    q = kk * ramp(t, 11.2 + .35 * i, .6); y = 372 + i * 78
                    for j in range(n):
                        ww = (560 - 8 * (n - 1)) / n; rrect(c, 1100 + j * (ww + 8), y, ww, 54, 10, fill=mix(LOOK['low'], LOOK['mid'], i / 4), a=q)
                    text(c, f'{n}', 1690, y + 40, 36, 600, 'ink', q, kind='mono')
                text(c, 'same size, more splits', 1400, 815, 36, 600, 'ink', kk, 'center')
            tag(c, 'redrawn from the paper’s simulations (Fig. 10 and its kin); cross-faded by us' if False else 'a simulated fluid, redrawn from the paper; we cross-fade its shown moments', MX, 1014, a)
        b = ramp(t, 15.8, .8)
        if b > 0:
            header(c, t - 15.6, '04', 'the fair test', 'More splits, *more error*')
            V = ((1, .0129), (5, .0159)); X0, Y0, H_ = 420, 880, 480
            for j, (n, v) in enumerate(V):
                k = ramp(t, 16.8 + 1.2 * j, 1.4, e_io); x = X0 + j * 420; h = H_ * v / .0175
                water(c, t, x, Y0 - H_, 260, H_, v / .0175 * k, b, 'c' if False else (LOOK['mid'] if j == 0 else '#ff8069'), r=18)
                text(c, 'one go' if n == 1 else '5 splits', x + 130, 935, 40, 600, 'ink', b, 'center')
            kk = b * ramp(t, 19.6, .8); big(c, '+23%', 1290, 560, 130, 'c', kk); text(c, 'error', 1296, 620, 42, 600, 'ink', kk)
            big(c, 'So why split?', 1290, 780, 72, 'y', ramp(t, 24.4, .8))
            tag(c, 'CRPS 0.0129 and 0.0159, Navier-Stokes, 32 moments, 3 runs; similar total size: Table 8', MX, 1014, b)


class Honest(Scene):
    """Ninety in a hundred: balls land inside or outside the promised band."""
    dur = 29.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (6.4, 'draw'), (13.4, 'draw'), (19.0, 'draw')]

    def draw(self, c, t):
        header(c, t, '04', 'the fair test', 'Does it mean what it *says?*')
        a = 1 - ramp(t, 12.4, .7)
        if a > 0:
            r = np.random.default_rng(13); X, Y, W_, H_ = 240, 600, 1440, 250
            k = a * ramp(t, 1.0, .8)
            rrect(c, X, Y - H_ / 2, W_, H_, 24, fill=LOOK['mid'], fa=.22 * k, stroke=LOOK['mid'], sw=3, a=k); text(c, '“I’m 90% sure it’s in here”', 960, 420, 48, 600, LOOK['mid'], a * ramp(t, 4.0, .7), 'center', kind='italic')
            out = {7}; n_in = 0
            for i in range(10):
                q = ramp(t, 7.0 + .42 * i, .55, e_lin)
                if q <= 0:
                    continue
                ty = Y + (r.random() - .5) * 170 if i not in out else Y + 205
                x = X + 90 + i * 140; y = lerp(250, ty, e_in(q)); ok = i not in out
                if q >= 1 and ok: n_in += 1
                glow(c, x, y, 46, LOOK['warm'] if ok else '#ff8069', a); circle(c, x, y, 19, fill='y' if ok else 'c', a=a)
            text(c, f'{n_in} in 10' if t > 7.5 else '', 960, 925, 56, 700, 'y', a, 'center', kind='mono')
            tag(c, ILLUS, MX, 1014, a)
        b = ramp(t, 12.9, .8)
        if b > 0:
            for j, (s, e, tt, cc) in enumerate((('one go', 9.5, 13.6, 'c'), ('5 splits', 2.0, 18.4, 'f'))):
                y = 420 + j * 230; k = ramp(t, tt, 1.4, e_io); kb = b * ramp(t, tt - .5, .7)
                text(c, s, 120, y + 70, 48, 600, 'ink', kb)
                rrect(c, 480, y, 1240, 108, 18, fill='panel', fa=.6 * kb, stroke='line', sw=2, a=kb); rrect(c, 480, y, 1240 * e / 10 * k + 1, 108, 18, fill=cc, a=kb)
                text(c, f'off by {e:g} points' if e > 5 else 'off by 2', 500 + (1240 * e / 10 * k if e < 5 else 0) + 10, y + 72, 46, 700, 'ground' if e > 5 else 'f', kb * ramp(t, tt + 1, .6))
            text(c, 'average miss, in percentage points', 480, 385, 32, 500, 'muted', b)
            for q in (0, 2, 4, 6, 8, 10):
                xx = 480 + 124 * q; line(c, xx, 780, xx, 796, 'muted', b, 3); text(c, str(q), xx, 832, 30, 500, 'muted', b, 'center', kind='mono')
            line(c, 480, 780, 1720, 780, 'muted', b, 3)
            big(c, 'a worse score, but promises you can trust more', 960, 925, 58, 'y', ramp(t, 23.6, .8), 'center')
            tag(c, 'average coverage error 0.095 and 0.020 (Table 8); the same fluid test', MX, 1014, b)


class Payoff(Scene):
    dur = 22.5
    chapter = 3
    cues = [(0.2, 'whoosh_soft'), (14.0, 'impact_soft'), (17.2, 'whoosh_soft')]

    def draw(self, c, t):
        k = ramp(t, .1, .8)
        lev = ramp(t, 13.6, 7.2, e_lin) * 4
        if t < 13.4:
            for j, (s, s2, x, tt) in enumerate((('all at once', 'often a lower error score', 140, .6), ('split by split', 'often a better sense of doubt', 1000, 9.4))):
                q = k * lerp(.45, 1, ramp(t, tt, .8)) * (1 - ramp(t, 12.8, .6))
                versions(c, t, BUNCHED if j == 0 else SPREAD, x, 360, 780, 380, q, .8 + .5 * j)
                text(c, s, x + 390, 300, 50, 600, 'ink', q, 'center'); big(c, s2, x + 390, 830, 48, 'y', ramp(t, tt + 1.2, .8) * (1 - ramp(t, 12.8, .6)), 'center')
        else:
            l = min(3, int(lev)); split(c, t, l, lev - l if lev < 4 else 1, 160, 260, 1600, 560, VM, ramp(t, 13.3, .7), 10)
            for s, t0, t1 in (('decide the big things first', 14.8, 17.1), ('keep the promise', 17.2, 19.2), ('then go finer', 19.3, 99)):
                big(c, s, 960, 180, 66, 'y', window(t, t0, t1, .6, .4), 'center')
        tag(c, ILLUS, MX, 1014, k)


def _year():
    """An invented year: 1 value, 4 quarters, 12 months, every level averaging to the one above."""
    q = DAY[2] / DAY[2].mean(); m = np.array([[.7, 1.1, 1.2], [1.3, 1.0, .7], [.8, 1.25, .95], [1.15, 1.1, .75]]); m /= m.mean(1, keepdims=True)
    return [np.array([1.]), q, (q[:, None] * m).ravel()]


YEAR = _year()


class End(EndCard):
    QUESTION = 'If all you had was one number for a {y:whole year,} what would you split it into first?'
    T_LINK = 10.0

    def art(self, c, t):
        n = int(clamp((t - 3) / 2.2, 0, 2))
        cells(c, t, YEAR[2] if t > 8 else YEAR[n], 460, 600, 1000, 170, 3.2, .8 * ramp(t, 2.0, 1), 8)
