"""Scenes for `day`. Rain maps: redrawn from the paper's Fig. 6. Iterate with `make preview P=mundo/videos/day SCENE=X T="2 8 14"`."""
from mundokit import *

AFTERNOON = showers((15.5, 1.5, 4.0), base=.05)
TWO = showers((5, 1.6, 1.0), (19, 1.8, 1.2), base=.05)


def blend(*steps):
    """Patterns over time: (t, pattern) pairs; returns f(t)."""
    def f(t):
        v = np.array(steps[0][1], float)
        for s, p in steps[1:]:
            v = lerp(v, np.array(p, float), ramp(t, s, 1.6, e_io))
        return v
    return f


class ColdOpen(Scene):
    """Twenty-four hour-maps fall into one; later only outlines are left; then the AI's hours rise."""
    dur = 27.0
    fade_in = .9
    cues = [(0.3, 'whoosh'), (3.6, 'impact_soft'), (8.0, 'pop'), (18.2, 'whoosh_soft'), (21.2, 'whoosh')]

    def draw(self, c, t):
        sq = ramp(t, 1.6, 2.4, e_io)
        cam = Cam(960, 760 - 60 * sq + 60 * ramp(t, 18, 2, e_io), 1180 + 160 * sq - 160 * ramp(t, 18, 2, e_io), 34 + 8 * sq, -14 + .9 * t)
        up = ramp(t, 21.2, 3.0, e_lin)
        europe(c, 'mean', cam, ramp(t, .1, .8))
        if sq < 1:
            stack(c, 'era5', cam, .46 * (1 - sq), ramp(t, .1, .8) * (1 - .7 * sq), 24)
        gone = window(t, 18.0, 22.4, .8, 1.2)
        if gone > 0:
            stack(c, 'era5', cam, .46, gone * .55, 24, ghost=1, edge='muted')
        if up > 0:
            stack(c, 'dis0', cam, .46, 1, 24, shown=up * 25)
        k = window(t, 7.6, 17.8, .8, .6)
        if k > 0:
            x, y = cam(8.5, 62.0); _, yt = cam(8.5, 62.0, .16)
            line(c, x, y, x, yt, 'y', k, 4); circle(c, x, y, 9, fill='y', a=k)
            rrect(c, x - 150, yt - 92, 300, 92, 16, fill='ground', fa=.92 * k, stroke='y', sw=3, a=k)
            text(c, 'one number a day', x, yt - 34, 33, 600, 'y', k, 'center')
            for j, (s, tt, xx) in enumerate((('raining at breakfast?', 11.2, 330), ('a storm at four?', 13.4, 1560))):
                kk = k * ramp(t, tt, .7)
                clock(c, xx, 190, 62, (8, 16)[j] * ramp(t, tt, 1.2, e_io), kk); text(c, s, xx, 300, 33, 500, 'ink', kk, 'center')
        big(c, 'the whole day, in one map', 960, 170, 54, 'ink', window(t, 3.4, 7.3), 'center')
        big(c, 'the hours, written back', 960, 170, 54, 'y', ramp(t, 22.6, .9), 'center')
        tag(c, REAL + '  ·  hours between the paper’s five: our blend', MX, 1014, ramp(t, 2, 1), size=16, bg=True)


class Title(TitleCard):
    LINE1, LINE2, SIZE = 'This AI imagines', 'the missing hours', 100

    def art(self, c, t):
        h = 4 + 1.6 * t; cam = Cam(1440, 620, 980, 40, -16 + 1.5 * t); v = film('dis0', h); k = ramp(t, 0, 1)
        europe(c, v, cam, k); rainfall(c, t, v, cam, k, 1900)
        tag(c, 'rain: one of the AI’s days (Fig. 6)  ·  drops: illustration', 1440, 1010, ramp(t, 1.5, .8), 'center', 16)


class Why(Scene):
    """A century as dots, one per day; then the same water, soft or sudden."""
    dur = 24.5
    chapter = 0
    cues = [(0.2, 'whoosh'), (3.0, 'draw'), (8.0, 'impact_soft'), (12.2, 'whoosh_soft'), (18.6, 'pop')]

    def draw(self, c, t):
        header(c, t, '01', 'the lost hours', 'Why throw *hours* away?', out=11.2)
        a = 1 - ramp(t, 11.3, .7)
        if a > 0:
            u = ramp(t, 2.6, 4.6, e_io); sq = ramp(t, 7.8, 1.2, e_io)
            NX, NY, x0, y0, w, h = 240, 50, 120, 330, 1680, 470
            n = int(u * NX * NY); r = np.random.default_rng(3).random(NX * NY)
            for lv in range(3):
                b = skia.PathBuilder(); any_ = False
                for i in range(lv, n, 3):
                    gx, gy = i // NY, i % NY
                    if sq > 0 and (gy % 24) != 0 and r[i] < sq:
                        continue
                    g_ = 1.2 * sq if gy % 24 == 0 else 0; b.addRect(skia.Rect.MakeXYWH(x0 + gx * w / NX, y0 + gy * h / NY - 12 * g_, 4.6, 6.6 + 24 * g_)); any_ = True
                if any_:
                    c.drawPath(b.detach(), paint(mix(mix(LOOK['low'], LOOK['high'], .15 + .35 * lv), 'y', .85 * sq), a * .9))
            num = int(876600 * u)
            text(c, f'{num:,}', 120, 905, 76, 700, 'ink', a * ramp(t, 2.6, .6) * (1 - ramp(t, 8, .5)), kind='mono')
            text(c, 'hours in a hundred years', 620, 900, 36, 500, 'muted', a * ramp(t, 2.6, .6) * (1 - ramp(t, 8, .5)))
            kk = a * ramp(t, 8.2, .7)
            text(c, '36,525', 120, 905, 76, 700, 'y', kk, kind='mono'); text(c, 'daily averages, often all that’s kept', 430, 900, 36, 500, 'ink', kk)
            tag(c, 'our arithmetic  ·  the squares are illustration', MX, 1010, a)
        b_ = ramp(t, 11.9, .8)
        if b_ > 0:
            g1, g2 = ramp(t, 13.6, 1.6, e_io), ramp(t, 13.9, 2.4, e_io)
            soft_, burst = showers((11, 9, .4), base=.8), showers((16, .62, 5.5), base=.004)
            for j, (v, y, s, s2, g, tt) in enumerate(((soft_, 190, 'softly, all day', 'waters the garden', g1, 16.2), (burst, 585, 'all at once', 'floods the street', g2, 18.8))):
                cells(c, t, v * g, 120, y, 1180, 290, 13.0 if j else 13.0, b_, 8)
                hours_axis(c, 120, y + 328, 1180, b_ * .9, 22)
                text(c, s, 1370, y + 120, 48, 600, 'ink', b_ * ramp(t, 13.8 + j, .7)); big(c, s2, 1370, y + 185, 46, 'y' if j == 0 else 'c', ramp(t, tt, .7))
            tag(c, ILLUS + ': the same rain in both', MX, 1030, b_)


class Glasses(Scene):
    dur = 25.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (4.6, 'draw'), (10.4, 'whoosh_soft'), (12.6, 'whoosh_soft'), (15.6, 'impact_soft')]
    P = staticmethod(blend((0, even()), (10.3, TWO), (12.7, AFTERNOON)))

    def draw(self, c, t):
        header(c, t, '01', 'the lost hours', 'One day, *twenty-four* glasses', out=14.8)
        a = 1 - ramp(t, 15.0, .7)
        X, W_ = 120, 1680
        pour = ramp(t, 4.4, 3.6, e_io)
        if a > 0:
            kt = a * ramp(t, .6, .9)
            water(c, t, 560, 300, 800, 190, .9 * (1 - pour), kt, r=18)
            text(c, 'a day of rain', 1390, 405, 38, 600, 'ink', kt * (1 - ramp(t, 8.2, .5)))
            kg = a * ramp(t, 3.2, .9)
            v = self.P(t) * pour
            cells(c, t, v, X, 600, W_, 330, 8.2, kg, 10, shown=ramp(t, 3.0, 1.4, e_lin) * 25)
            if 0 < pour < 1:
                cw = (W_ + 10) / 24
                for i in range(24):
                    xx = X + cw * (i + .5) - 5
                    if abs(xx - 960) < 400 or True:
                        sx = 960 + (xx - 960) * .46
                        s = min(1, min(pour, 1 - pour) * 9) * a
                        b = skia.PathBuilder(); b.moveTo(sx, 488); b.cubicTo(sx, 560, xx, 530, xx, 925 - 330 * v[i] / 8.2)
                        c.drawPath(b.detach(), paint(LOOK['mid'], .75 * s, stroke=5)); c.drawPath(b.detach(), paint(LOOK['high'], .5 * s, stroke=1.6))
            hours_axis(c, X, 975, W_, kg, 24, 10)
            lab = 'evenly' if t < 10.2 else 'two showers' if t < 12.6 else 'one wild afternoon'
            big(c, lab, 960, 420, 62, 'y', a * ramp(t, 8.6 if t < 10.2 else 10.2 if t < 12.6 else 12.6, .6), 'center')
        b_ = ramp(t, 15.2, .9)
        if b_ > 0:
            for j, (v, s) in enumerate(((even(), 'evenly'), (TWO, 'two showers'), (AFTERNOON, 'one wild afternoon'))):
                y = 130 + j * 290; k = b_ * ramp(t, 15.2 + .25 * j, .8)
                cells(c, t, v, 120, y, 1050, 235, 8.2, k, 6)
                arrow(c, 1200, y + 118, 1300, y + 118, 'y', k * ramp(t, 17 + .25 * j, .6), 5, head=18)
                water(c, t, 1330, y, 180, 235, 1 / 2.2, k * ramp(t, 17.2 + .25 * j, .7), '#ffc46b' if False else None, r=14, lit=.6)
                text(c, s, 1550, y + 105, 36, 600, 'ink', k); text(c, 'same average', 1550, y + 152, 31, 500, 'y', k * ramp(t, 17.5 + .25 * j, .6), kind='italic')
            tag(c, ILLUS, MX, 1030, b_)
        else:
            tag(c, ILLUS, MX, 1030, a)


class Rule(Scene):
    dur = 37.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (9.4, 'draw'), (14.0, 'draw'), (20.6, 'whoosh'), (28.6, 'pop')]

    def draw(self, c, t):
        header(c, t, '02', 'the rule', 'Whatever you *give,* you take', out=19.6)
        a = 1 - ramp(t, 19.8, .7)
        X, W_, Y, H_, VM = 120, 1680, 400, 440, 4.9
        base = Y + H_ * (1 - 1 / VM)
        if a > 0:
            m = ramp(t, 9.4, 1.8, e_io) * (1 - ramp(t, 13.6, 1.2, e_io)); m2 = ramp(t, 13.9, 1.8, e_io)
            d = m * (showers((6, 2.4, 1.3), (16, 2.4, .8), base=.3) - 1) + m2 * (showers((14.5, 2.6, 1.9), base=.25) - 1)
            v = 1 + d; k = a * ramp(t, .8, .9)
            cells(c, t, v, X, Y, W_, H_, VM, k, 10)
            cw = (W_ + 10) / 24
            for i in range(24):
                if abs(d[i]) > .03:
                    x = X + i * cw; y1 = Y + H_ * (1 - v[i] / VM)
                    up = d[i] > 0
                    c.save(); c.clipRect(skia.Rect.MakeLTRB(x + 3, min(base, y1), x + cw - 13, max(base, y1)))
                    c.drawRect(skia.Rect.MakeLTRB(x, min(base, y1), x + cw, max(base, y1)), paint('f' if up else 'c', a * (.55 if up else .32))); c.restore()
            line(c, X - 20, base, X + W_ + 14, base, 'y', a * ramp(t, 4.6, 1), 4, dash=[14, 10])
            text(c, 'the average that was kept', X + W_ + 14, base - 250, 30, 500, 'y', 0)
            big(c, 'the dullest day there is', 960, 350, 50, 'ink', window(t, 1.6, 8.8) * a, 'center')
            kk = a * ramp(t, 10.6, .7)
            up, dn = d[d > 0].sum(), d[d < 0].sum()
            text(c, f'given {up:4.1f}', 620, 350, 42, 600, 'f', kk, 'center', kind='mono'); text(c, f'taken {-dn:4.1f}', 1010, 350, 42, 600, 'c', kk, 'center', kind='mono')
            text(c, 'change in the average: 0', 1480, 350, 34, 600, 'y', kk, 'center', kind='mono')
            hours_axis(c, X, 890, W_, k, 24, 10)
            tag(c, ILLUS + '; the rule is the paper’s Eq. 9', MX, 1010, a)
        b_ = window(t, 20.2, 28.0, .7, .6)
        if b_ > 0:
            # hour-maps stream past on a curved belt
            u = (t - 20.2) * 3.2
            items = []
            for i in range(-2, 16):
                p = i - (u % 1); z = p / 14
                items.append((z, i + int(u)))
            for z, n in sorted(items, reverse=True):
                if not 0 <= z <= 1.02:
                    continue
                s = 1 / (.42 + 2.6 * z); x = 1180 + 620 * (z - .06) * s * .55; y = 590 - 420 * z * s * .4
                w = 600 * s; h = w * 37 / 70 * 1.2
                pane(c, hour_tex('era5', int(n * 2 % 24)), [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2 + 12 * s), (x + w / 2, y + h / 2 + 12 * s), (x - w / 2, y + h / 2)], b_ * clamp((1 - z) * 4) * clamp(z * 10 + .3), LOOK['mid'], 2)
            yr = int(lerp(1979, 2015.99, ramp(t, 20.8, 6.4, e_lin)))
            text(c, str(yr), 120, 300, 130, 700, 'ink', b_, kind='mono'); big(c, 'hour by hour,', 124, 366, 42, 'y', b_); big(c, 'all over Europe', 124, 416, 42, 'y', b_)
            tag(c, 'maps stand in for 37 years of training data', MX, 1030, b_)
        d_ = ramp(t, 28.2, .9)
        if d_ > 0:
            cam = Cam(960, 640, 820, 46, -8 + 1.2 * (t - 28)); europe(c, 'mean', cam, d_)
            L = [('wind', 360, 330), ('temperature', 260, 480), ('damp air', 230, 630), ('pressure', 280, 780), ('the day before', 1600, 330), ('the day after', 1670, 480), ('the date', 1690, 630), ('mountains and sea', 1620, 780)]
            for i, (s, x, y) in enumerate(L):
                k = d_ * ramp(t, 29.0 + .42 * i, .7); q = 1 - k
                w = text_width(s, 36, 600) + 60
                fx, fy = cam.uv(.12 if x < 960 else .88, .2 + .2 * (i % 4))
                draw_poly(c, [(x + (w / 2 if x < 960 else -w / 2), y), (float(fx), float(fy))], 'y', .55 * k, 2.5, k)
                uu = (t * .6 + i * .17) % 1
                glow(c, lerp(x + (w / 2 if x < 960 else -w / 2), float(fx), uu), lerp(y, float(fy), uu), 13, LOOK['warm'], k * math.sin(math.pi * uu))
                rrect(c, x - w / 2 + (-1 if x < 960 else 1) * 60 * q, y - 36, w, 72, 36, fill='panel', fa=.95 * k, stroke='y', sw=2.5, a=k)
                text(c, s, x + (-1 if x < 960 else 1) * 60 * q, y + 12, 36, 600, 'ink', k, 'center')
            big(c, 'more than rain to go on', 960, 190, 56, 'ink', d_, 'center')
            tag(c, 'what goes in: App. C.3; averages for the day itself and its neighbours', MX, 1010, d_)


class Hero(Scene):
    dur = 35.0
    chapter = 2
    fade_in = .9
    cues = [(0.2, 'whoosh_soft'), (5.6, 'whoosh'), (19.4, 'impact_soft'), (20.6, 'whoosh')]

    def draw(self, c, t):
        cam = Cam(960 - 20 * math.sin(.1 * t), 635, 1480 + 60 * ramp(t, 3, 14, e_io) - 60 * ramp(t, 19, 3, e_io), 45 - 5 * ramp(t, 5, 12, e_io), -9 + .5 * t)
        k1, k2 = ramp(t, 5.4, 1.2, e_io), ramp(t, 20.6, 1.2, e_io)
        back = window(t, 15.2, 20.7, .9, .9, e_io)
        key = 'dis0' if t < 19.8 else 'dis1'
        hr = float(np.interp(t, (6.6, 7.55, 8.2, 9.12, 9.9, 18.3), (0, 7, 8, 12, 12.5, 23))) if key == 'dis0' else 23 * ramp(t, 21.4, 11.4, e_lin)      # 'Morning' is said at 7.55, 'Noon' at 9.12
        on = clamp(k1 if key == 'dis0' else k2) * (1 - back * (key == 'dis0'))
        v = Z['rain_mean'] * (1 - on) + film(key, hr) * on if on < 1 else film(key, hr)
        europe(c, v, cam, ramp(t, .1, 1.0), gain=1.08); rainfall(c, t, v, cam, on, 3000)
        kc = ramp(t, 5.6, .7) * on * (1 if key == 'dis0' else ramp(t, 21.6, .5))
        clock(c, 1690, 190, 78, hr, kc); text(c, hhmm(hr), 1690, 318, 34, 600, 'y', kc, 'center', kind='mono')
        big(c, 'the day’s average', 120, 190, 56, 'ink', window(t, .8, 5.4)); big(c, 'the same average, back again', 120, 190, 56, 'y', window(t, 15.8, 20.6, .5, .4))
        big(c, 'version 1', 120, 190, 62, 'y', window(t, 6.0, 15.6, .6, .4)); big(c, 'version 2', 120, 190, 62, 'y', ramp(t, 21.0, .7))
        kd = window(t, 19.2, 21.6, .4, .5)
        if kd > 0:
            with xform(c, 1690, 190, 1, 200 * (1 - ramp(t, 19.2, 1.4, e_out)), 0, 0):
                rrect(c, -58, -58, 116, 116, 22, fill='ink', fa=kd)
                for dx, dy in ((-26, -26), (26, 26), (0, 0), (26, -26), (-26, 26)):
                    circle(c, dx, dy, 10, fill='#14213d', a=kd)
        tag(c, 'from the paper: hours 0, 6, 12, 18, 23  ·  the motion in between and the drops are ours', MX, 1012, ramp(t, 5, 1), size=24, bg=True)


class Compare(Scene):
    dur = 28.5
    chapter = 2
    cues = [(0.2, 'whoosh'), (6.4, 'draw'), (14.4, 'draw')]

    def draw(self, c, t):
        h = 23 * ((ramp(t, .6, 12.4, e_lin)) if t < 13.6 else ramp(t, 14.2, 12.2, e_lin))
        w = 576; ys = 330
        for i, (k, s) in enumerate((('era5', 'the actual day'), ('dis0', 'version 1'), ('dis1', 'version 2'))):
            a = ramp(t, .2 + .25 * i, .9); x = 72 + i * 600
            H_ = flatmap(c, film(k, h), x, ys, w, a, gain=1.1, frame='y' if i == 0 else 'line', sw=4 if i == 0 else 2, radius=16)
            text(c, s, x + w / 2, ys + H_ + 56, 38, 600, 'y' if i == 0 else 'ink', a, 'center')
            for (bx, by, rx, ry), t0, t1 in (((.60, .16, .30, .17), 6.4, 13.4), ((.46, .84, .30, .15), 14.4, 99)):
                kk = window(t, t0 + .25 * i, t1, .9, .5)
                if kk > 0:
                    c.drawArc(skia.Rect.MakeXYWH(x + (bx - rx) * w, ys + (by - ry) * H_, 2 * rx * w, 2 * ry * H_), -90, 360 * ramp(t, t0 + .25 * i, 1.1, e_io), False, paint('y', kk, stroke=5))
        big(c, 'the big band: in all three', 960, 215, 60, 'ink', window(t, 6.6, 13.6), 'center')
        big(c, 'the small showers: different every time', 960, 215, 60, 'ink', ramp(t, 14.8, .8), 'center')
        clock(c, 1770, 190, 62, h, ramp(t, .6, .8)); text(c, hhmm(h), 1690, 202, 30, 600, 'y', ramp(t, .6, .8), 'right', kind='mono')
        tag(c, 'from the paper: hours 0, 6, 12, 18, 23  ·  the motion in between is our blend', 960, 985, ramp(t, 1, 1), 'center', size=24)


class Negative(Scene):
    dur = 25.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (4.0, 'whoosh_soft'), (6.4, 'blip'), (16.4, 'draw'), (19.4, 'pop')]
    D0 = showers((8, 2.0, .9), (17, 2.3, 1.1), base=.1)
    D1 = None

    def draw(self, c, t):
        header(c, t, '02', 'the rule', 'Less than *no rain*')
        r = np.random.default_rng(8); g = np.array([-.5, -.42, .16, .14, -.35, .2, .6, .9, .5, .2, .15, -.5, -.4, .16, .1, .3, .5, .8, .6, .1, .16, .15, -.5, -.36]); g = 1.75 * (g - g.mean())
        neg = self.D0 + g
        cut = np.maximum(neg, 0)
        lo, hi = 0., 3.
        for _ in range(50):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if np.maximum(neg - m, 0).mean() > 1 else (lo, m)
        fix = np.maximum(neg - lo, 0)
        u1, u2, u3 = ramp(t, 3.6, 2.2, e_io), ramp(t, 16.2, 1.2, e_io), ramp(t, 19.2, 2.0, e_io)
        v = lerp(lerp(lerp(self.D0, neg, u1), cut, u2), fix, u3)
        X, W_, Z0, U = 120, 1680, 740, 88; cw = (W_ + 10) / 24; k = ramp(t, .8, .9)
        for i in range(24):
            x = X + i * cw; w = cw - 10
            water(c, t, x, Z0 - 400, w, 400, max(v[i], 0) * U / 400, k)
            if v[i] < -.005:
                hh = -v[i] * U
                rrect(c, x, Z0 + 4, w, hh, 8, fill='c', fa=.85 * k, a=k)
        line(c, X - 20, Z0 + 2, X + W_ + 10, Z0 + 2, 'ink', k, 4); text(c, 'below zero', X - 2, Z0 + 125, 34, 600, 'c', k * u1 * (1 - u2))
        av = v.mean(); ya = Z0 - av * U
        line(c, X - 20, Z0 - U, X + W_ + 10, Z0 - U, 'y', k, 3, dash=[12, 10])
        kk = k * ramp(t, 16.4, .7)
        col_ = 'f' if abs(av - 1) < .004 else 'c'
        text(c, f'average {av:.2f}', 1800, 262, 46, 600, col_, kk, 'right', kind='mono'); text(c, 'should be 1.00', 1800, 308, 28, 500, 'y', kk, 'right', kind='mono')
        kn = window(t, 9.2, 15.8, .7, .5)
        big(c, 'about one in four of its hourly values, at first', 960, 935, 50, 'c', kn, 'center')
        big(c, 'below zero becomes zero', 960, 935, 50, 'ink', window(t, 16.2, 18.9, .5, .4), 'center'); big(c, 'and every wet hour gives a little back', 960, 935, 50, 'f', ramp(t, 19.4, .7), 'center')
        tag(c, ILLUS + '; the share and the fix: App. B.3, Table 16 (28% of hours and places)', MX, 1030, k)


class Score(Scene):
    dur = 28.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (4.0, 'draw'), (12.0, 'impact_soft'), (20.4, 'draw')]

    def draw(self, c, t):
        header(c, t, '04', 'how good?', 'Ninety-six days it had *never seen*', out=19.0)
        a = 1 - ramp(t, 19.2, .7)
        if a > 0:
            m = ramp(t, 10.6, 1.2, e_io)
            for i in range(96):
                k = a * ramp(t, 2.6 + i * .045, .4, e_back)
                x = lerp(330 + (i % 16) * 80, 330 + (i % 16) * 80, m); y = 350 + (i // 16) * 80
                rrect(c, x, y, 62 * k + .1, 62 * k + .1, 10, fill=mix(LOOK['low'], LOOK['mid'], ((i * 37) % 17) / 17), fa=.85 * k * (1 - m))
            R = (('this AI', .0961, LOOK['mid'], 11.0), ('the best rival AI', .1376, '#8fa3c7', 11.4), ('the smoothest curve', .1841, '#5c6d90', 11.8))
            for i, (s, v, cc, t0) in enumerate(R):
                k = ramp(t, t0, 1.6, e_io) * a; y = 340 + i * 185
                text(c, s, 120, y + 72, 42, 600, 'ink' if i else 'y', a * ramp(t, t0, .6))
                L_ = 1130 * v / .1841
                if k > 0:
                    water(c, t, 610, y, 1150, 115, 0, a * ramp(t, t0, .6), r=16)
                    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(610, y, L_ * k, 115), 16, 16), True)
                    g = skia.GradientShader.MakeLinear([skia.Point(610, y), skia.Point(610, y + 115)], [col(mix(cc, '#ffffff', .35), a), col(cc, a), col(mix(cc, LOOK['low'], .4), a)], [0, .3, 1])
                    c.drawRect(skia.Rect.MakeXYWH(610, y, L_, 115), skia.Paint(Shader=g)); c.restore()
            text(c, 'average error: shorter is better', 610, 312, 34, 600, 'ink', a * ramp(t, 10.8, .6))
            kk = a * ramp(t, 14.4, .8); xa, xb = 610 + 1130 * .0961 / .1841, 610 + 1130 * .1376 / .1841
            line(c, xa, 468, xa, 512, 'y', kk, 4); arrow(c, xb, 490, xa + 8, 490, 'y', kk, 5, head=18, prog=kk); text(c, '30% less error', xb + 24, 502, 40, 600, 'y', kk)
            tag(c, 'error score (CRPS) over seven weather variables: Table 3  ·  this AI is the larger, step-by-step model', MX, 985, a * ramp(t, 11, .8))
        b_ = ramp(t, 19.95, .6)
        if b_ > 0:
            big(c, 'one day over Europe', 960, 230, 62, 'ink', b_, 'center')
            tt = clamp((t - 20.6) / 3.15) * 3.15
            for i, (s, T_, y, cc) in enumerate((('this AI', .507, 400, 'y'), ('image-style AIs', 3.15, 660, 'muted'))):
                p = clamp(tt / T_); X0, X1 = 560, 1700
                text(c, s, 120, y + 62, 42, 600, 'y' if i == 0 else 'ink', b_)
                rrect(c, X0, y, X1 - X0, 100, 50, stroke='line', sw=3, a=b_)
                if p > 0:
                    rrect(c, X0, y, max(100, (X1 - X0) * p), 100, 50, fill=LOOK['mid'] if i == 0 else 'faint', fa=.8 * b_)
                glow(c, X0 + 50 + (X1 - X0 - 100) * p, y + 50, 60, LOOK['mid'] if i == 0 else LOOK['warm'], b_)
                text(c, ('about 0.5 s' if i == 0 else 'about 3 s') if p >= 1 else f'{min(tt, T_):.1f} s', 1720, y + 150, 36, 600, cc, b_, 'right', kind='mono')
            tag(c, 'time per version on one H100 chip: Table 13', MX, 985, b_)


class Caution(Scene):
    dur = 18.5
    chapter = 3
    cues = [(0.2, 'whoosh_soft'), (4.4, 'impact_soft'), (6.6, 'whoosh_soft'), (10.2, 'pop')]

    def draw(self, c, t):
        a = ramp(t, .1, .9); cam = Cam(800, 770, 1000, 36, -10 + .6 * t)
        europe(c, 'mean', cam, a, edge='y' if t > 4.2 else None)
        stack(c, 'dis0', cam, .40, a * lerp(.25, .85, ramp(t, 6.2, 1.0)), 12); big(c, 'a bit too sure of itself', 1420, 625, 38, 'c', ramp(t, 8.3, .7))
        x, y = cam.uv(1, .75); k = ramp(t, 4.2, .7)
        text(c, 'the average', 1420, 830, 40, 500, 'ink', k); big(c, 'exact', 1420, 895, 74, 'y', k)
        line(c, float(x) + 14, float(y), 1395, 850, 'y', k, 3)
        k = ramp(t, 6.6, .7); x, y = cam.uv(1, .6, .3)
        text(c, 'the hours', 1420, 480, 40, 500, 'ink', k); big(c, 'a good story', 1420, 550, 74, LOOK['mid'], k)
        line(c, float(x) + 14, float(y), 1395, 500, LOOK['mid'], k, 3)
        k = ramp(t, 10.2, .7)
        rrect(c, 120, 150, 830, 86, 43, fill='panel', fa=.95 * k, stroke='c', sw=3, a=k); text(c, 'climate simulations: not tried yet', 535, 207, 42, 600, 'ink', k, 'center')
        tag(c, BLEND, MX, 1014, a, size=16, bg=True)


class Payoff(Scene):
    """One map, two days rising out of it."""
    dur = 19.0
    chapter = 3
    cues = [(0.2, 'whoosh_soft'), (7.4, 'whoosh'), (12.6, 'whoosh')]

    def draw(self, c, t):
        s = ramp(t, 7.2, 2.0, e_io); a = ramp(t, .1, .9)
        big(c, 'not the lost day', 960, 190, 62, 'ink', window(t, 1.6, 7.0), 'center'); big(c, 'many days that could have been it', 960, 170, 62, 'y', ramp(t, 8.0, .9), 'center')
        for j, (key, x) in enumerate((('dis0', 520), ('dis1', 1400))):
            cam = Cam(lerp(960, x, s), 800, lerp(1120, 690, s), 35, (-14 if j == 0 else 2) + .8 * t)
            if s > 0 or j == 0:
                europe(c, 'mean', cam, a * (1 if j == 0 else s))
            stack(c, key, cam, .50, a * s, 16, shown=ramp(t, 8.2 + .8 * j, 4.4, e_lin) * 17)
        tag(c, 'two of the AI’s days, one average (Fig. 6)  ·  hours between the paper’s five: our blend', MX, 1014, a, size=16, bg=True)


class End(EndCard):
    QUESTION = 'If someone handed you {y:several possible versions} of one lost day, what would you use them for?'

    def art(self, c, t):
        for i in range(5):
            k = ramp(t, 3.0 + .35 * i, 1.0); x = 330 + i * 315
            cam = Cam(x, 690 + 10 * math.sin(t + i), 290, 40, -12 + 2 * t)
            europe(c, ('dis', i % 2, (0, 1, 2, 3, 4)[(i * 2) % 5]), cam, .85 * k, halo=.4)
        tag(c, 'illustration: moments from two of its days', 960, 1012, ramp(t, 4.5, .8), 'center', 22)
