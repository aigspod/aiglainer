"""Scenes for `skip`. Maps: the paper's Fig. 6 via decokit; levels in Glasses: Fig. 5d (data/curves.json); the machine, web, observer and glasses are ours."""
from skipkit import *

FULL, SKIP, INP = ('graphcast', 'z500', 'full'), ('graphcast', 'z500', 'skip'), ('graphcast', 'z500', 'input')
MAPSRC = 'maps redrawn from the paper (Fig. 6)  ·  valid 12 UTC, 10 March 2020'


def card(key):
    return flat_img(key, 700, coast=.9)


def earthcard():
    return _earth()


@functools.lru_cache(maxsize=1)
def _earth():
    return flat_img(np.zeros((283, 496), np.float32), 700, coast=1.0)


class ColdOpen(Scene):
    """The machine runs; then its sixteen slabs slide away and the light crosses the gap."""
    dur = 36.0
    fade_in = 0.9
    cues = [(0.4, 'whoosh_soft'), (9.2, 'draw'), (19.0, 'whoosh'), (32.0, 'pop')]

    def draw(self, c, t):
        z = ramp(t, 0, 36, e_lin)
        o = (640 - 30 * z, 712, .97 + .04 * z)
        out = 16 * 1.0 * ramp(t, 19.2, 4.2, e_io)
        k = [clamp(out * 1.35 - i * 1.0 - 0 + 0) for i in range(16)] if out < 16 else [1] * 16
        pulse = None
        if 1.5 < t < 9.0:
            pulse = lerp(IN_X, OUT_X, ramp(t, 2.0, 6.5, e_smooth))
        elif 9.4 < t < 17.5:
            pulse = lerp(-40, NS * STEP, ((t - 9.4) / 4.2) % 1)
        elif 26.5 < t < 32.2:
            pulse = lerp(IN_X, OUT_X, ramp(t, 27.4, 4.2, e_io))
        ra = ramp(t, 7.6, 1.0) * (1 - ramp(t, 19.5, 1.2)) if t < 22 else ramp(t, 31.4, 1.0)
        machine(c, t, o, ramp(t, 0, 1.2), k, pulse, earthcard(), card(FULL) if t < 22 else card(SKIP), res_a=ra)
        if t < 9.6:
            x, y = iso(IN_X, -230, 130, o); text(c, 'now, and six hours ago', 200, 505, 44, 500, 'ink', window(t, 1.6, 9.0), kind='italic')
            kn = window(t, 6.6, 9.2); text(c, 'six hours', 1640, 480, 44, 500, 'y', kn, kind='italic'); text(c, 'from now', 1640, 532, 44, 500, 'y', kn, kind='italic')
        text(c, '16 stages', 1260, 960, 64, 400, 'y', window(t, 9.8, 18.4), 'center', kind='italic')
        text(c, 'skipped', 1260, 960, 64, 400, 'y', window(t, 21.0, 30.6), 'center', kind='italic')
        text(c, 'a forecast', 1260, 960, 64, 400, 'y', ramp(t, 32.0, .8), 'center', kind='italic')
        tag(c, 'illustration (our picture); the maps coming out are from the paper', MX, 1066, ramp(t, 1.5, .8), size=15)


class Title(TitleCard):
    LINE1, LINE2, SIZE = 'They skipped this', "AI's whole middle", 88

    def art(self, c, t):
        machine(c, t, (1120, 800, .62), ramp(t, .1, 1.0), [1.0] * 16, None, earthcard(), card(SKIP), glow=.0)
        tag(c, ILLUS, 1800, 1010, ramp(t, 1.5, .8), 'right')


class Parts(Scene):
    """Reader, web of points, drawer (Sec. 2a). The web is a simplified mesh."""
    dur = 40.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (9.2, 'pop'), (18.0, 'whoosh_soft'), (34.5, 'draw')]

    def draw(self, c, t):
        k1 = 1 - ramp(t, 17.4, 1.6, e_io)
        if k1 > 0:
            f = ramp(t, 17.0, 2.0, e_in)
            o = (600 - 560 * f, 705 + 60 * f, .95 + .9 * f)
            a = k1 * ramp(t, .2, .9)
            pulse = lerp(IN_X, OUT_X, ((t - 1) / 7.5) % 1) if t > 1 else None
            machine(c, t, o, a, 0, pulse, earthcard(), card(FULL))
            for s, x, y, colr, t0 in (('reads the map', 300, 508, READ, 9.2), ('draws the map', 1715, 500, DRAW, 13.6)):
                text(c, s, x, y, 46, 500, colr, k1 * ramp(t, t0, .7), 'center', kind='italic')
        header(c, t, '01', 'the machine', 'Read, *talk,* draw')
        k2 = ramp(t, 18.2, 1.4)
        if k2 > 0:
            x, y, r = 960, 622, 375 + 30 * ramp(t, 18, 8, e_io)
            lon = -30 + 1.2 * (t - 18)
            dead = ramp(t, 35.0, 1.4)
            globe(c, None, x, y, r, lon, 30, k2)
            web(c, t, x, y, r, lon, 30, k2, talk=ramp(t, 23.0, 1.5) * (1 - dead), dead=dead * .88)
            kw = window(t, 24.0, 28.6)
            text(c, 'every stage:', 1480, 560, 34, 500, 'muted', kw); text(c, 'news goes one', 1480, 620, 50, 400, 'y', kw, kind='italic'); text(c, 'step further', 1480, 675, 50, 400, 'y', kw, kind='italic')
            ks = window(t, 29.2, 34.8, .6, .6)
            if ks > 0:
                u = ramp(t, 30.0, 4.6, e_io)
                lo, la = lerp(-34, -9, u), lerp(42, 53, u)
                sx, sy, _ = globe_xy(lo, la, x, y, r, lon, 30)
                for i in range(3):
                    with xform(c, sx, sy, 1, -t * 110 + 120 * i):
                        p = skia.PathBuilder(); p.moveTo(0, 0); p.cubicTo(20, -4, 46, 10, 44, 50)
                        c.drawPath(p.detach(), paint('#ffffff', ks, stroke=9))
                circle(c, sx, sy, 10, fill='#ffffff', a=ks)
                ix, iy, _ = globe_xy(-8, 53, x, y, r, lon, 30)
                line(c, ix + 14, iy - 10, 1440, 420, 'y', ks, 2); text(c, 'Ireland', 1452, 425, 40, 500, 'y', ks)
            text(c, 'no middle,', 1480, 590, 50, 400, 'y', dead, kind='italic'); text(c, 'no news', 1480, 650, 50, 400, 'y', dead, kind='italic')
        tag(c, 'illustration (our picture); the real web has 40,962 points', MX, 1066, ramp(t, 1, .8), size=15)


class Lazy(Scene):
    """The do-nothing forecast, then change maps (Fig. 6's convention)."""
    dur = 27.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (11.4, 'draw'), (21.0, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '01', 'the machine', 'The *laziest* forecast')
        m = ramp(t, 10.6, 1.6, e_io)
        lon = -25 + .9 * t
        ka = ramp(t, .3, 1.0)
        g = ramp(t, 11.2, 2.6) * (1 - ramp(t, 21.2, 2.0, e_io))
        sep = 400 * (1 - m)
        if m < 1:                                          # now = six hours later: the same Earth twice
            globe(c, None, 960 + sep, 622, 330 + 75 * m, lon, 35, ka * ramp(t, 4.5, 1.2) * (1 - m), res=.8)
            text(c, 'now', 960 - sep, 1015, 38, 500, 'ink', ka * (1 - m), 'center', kind='italic')
            text(c, 'six hours from now', 960 + sep, 1015, 38, 500, 'ink', ramp(t, 4.8, .8) * (1 - m), 'center', kind='italic')
            text(c, '=', 960, 655, 90, 400, 'y', ramp(t, 6.5, .6) * (1 - ramp(t, 10.2, .5)), 'center')
        globe(c, F() * g if g > 0 else None, 960 - sep, 622, 330 + 75 * m, lon, 35, ka)
        kl = ramp(t, 12.6, .8)
        legend(c, 1425, 600, kl, 'will fall', 'will rise', w=150, size=27)
        text(c, 'the lazy forecast:', 1425, 700, 34, 500, 'muted', ramp(t, 21.6, .7)); text(c, 'no change', 1425, 760, 56, 400, 'y', ramp(t, 22.0, .7), kind='italic')
        tag(c, MAPSRC, MX, 1066, window(t, 12, 21))


def two(c, t, var, a1, a2, lon, lat, x1=530, x2=1390, y=625, r=350, u=1.0, res=.85):
    globe(c, F('graphcast', var, 'full') * u, x1, y, r, lon, lat, a1, res=res)
    globe(c, F('graphcast', var, 'skip') * ramp(a2, 0, 1, e_lin), x2, y, r, lon, lat, a2, res=res)


class Reveal(Scene):
    """Fig. 6, GraphCast 500 hPa geopotential: full vs no blocks; 0.82 (Sec. 3c)."""
    dur = 33.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (10.5, 'whoosh_soft'), (25.0, 'pop')]

    def draw(self, c, t):
        header(c, t, '02', 'what came out', 'Far from *blank*', out=None)
        m = ramp(t, 8.6, 1.6, e_io)
        lon, lat = lerp(-60, 60, t / 33), lerp(40, -38, e_smooth(clamp((t - 11.5) / 9)))
        r = lerp(395, 350, m)
        globe(c, F() * ramp(t, 1.0, 2.2), lerp(960, 530, m), 640, r, lon, lat, ramp(t, .2, 1.0), res=lerp(1, .85, m))
        k2 = ramp(t, 9.6, 1.0)
        globe(c, F(col='skip') * ramp(t, 11.0, 2.0), 1390, 640, 350, lon, lat, k2, res=.85)
        kk = ramp(t, 10.0, .8)
        text(c, 'all 16 stages', 530, 1028, 40, 500, 'ink', kk, 'center', kind='italic'); text(c, 'none of them', 1390, 1028, 40, 400, 'y', kk, 'center', kind='italic')
        legend(c, 1450, 600, window(t, 3.0, 8.4), 'falls', 'rises', w=150, size=27)
        ks = ramp(t, 24.2, .9, e_expo)
        if ks > 0:
            circle(c, 960, 640, 104 * ks, fill='panel', a=.96); circle(c, 960, 640, 104 * ks, stroke='y', sw=4)
            text(c, '0.82', 960, 655, 72, 700, 'y', ks, 'center'); text(c, '1 = perfect', 960, 692, 19, 500, 'muted', ks, 'center')
        tag(c, MAPSRC, MX, 1066, ramp(t, 2, .8), size=15)


class Noon(Scene):
    """Fig. 6, GraphCast 2 m temperature: no blocks vs full; 0.94; radiative forcing is an input (Sec. 3b-c)."""
    dur = 23.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (6.4, 'draw'), (16.4, 'pop')]

    def draw(self, c, t):
        header(c, t, '02', 'what came out', 'Morning in *Africa*')
        m = ramp(t, 5.6, 1.8, e_io)
        lon, lat = lerp(-2, 38, t / 23), 6
        if m < 1:
            for key, x in (('full', 530), ('skip', 1390)):
                xx = lerp(x, 960, m)
                a = ramp(t, .2, .9) * (1 if key == 'skip' else 1 - m)
                globe(c, F('graphcast', 't2m', key) * ramp(t, .4, 1.6), xx, 640, lerp(350, 400, m), lon, lat, a, gain=1.15, res=.85)
        else:
            # sunlight sweeping in from the east
            g = skia.GradientShader.MakeRadial(skia.Point(1560, 420), 900, [col('#fff0c0', .34 * ramp(t, 7.4, 2)), col('#ffb45e', .12 * ramp(t, 7.4, 2)), col('#ffb45e', 0)], [0, .4, 1])
            c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=g))
            globe(c, F('graphcast', 't2m', 'skip'), 960, 630, 400, lon, lat, 1, gain=1.15)
            sx, sy = 1600, lerp(760, 330, ramp(t, 7.0, 11.0, e_smooth))
            circle(c, sx, sy, 62, fill='#ffe3a0', glow=110, a=ramp(t, 7.0, 1.5))
            kh = ramp(t, 16.4, .8)
            if kh > 0:
                for i in range(7):
                    u = (t * .5 + i / 7) % 1
                    yy = sy + (i - 3) * 60
                    x0, y0 = lerp(sx - 80, 1330, u), lerp(sy, 640 + (i - 3) * 70, u)
                    line(c, x0, y0, x0 - 46, y0 + (640 + (i - 3) * 70 - sy) * .12, '#ffe3a0', kh * math.sin(math.pi * u), 6)
        kk = window(t, .8, 5.6)
        text(c, 'all 16 stages', 530, 1028, 40, 500, 'ink', kk, 'center', kind='italic'); text(c, 'none of them', 1390, 1028, 40, 400, 'y', kk, 'center', kind='italic')
        ks = window(t, 2.6, 5.4, .8, .4)
        if ks > 0:
            circle(c, 960, 640, 104 * ks, fill='panel', a=.96); circle(c, 960, 640, 104 * ks, stroke='y', sw=4)
            text(c, '0.94', 960, 655, 72, 700, 'y', ks, 'center'); text(c, '1 = perfect', 960, 692, 19, 500, 'muted', ks, 'center')
        kn = ramp(t, 7.6, .8)
        text(c, 'none of', MX, 600, 52, 400, 'y', kn, kind='italic'); text(c, 'the 16 stages', MX, 662, 52, 400, 'y', kn, kind='italic')
        legend(c, MX, 760, kn, 'cools', 'warms', w=130, size=25)
        tag(c, MAPSRC, MX, 1066, ramp(t, 1, .8), size=15)


class Window(Scene):
    """The authors' suggestion (Sec. 3c): two input times, local context, position and time encodings. Illustration."""
    dur = 35.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (5.0, 'whoosh_soft'), (12.4, 'pop'), (23.0, 'pop')]

    def draw(self, c, t):
        f = ramp(t, 4.4, 2.2, e_io)
        if f < 1:
            x, y, r = 960, 620, 400 * (1 + 2.6 * f ** 2)
            V, _, _ = ico(); Q = _rot_for(t); me = int(np.argmax(Q[:, 2]))
            yy = y + 0
            with layer(c, 1 - ramp(t, 5.4, 1.2, e_io)):
                globe(c, None, x, yy, r, -20, 25, ramp(t, 0, .8), res=min(1, 400 / r))
                web(c, t, x, yy, r, -20, 25, 1, talk=1 - ramp(t, .8, 1.6), dead=.9 * ramp(t, 1.2, 1.8), me=me)
        k = ramp(t, 5.0, 1.8, e_io)
        if k > 0:
            hour = .12 + .5 * ramp(t, 22.0, 12.0, e_io)
            with layer(c, k):
                sky(c, 0, 0, W, H, t, 1, hour, .02 * t, stars=150, glowx=.62)
                hill(c, 0, 0, W, H, 1, .84)
                px, py = 830, 862
                R = 250 + 10 * math.sin(t)                    # the small patch it can see
                c.drawOval(skia.Rect.MakeXYWH(px - R * 1.7, py - 48, R * 3.4, 120), paint('#ffb75e', .16, blur=26))
                person(c, px, py, 1.25)
            kp = window(t, 7.0, 12.0)
            if kp > 0:
                with layer(c, kp):
                    with xform(c, 1010, 700, 1, 8):
                        rrect(c, 0, 0, 92, 166, 14, fill='#0b0610', stroke=GLASS, sw=3)
                        rrect(c, 10, 14, 72, 136, 6, fill='#20142a')
                        text(c, 'no', 46, 76, 28, 700, 'muted', 1, 'center'); text(c, 'signal', 46, 106, 22, 600, 'muted', 1, 'center')
            s = .035 * 3
            for i, (lab, x0, sh, t0, rot) in enumerate((('six hours ago', 430, .0, 14.6, -6), ('now', 1240, .16, 12.4, 5))):
                kk = ramp(t, t0, 1.0, e_back)
                fl = 8 * math.sin(t * .8 + i * 2)
                w = lerp(400, 330, ramp(t, 22.0, 1.2, e_io)); xx = lerp(x0, (360, 800)[i], ramp(t, 22.0, 1.2, e_io)); yy = lerp(400, 300, ramp(t, 22.0, 1.2, e_io))
                photo(c, xx, yy + 60 * (1 - kk) + fl, w, lab, 3.0, clamp(kk), rot, sh, .1, 38)
            ka = window(t, 17.6, 21.6)
            arrow(c, 690, 420, 980, 420, 'y', ka, 8, head=28, prog=ramp(t, 17.6, 1.0, e_io))
            x0 = 1180
            for kk, fn, lab, xx in ((ramp(t, 22.8, .8, e_back), lambda a: pin(c, 1180, 290, 118, a), 'where', 1180),
                                    (ramp(t, 24.2, .8, e_back), lambda a: clock(c, 1430, 290, 92, 5.2 + .35 * (t - 24), a), 'what time', 1430),
                                    (ramp(t, 25.6, .8, e_back), lambda a: calendar(c, 1680, 290, 168, a), 'time of year', 1680)):
                fn(clamp(kk)); text(c, lab, xx, 450, 36, 500, 'ink', clamp(kk), 'center', kind='italic')
            text(c, 'maybe enough', 1430, 600, 54, 400, 'y', ramp(t, 29.0, .8), 'center', kind='italic')
        tag(c, 'illustration (our picture) of the authors’ suggestion', MX, 1066, ramp(t, 1, .8), size=15)


def _rot_for(t):
    from skipkit import _rot
    return _rot(ico()[0], -20, 25)


class Waves(Scene):
    """Fig. 6: input change -> no-blocks forecast over the Southern Ocean (waves moved along), then the tropics' tide stripes."""
    dur = 34.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (12.2, 'whoosh_soft'), (22.2, 'draw')]

    def draw(self, c, t):
        header(c, t, '03', 'how it can work', 'The weather’s *habits*')
        sw = ramp(t, 12.2, 2.2, e_io)
        v = F(col='input') * (1 - sw) + F(col='skip') * 1.25 * sw if 0 < sw < 1 else (F(col='input') if sw == 0 else F(col='skip') * 1.25)
        q = ramp(t, 21.6, 2.6, e_io)
        lat = lerp(-52, 4, q); lon = lerp(-60 + .6 * t, 10 + 4 * (t - 23), q)
        globe(c, v, 960, 625, 402, lon, lat, ramp(t, .2, 1.0), gain=lerp(1.0, 1.9, q))
        k1, k2 = window(t, 5.5, 11.8), window(t, 13.0, 21.4)
        text(c, 'the last', MX, 560, 34, 500, 'muted', k1); text(c, 'six hours', MX, 620, 56, 400, 'ink', k1, kind='italic')
        text(c, 'the next six,', MX, 560, 34, 500, 'muted', k2); text(c, 'no middle', MX, 620, 56, 400, 'y', k2, kind='italic')
        if 14.0 < t < 22.0:
            a = window(t, 14.2, 21.2)
            for j in range(4):                                  # drift markers: eastward along 55 S
                u = (t * .22 + j / 4) % 1
                pts = [globe_xy(lon - 75 + 150 * u + d, -57, 960, 625, 436, lon, lat)[:2] for d in np.linspace(0, 12, 8)]
                arrow(c, *pts[0], *pts[-1], 'ink', a * math.sin(math.pi * u), 5, head=18)
        kq = ramp(t, 24.0, .9)
        if kq > 0:
            text(c, 'twice a day', MX, 560, 34, 500, 'muted', kq); text(c, 'a tide in', MX, 620, 56, 400, 'y', kq, kind='italic'); text(c, 'the air', MX, 682, 56, 400, 'y', kq, kind='italic')
            pts = [(1470 + 340 * u, 640 - 70 * math.sin(2 * math.pi * (2 * u) - t * 1.3)) for u in np.linspace(0, 1, 90)]
            draw_poly(c, pts, 'y', kq, 5, prog=ramp(t, 24.0, 2.0)); line(c, 1470, 640, 1810, 640, 'faint', kq, 2)
            text(c, 'one day', 1640, 770, 30, 500, 'muted', kq, 'center', kind='italic')
            text(c, 'pressure (a sketch)', 1640, 545, 26, 500, 'muted', kq, 'center')
        tag(c, 'maps redrawn from the paper (Fig. 6); the no-middle map is brightened a little, and both again for the tide' if t > 12 else MAPSRC, MX, 1066, ramp(t, 2, .8), size=15)


class Glasses(Scene):
    """Fig. 5d (relative MSE by block, GraphCast): z500 0.33 -> 0.01, q500 0.67 -> 0.11. Sec. 3b: 50-85 %, 60-80 %."""
    dur = 38.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (6.0, 'pop'), (15.2, 'draw'), (24.6, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '04', 'what the middle does', 'What’s *left* in the glass')
        b = 16 * ramp(t, 15.0, 7.5, e_smooth)                      # blocks back in
        e = ramp(t, 24.4, 1.4, e_io)
        M = CURVES['mse']['GraphCast']; n = np.arange(17)
        fill = ramp(t, 1.5, 2.2, e_io)
        a = ramp(t, .3, .9) * (1 - e)
        if a > 0:
            o = (290, 800, .5)
            machine(c, t, o, a, [1 - clamp(b - i) for i in range(16)], (lerp(0, NS * STEP, b / 16) if 0 < b < 16 else None), earthcard(), card(FULL) if b > 8 else card(SKIP), gone=.55)
            for x, key, lab, colr, t0 in ((1180, 'z500', 'pressure', '#6f8cff', 7.0), (1610, 'q500', 'moisture', '#46c9c0', 10.6)):
                now = float(np.interp(b, n, M[key]))
                lv = lerp(fill, now, ramp(t, t0, 1.8, e_io))
                glass(c, x, 900, 290, 520, lv, colr, a, t)
                text(c, lab, x, 1000, 40, 500, 'ink', a, 'center', kind='italic')
                kk = a * ramp(t, t0 + 1.2, .6)
                text(c, f'{100 * now:.0f}%', x, 318, 58, 700, colr, kk, 'center')
            text(c, 'the lazy forecast’s error', 1395, 318, 36, 500, 'muted', a * window(t, 2.6, 6.4), 'center')
            text(c, f'{int(round(b))} of 16 stages', 430, 345, 46, 400, 'y', a * ramp(t, 14.6, .7), 'center', kind='italic')
        if e > 0:
            for x, nm, lo, hi, colr, sub in ((560, 'GraphCast', .30, .70, GC, '30 to 70%'), (960, 'Aurora', .50, .85, AU, '50 to 85%'), (1360, 'ArchesWeather', .60, .80, AR, '60 to 80%')):
                kk = e * ramp(t, 24.8 + (x - 560) / 400 * .7, .9)
                glass(c, x, 900, 260, 500, lo * ramp(t, 25.6, 1.6, e_io), colr, kk, t)
                y0, y1 = 900 - 500 * lo, 900 - 500 * hi
                kr = kk * ramp(t, 27.0, .8)
                rrect(c, x - 112, y1, 224, y0 - y1 - 16, 8, fill=colr, fa=.28 * kr)
                text(c, nm, x, 1000, 40, 500, 'ink', kk, 'center', kind='italic'); text(c, sub, x, 338, 44, 700, colr, kr, 'center')
            text(c, 'left with', 1570, 600, 34, 500, 'muted', e); text(c, 'no middle', 1570, 655, 50, 400, 'y', e, kind='italic')
        tag(c, 'our picture; levels from the paper (Fig. 5): error as a share of “nothing changes”' if e < .5 else 'our picture; ranges for most variables, from the paper (Sec. 3b)', MX, 1066, ramp(t, 1, .8), size=15)


class Catch(Scene):
    """The translator in the gap: one affine map, the same at every place (Sec. 2b)."""
    dur = 22.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (5.5, 'draw'), (10.8, 'pop')]

    def draw(self, c, t):
        header(c, t, '04', 'what the middle does', 'The gap wasn’t *empty*')
        drop = ramp(t, 4.8, 1.8, e_io)
        o = (600, 715, .97)

        def lens(c, o):
            if drop <= 0:
                return
            x, dz = 8 * STEP, 500 * (1 - drop)
            q, b = _q(x, 300, 300, -150 + dz, o), _q(x + 40, 300, 300, -150 + dz, o)
            poly(c, [b[0], b[1], q[1], q[0]], 'f', .6 * drop); poly(c, [q[1], b[1], b[2], q[2]], 'f', .45 * drop); poly(c, q, '#12302c', .85 * drop)
            w = lambda u, v: (lerp(lerp(q[0][0], q[1][0], u), lerp(q[3][0], q[2][0], u), v), lerp(lerp(q[0][1], q[1][1], u), lerp(q[3][1], q[2][1], u), v))
            n = 6
            for i in range(n):
                for j in range(n):
                    on = .35 + .65 * max(0, math.sin(t * 2.2 - i * .9 - j * 1.7)) ** 3
                    p = w((i + .5) / n, (j + .5) / n); circle(c, *p, 11, fill=mix('#1f4d45', '#c8ffe8', on), a=drop)
            poly(c, q, None, 1, 'f', 3.5, drop)
        pulse = lerp(IN_X, OUT_X, ((t - 11.0) / 4.5) % 1) if t > 11 else None
        machine(c, t, o, ramp(t, .2, .9), [1] * 16, None, earthcard(), card(SKIP), gone=1.0, gapfill=lens)
        if t > 11:                                             # separate threads: each place on its own
            for j in range(5):
                y, z = -110 + 55 * j, (j % 3 - 1) * 70
                u = ((t - 11) / 3.2 + j * .17) % 1
                x0 = lerp(-20, NS * STEP, u)
                line(c, *iso(-20, y, z, o), *iso(NS * STEP, y, z, o), 'f', .28 * ramp(t, 11, .8), 2)
                circle(c, *iso(x0, y, z, o), 8, fill='#eafff6', a=math.sin(math.pi * u), glow=24)
        text(c, 'a small translator', 1090, 930, 54, 400, 'f', window(t, 6.4, 13.6), 'center', kind='italic')
        text(c, 'one place at a time', 1090, 930, 54, 400, 'f', ramp(t, 14.2, .7), 'center', kind='italic')
        tag(c, ILLUS, MX, 1066, ramp(t, 1, .8), size=15)


from skipkit import _quad as _q


class End(Scene):
    """The no-blocks map becomes the full one (both real; the path between is our blend)."""
    dur = 29.0
    fade_out = 1.8
    cues = [(0.3, 'whoosh_soft'), (12.6, 'pop')]

    def draw(self, c, t):
        u = ramp(t, 6.4, 5.0, e_io)
        m = ramp(t, 11.6, 1.6, e_io)
        v = F(col='skip') if u <= 0 else F() if u >= 1 else grow(u)
        globe(c, v * ramp(t, .4, 1.6), lerp(960, 1420, m), lerp(560, 580, m), lerp(440, 390, m), -40 + 3.2 * t, lerp(-30, 25, ramp(t, 0, 14, e_io)), ramp(t, .1, .9))
        k = window(t, 1.0, 6.2); text(c, 'before the middle', MX, 560, 46, 400, 'y', k, kind='italic')
        k = window(t, 7.0, 11.4); text(c, 'after it', MX, 560, 46, 400, 'ink', k, kind='italic')
        if m > 0:
            kicker(c, 'one to think about', MX, 270, m, 'y', 22)
            rich(c, 'How much of the next few hours', MX, 380, 54, 1000, t, 13.6, .05, .5)
            rich(c, 'is just {y:today’s weather,}', MX, 455, 54, 1000, t, 15.5, .05, .5)
            rich(c, '{y:moving along?}', MX, 530, 54, 1000, t, 17.0, .05, .5)
            k = ramp(t, 23.0, .8)
            text(c, 'Beylich et al., October 2026 (preprint)', MX, 760, 30, 600, 'ink', k)
            text(c, 'arxiv.org/abs/2610.24110', MX, 806, 30, 500, 'g', k, kind='mono')
            text(c, 'an unofficial explainer, not made by the authors', MX, 852, 22, 500, 'muted', k, kind='mono')
        tag(c, BLEND, MX, 1066, window(t, 1, 22.5), size=15)
