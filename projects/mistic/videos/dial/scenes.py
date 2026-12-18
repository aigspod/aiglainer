"""Scenes for `dial` (mistic): the real Pacific, the AI's Pacific, the control desk, the push, what followed, how big, the checks.
The desk and the Pacific sketch are our pictures (labelled); maps are the paper's figures; bars come from NOAA's table, Table C6 and App.
C3, C5, C6. `make preview P=mistic/videos/dial SCENE=X T="2 8 14"`."""
import os, sys, json
import numpy as np
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mistickit import *
HERE = os.path.dirname(os.path.abspath(__file__))      # after the star import, which brings the engine's own HERE

ONI = json.load(open(os.path.join(HERE, 'data', 'oni.json')))
F5C, F5D = (.0755, .699, .4385, .960), (.5375, .699, .9005, .960)          # Fig. 5 c, d: the maps alone
F6A, F6C = (.0445, .0985, .3490, .4045), (.6865, .0985, .9910, .4045)      # Fig. 6 a, c: the maps alone
B1A = (.0415, .0505, .5115, .3005)                                          # Fig. B1a: the map alone


def desk(c, x, y, w, h, t, a=1.0, warm=0.0, cols=34, rows=13, push=0.0):
    """The control desk: rows of faders laid out like a map (illustration). warm lights the equatorial Pacific group; push lifts it."""
    if a <= 0:
        return
    with layer(c, a):
        rrect(c, x - 26, y - 26, w + 52, h + 52, 22, fill='panel', fa=.95)
        rrect(c, x - 26, y - 26, w + 52, h + 52, 22, stroke='line', sw=2)
        cw, ch = w / cols, h / rows
        for r in range(rows):
            for q in range(cols):
                cx, cy = x + (q + .5) * cw, y + (r + .5) * ch
                m = math.exp(-((q - cols * .60) / (cols * .17)) ** 2 - ((r - rows * .5) / 1.35) ** 2)
                base = .5 + .34 * math.sin(q * 2.1 + r * 1.3 + t * (.6 + .25 * ((q * 7 + r * 3) % 5)))
                v = clamp(base * (1 - .35 * push * m) + .62 * push * m)
                line(c, cx, cy - ch * .36, cx, cy + ch * .36, 'muted', .35, 2)
                rrect(c, cx - cw * .26, cy + ch * (.30 - .60 * v) - 4, cw * .52, 8, 3, fill=mix('#8d8791', WARM, clamp(warm * m * 1.5)), fa=.55 + .45 * clamp(m * warm + .2))


def pacific(c, x, y, w, h, t, a, nino):
    """A sketch across the equatorial Pacific: warm pool, rain cloud, trade winds. nino 0 -> 1 slides the pool and rain east (illustration)."""
    if a <= 0:
        return
    with layer(c, a):
        rrect(c, x, y + h * .56, w, h * .44, 18, fill='#23506f', fa=.9)
        cx = x + w * lerp(.20, .56, nino); rw = w * lerp(.17, .27, nino)
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial((0, 0), 1, [col(WARM, .95), col(WARM, 0)]))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y + h * .56, w, h * .44)); c.translate(cx, y + h * .60); c.scale(rw * 1.35, h * .34); c.drawCircle(0, 0, 1, p); c.restore()
        for dx, dy, r in ((-58, 0, 42), (0, -22, 56), (58, 0, 42)):
            circle(c, cx + dx, y + h * .20 + dy, r, fill='#cfd6de', a=1)
        rrect(c, cx - 98, y + h * .20, 196, 42, 20, fill='#cfd6de', fa=1)
        for i in range(8):
            u = (t * .9 + i * .37) % 1
            rx = cx - 84 + i * 24
            line(c, rx, y + h * .30 + u * h * .18, rx - 5, y + h * .30 + u * h * .18 + 18, COOL, 1 - u, 3)
        n = lerp(1.0, .35, nino)
        for i in range(4):
            yy = y + h * .47; x1 = x + w * (.93 - i * .115)
            arrow(c, x1, yy, x1 - w * .085 * n - 10, yy, 'ink', .35 + .6 * n, 3 + 3 * n, head=14)
        text(c, 'Asia', x + 12, y + h * .53, 24, 500, 'muted', 1, kind='mono')
        text(c, 'South America', x + w - 6, y + h * .40, 24, 500, 'muted', 1, 'right', kind='mono')


class ColdOpen(Scene):
    dur = 29.0
    fade_in = 0.6
    cues = [(0.4, 'whoosh_soft'), (9.6, 'whoosh'), (15.5, 'impact_soft')]

    def draw(self, c, t):
        k = window(t, .2, 9.3, .7, .5)
        if k > 0:
            v = ONI['oni'][:]
            x0, y0, w, h = MX + 60, 800, 1180, 470
            text(c, 'The real Pacific, 2026', MX + 40, 190, 56, 600, 'ink', k, kind='display')
            line(c, x0, y0, x0 + w, y0, 'muted', .6 * k, 2)
            bw = w / len(v)
            for i, o in enumerate(v):
                kk = ramp(t, .8 + i * .42, .6) * k
                hh = o / 3 * h * kk
                colr = mix(COOL, WARM, clamp((o + .4) / 1.6))
                rrect(c, x0 + i * bw + 10, y0 - max(hh, 0), bw - 20, abs(hh) + 1, 6, fill=colr, fa=.95 * k)
                if i % 2 == 0 and o > -.1 or i == 0:
                    text(c, ONI['season'][i].split()[0].lower(), x0 + i * bw + bw / 2, y0 + (74 if i else 134), 22, 400, 'muted', kk, 'center', kind='mono')
            kn = ramp(t, 5.6, .6) * k
            text(c, '+2.7 °C', 1420, 440, 130, 700, WARM, kn)
            text(c, 'above normal, in the central Pacific', 1424, 500, 26, 500, 'muted', kn)
            note(c, 'NOAA Oceanic Niño Index, three-month averages', x0, y0 + 180, k, 18)
        k2 = ramp(t, 9.6, .8)
        if k2 > 0:
            w = 775
            text(c, 'Inside an AI', MX + 40, 220, 56, 600, 'ink', k2, kind='display')
            figcard(c, 'fig5', MX + 40, 300, w=w, a=k2, src=F5C)
            text(c, 'the forecast', MX + 40, 755, 30, 600, 'muted', k2, kind='mono')
            k3 = ramp(t, 15.5, .7)
            figcard(c, 'fig5', W - MX - 40 - w, 300, w=w, a=k3, src=F5D)
            text(c, 'the same five-day forecast, pushed', W - MX - 40 - w, 755, 30, 600, WARM, k3, kind='mono')
            note(c, f'Pacific surface temperature, same colour scale  ·  Fig. 5c, d  ·  {ARXIV}', MX + 40, 800, k2, 18)
            kq = ramp(t, 22.0, .7)
            text(c, 'What did the rest of the weather do?', W / 2, 920, 56, 400, 'y', kq, 'center', kind='italic')


class Title(TitleCard):
    LINE1, LINE2, SIZE = 'They switched on', 'El Niño inside an AI', 84

    def art(self, c, t):
        desk(c, 1130, 330, 620, 400, t, ramp(t, 0, 1.0), warm=ramp(t, .8, 1.5), cols=22, rows=11, push=ramp(t, 1.5, 2.5, e_io))
        tag(c, ILLUS, 1440, 810, ramp(t, 1.5, .8), 'center')


class Package(Scene):
    dur = 31.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (11.0, 'draw'), (20.6, 'pop')]

    def draw(self, c, t):
        header(c, t, '01', 'the real thing', 'El Niño is a *package*')
        pacific(c, MX + 60, 290, W - 2 * MX - 120, 500, t, ramp(t, .5, .9), ramp(t, 11.4, 4.0, e_io))
        text(c, 'a normal year', W / 2, 860, 34, 600, 'ink', window(t, 1.0, 11.0, .6, .4), 'center')
        text(c, 'El Niño', W / 2, 866, 52, 400, WARM, window(t, 11.6, 20.3, .6, .4), 'center', kind='italic')
        for i, (s, colr) in enumerate((('warm water', WARM), ('shifted rain', COOL), ('weaker winds', 'ink'))):
            pill(c, W / 2 - 380 + i * 380, 840, s, colr, ramp(t, 21.4 + i * .9, .6, e_expo), filled=False, size=28, cx=True)
        tag(c, 'illustration: across the Pacific along the equator, not to scale', W / 2, 940, ramp(t, 1.5, .7), 'center')


class Forecaster(Scene):
    dur = 34.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (14.6, 'pop'), (21.6, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '02', 'the ai', 'A forecaster that *learned*')
        k = ramp(t, .6, .8)
        for i, (s, yy) in enumerate((('weather now', 420), ('weather in 6 hours', 420))):
            x = (330, 1230)[i]
            panel(c, x, yy - 60, 360, 170, k * ramp(t, 1.0 + i * 1.5, .6))
            text(c, s, x + 180, yy + 36, 32, 600, 'ink', k * ramp(t, 1.0 + i * 1.5, .6), 'center')
        ka = k * ramp(t, 2.0, .7)
        rrect(c, 800, 340, 320, 210, 26, fill='panel2', fa=ka, stroke='g', sw=3, a=ka)
        text(c, 'Aurora', 960, 460, 54, 600, 'g', ka, 'center', kind='display')
        arrow(c, 700, 445, 786, 445, 'muted', ka, 4, head=16)
        arrow(c, 1130, 445, 1216, 445, 'muted', ka, 4, head=16)
        kl = ramp(t, 14.6, 1.4, e_io)
        if kl > 0:
            pts = [(960 + 450 * math.cos(u), 545 + 150 * math.sin(u)) for u in np.linspace(0, math.pi, 160)]
            draw_poly(c, pts, 'y', 1, 4, prog=kl)
            if kl >= 1:
                arrow(c, 510, 560, 510, 538, 'y', 1, 4, head=20)
            n = int(clamp((t - 15.0) / 4.0) * 20)
            text(c, f'{n} of 20 steps  =  {n * 6} hours', 960, 770, 34, 600, 'y', kl, 'center', kind='mono')
        rich(c, 'Did it learn that {y:warm water brings rain}?', W / 2, 880, 46, 1500, t, 23.5, .04, .5, ramp(t, 23.4, .5), align='center')
        text(c, '1.3 billion learned numbers, and no label on any of them', W / 2, 940, 26, 500, 'muted', ramp(t, 28.5, .7), 'center')


class Desk(Scene):
    dur = 37.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (10.6, 'pop'), (17.6, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '02', 'the ai', 'The control *desk*')
        k = window(t, .5, 17.3, .8, .5)
        if k > 0:
            desk(c, 300, 300, 1320, 500, t, k, warm=ramp(t, 12.5, 1.5))
            text(c, '132,710,400 numbers at one stage near the end', W / 2, 890, 32, 600, 'ink', k * ramp(t, 4.0, .6) * (1 - ramp(t, 10.4, .3)), 'center', kind='mono')
            text(c, 'each one belongs to a spot on the map, at the surface or in the air', W / 2, 890, 32, 600, WARM, k * ramp(t, 10.8, .6), 'center', kind='mono')
            tag(c, ILLUS, W / 2, 935, k, 'center')
        k2 = ramp(t, 17.6, .9)
        if k2 > 0:
            w, h = figcard(c, 'figB1', MX + 40, 290, w=1120, a=k2, src=B1A, label='Fig. B1a: how much weight the probe puts on each place')
            x = MX + 40 + 1120 + 70
            rich(c, 'A simple program learns which sliders tell you {y:how warm the Pacific is}.', x, 360, 34, 440, t, 18.2, .03, .5, k2)
            kp = ramp(t, 30.5, .7)
            text(c, 'a probe', x, 640, 64, 400, 'y', kp, kind='italic')
            text(c, 'it reads the desk', x, 690, 28, 500, 'muted', kp)


class Push(Scene):
    dur = 35.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (5.0, 'draw'), (13.1, 'whoosh_soft'), (16.6, 'impact_soft')]

    def draw(self, c, t):
        header(c, t, '03', 'the push', 'Now *move* the sliders')
        k = window(t, .5, 12.8, .7, .5)
        if k > 0:
            desk(c, 300, 300, 1320, 480, t, k, warm=1, push=ramp(t, 4.0, 7.0, e_io))
            n = int(clamp((t - 4.0) / 7.5) * 20)
            text(c, f'push {n} of 20', W / 2, 880, 36, 600, WARM, k * ramp(t, 4.0, .5), 'center', kind='mono')
            tag(c, ILLUS, W / 2, 930, k, 'center')
        k2 = ramp(t, 13.0, .8)
        if k2 > 0:
            w = 775
            _, h = figcard(c, 'fig5', MX + 40, 300, w=w, a=k2, src=F5C)
            text(c, 'before', MX + 40, 300 + h + 56, 32, 600, 'muted', k2, kind='mono')
            k3 = ramp(t, 16.6, .8)
            figcard(c, 'fig5', W - MX - 40 - w, 300, w=w, a=k3, src=F5D)
            text(c, 'after the push', W - MX - 40 - w, 300 + h + 56, 32, 600, WARM, k3, kind='mono')
            note(c, f'day five, same colour scale; white box: the patch they track  ·  Fig. 5c, d  ·  {ARXIV}', MX + 40, 300 + h + 94, k2, 17)
            kf = ramp(t, 25.5, .7)
            text(c, '75 of 75', W / 2, 930, 84, 700, 'y', kf, 'center')
            text(c, 'forecasts flipped, at a gentler setting', W / 2, 975, 26, 500, 'muted', kf, 'center')


class Follow(Scene):
    dur = 33.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (6.0, 'pop'), (13.5, 'pop'), (26.0, 'ping')]

    def draw(self, c, t):
        header(c, t, '03', 'the push', 'Did the *air* follow?')
        w = 775
        k0 = window(t, .4, 5.6, .6, .4)
        if k0 > 0:
            _, h0 = figcard(c, 'fig5', (W - 900) / 2, 300, w=900, a=k0, src=F5D)
            text(c, 'the pushed ocean', W / 2, 300 + h0 + 56, 32, 600, WARM, k0, 'center', kind='mono')
            note(c, f'surface temperature, day five  ·  Fig. 5d  ·  {ARXIV}', W / 2, 300 + h0 + 96, k0, 17, align='center')
        k = ramp(t, 5.8, .8)
        _, h = figcard(c, 'fig6', MX + 40, 300, w=w, a=k, src=F6A)
        text(c, 'real El Niño days', MX + 40, 300 + h + 56, 32, 600, 'ink', k, kind='mono')
        k2 = ramp(t, 13.4, .8)
        x2 = W - MX - 40 - w
        figcard(c, 'fig6', x2, 300, w=w, a=k2, src=F6C)
        text(c, 'the AI, pushed', x2, 300 + h + 56, 32, 600, WARM, k2, kind='mono')
        note(c, f'moisture in the air: red more, blue less; each map has its own colour scale  ·  Fig. 6a, c  ·  {ARXIV}', MX + 40, 300 + h + 92, k, 17)
        ks = ramp(t, 23.0, .7)
        for i, s in enumerate(('moisture', 'winds', 'pressure')):
            pill(c, 300 + i * 270, 945, s, 'g', ks * ramp(t, 23.0 + i * .8, .5), filled=False, size=24, cx=True)
        text(c, 'all 6 tropical checks: right direction', W - MX - 40, 958, 36, 700, 'y', ramp(t, 27.0, .7), 'right')


class Size(Scene):
    """Table C6: +1.35 K; App. C3: +8.3 K at T+120 h for El Nino events."""
    dur = 25.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (7.2, 'pop'), (12.5, 'draw')]

    def draw(self, c, t):
        header(c, t, '03', 'the push', 'Same shape, not the same *size*')
        k0 = window(t, .4, 6.8, .6, .4)
        if k0 > 0:
            for x, src, lab, colr in ((MX + 40, F6A, 'full colour = 8.5', 'ink'), (W - MX - 815, F6C, 'full colour = 40', WARM)):
                _, h0 = figcard(c, 'fig6', x, 300, w=775, a=k0, src=src)
                text(c, lab, x + 387, 300 + h0 + 66, 44, 600, colr, k0 * ramp(t, 3.2, .6), 'center')
            note(c, f'moisture in the air, kg per square metre: real El Niño days (left), the AI, pushed (right)  ·  Fig. 6a, c  ·  {ARXIV}', W / 2, 300 + h0 + 116, k0, 17, align='center')
        k = ramp(t, 7.0, .7)
        y0, u = 880, 56
        line(c, 420, y0, 1180, y0, 'muted', .6 * k, 2)
        for x, v, lab, colr, t0 in ((500, 1.35, 'an ordinary El Niño', WARM, 7.2), (860, 8.3, 'the full push, day five', 'r', 12.5)):
            kk = ramp(t, t0, 1.6, e_io)
            rrect(c, x, y0 - v * u * kk, 220, v * u * kk + 1, 8, fill=colr, fa=.95 * ramp(t, t0, .3))
            text(c, f'+{v * kk:.1f} °C', x + 110, y0 - v * u * kk - 22, 46, 700, colr, ramp(t, t0 + .2, .5), 'center')
            text(c, lab, x + 110, y0 + 46, 26, 500, 'ink', ramp(t, t0, .5), 'center')
        kx = ramp(t, 18.2, .7, e_expo)
        text(c, 'about', 1330, 500, 44, 400, 'muted', kx, kind='italic')
        text(c, '6×', 1320, 680, 190, 700, 'y', kx)
        text(c, 'life size (our arithmetic)', 1330, 740, 30, 500, 'muted', kx)
        note(c, f'warming of the patch they track, the central Pacific  ·  Table C6, App. C3  ·  {ARXIV}', 420, y0 + 96, k, 17)


class Checks(Scene):
    dur = 38.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (4.0, 'pop'), (11.6, 'whoosh_soft'), (21.0, 'stamp_soft')]

    def draw(self, c, t):
        header(c, t, '04', 'the checks', 'Would *any* push do?')
        k = window(t, .5, 11.4, .7, .5)
        if k > 0:
            for i, (lab, v, s, colr, t0) in enumerate((('the recipe', 1.53, '1.53 °C', WARM, 2.5), ('random pushes, same strength', .009, 'under 0.01 °C', 'muted', 6.0))):
                kk = ramp(t, t0, 1.2) * k
                y = 400 + i * 210
                text(c, lab, MX + 120, y, 36, 600, colr, kk)
                rrect(c, MX + 120, y + 26, max(5, 1000 * v / 1.53 * kk), 80, 10, fill=colr, fa=.9 * kk)
                text(c, s, MX + 150 + max(5, 1000 * v / 1.53 * kk), y + 84, 46, 700, colr, kk)
            note(c, f'how far the patch moved, at a third of the full push  ·  App. C5  ·  {ARXIV}', MX + 120, 850, k, 18)
        k2 = ramp(t, 11.6, .8)
        if k2 > 0:
            # a painted map going in, a slightly cooler forecast coming out
            for x, s in ((330, 'the map you feed in'), (1230, 'the forecast')):
                rrect(c, x, 350, 360, 230, 16, fill='#23506f', fa=.95 * k2)
                text(c, s, x + 180, 636, 28, 500, 'muted', k2, 'center', kind='mono')
            kp = ramp(t, 16.5, 1.2) * k2
            rrect(c, 400, 432, 220, 66, 10, fill=WARM, fa=kp)
            text(c, '+3 °C', 510, 480, 44, 700, '#1b1b1b', kp, 'center')
            rrect(c, 800, 365, 320, 200, 26, fill='panel2', fa=k2, stroke='g', sw=3, a=k2)
            text(c, 'Aurora', 960, 480, 54, 600, 'g', k2, 'center', kind='display')
            arrow(c, 702, 465, 788, 465, 'muted', k2, 4, head=16)
            arrow(c, 1130, 465, 1216, 465, 'muted', k2, 4, head=16)
            kr = ramp(t, 22.5, .8)
            rrect(c, 1300, 432, 220, 66, 10, fill=COOL, fa=.8 * kr)
            text(c, '−0.17 °C', 1410, 480, 44, 700, '#1b1b1b', kr, 'center')
            text(c, 'one change at the start, not twenty pushes', W / 2, 790, 38, 400, 'y', ramp(t, 27.0, .7), 'center', kind='italic')
            note(c, f'illustration; numbers from App. C6  ·  {ARXIV}', W / 2, 880, k2, 18, align='center')


class Verdict(Scene):
    dur = 29.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (16.6, 'pop')]

    def draw(self, c, t):
        header(c, t, '05', 'verdict', 'Yes. And the weather *came along*.')
        rows = (('you can find El Niño inside the AI', 1.0, 'g'), ('you can push it, both ways', 3.0, 'g'), ('tropical moisture, winds and pressure change in the right shape', 5.0, 'g'))
        for i, (s, t0, colr) in enumerate(rows):
            kk = ramp(t, t0, .6, e_expo)
            circle(c, MX + 80, 350 + i * 92, 14, fill=colr, a=kk)
            text(c, s, MX + 120, 363 + i * 92, 38, 500, 'ink', kk)
        kq = ramp(t, 16.5, .8)
        if kq > 0:
            panel(c, MX + 40, 640, W - 2 * MX - 80, 270, kq, stroke='y')
            rich(c, 'Did the machine {g:work out} that rain follows warm water?', MX + 90, 735, 42, 1500, t, 18.5, .04, .5, kq)
            rich(c, 'Or did the push {y:change the air directly}?', MX + 90, 815, 42, 1500, t, 22.5, .04, .5, kq)
            text(c, 'next video', W - MX - 90, 880, 28, 600, 'y', ramp(t, 25.5, .6), 'right', kind='mono')


class Questions(Scene):
    dur = 17.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (3.5, 'pop'), (9.5, 'pop')]

    def draw(self, c, t):
        header(c, t, '05', 'verdict', 'To *think* about')
        question_cards(c, t, [('If you could move the sliders over just one part of the world, {y:which would you pick}?', 3.5),
                              ('What would the rest of the map have to do, to convince you {y:the AI knows some physics}?', 9.5)])


class End(Scene):
    dur = 8.0
    cues = [(0.1, 'whoosh_soft')]

    def draw(self, c, t):
        k = ramp(t, .2, .8)
        desk(c, 460, 250, 1000, 380, t, k * .9, warm=1, push=.5 + .5 * math.sin(t * .8), cols=28, rows=11)
        text(c, 'Can we intervene in a Deep Learning Weather Prediction Model?', W / 2, 760, 38, 600, 'ink', k, 'center', kind='display')
        text(c, 'Bommer, Kretschmer, Hedström, Kasteleyn, Lucic, Spuler, Lehmann, Höhne  ·  ' + ARXIV, W / 2, 815, 26, 500, 'muted', k, 'center')
        text(c, 'an unofficial explainer', W / 2, 870, 22, 500, 'y', k, 'center', kind='mono')
