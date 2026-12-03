"""Cold open, title, the clinic (our simulation), two questions, AI stand-ins, the toy planet's answer key (Table 1), more data,
five more ideas (Table 1)."""
from clinickit import *


class ColdOpen(Scene):
    dur = 41.0
    fade_in = 0.8
    cues = [(0.4, 'whoosh_soft'), (12.0, 'pop'), (18.5, 'impact'), (26.0, 'whoosh'), (36.0, 'riser')]

    def draw(self, c, t):
        out = 1 - ramp(t, 25.6, .8)
        if out > 0:
            with layer(c, out):
                k = ramp(t, .2, 1)
                # charts fly past the reader
                for i in range(9):
                    u = ((t * .16 + i / 9) % 1); xx = 1900 - u * 1250; aa = k * window(u, .02, .86, .1, .14) * (1 - .93 * ramp(t, 11.6, .8))
                    chartpage(c, xx, 330 - 60 * math.sin(u * math.pi), .78, aa, 1 + (i * 2) % 5, 8 * math.sin(i * 2.1), i)
                bot(c, 420, 520, 2.1, k, t, (14, 4))
                text(c, 'has read every chart', 420, 900, 36, 500, 'ink', window(t, 3.0, 11.4, .6, .5), 'center')
                text(c, 'has treated no one', 420, 950, 36, 400, 'y', window(t, 5.5, 11.4, .6, .5), 'center', kind='italic')
                k2 = ramp(t, 12.0, .7, e_back)
                capsule(c, 1200, 420, 330 * k2, -20 + 3 * math.sin(t), min(1, k2))
                kq = window(t, 14.5, 18.2, .5, .4)
                rich(c, '“hardly helps”', 1200, 680, 84, 900, t, 14.7, .05, .5, kq, 'center', base='c')
                kw = ramp(t, 18.7, .7)
                text(c, 'it works', 1200, 660, 84, 760, 'f', kw, 'center')
                rich(c, 'but {c:the sickest patients} were given {c:the most pills}', 1200, 770, 44, 1150, t, 21.0, .05, .5, 1, 'center')
        k = ramp(t, 26.2, 1.0)
        if k > 0:
            bot(c, 260, 470, 1.4, k, t, (14, 0))
            globe(c, 760, 470, 250, t, k, ramp(t, 30.0, 1.4))
            kw = ramp(t, 27.0, .7)
            text(c, 'patient', 1120, 420, 46, 500, 'muted', kw); text(c, '→  the atmosphere', 1310, 420, 46, 600, 'g', kw)
            kw = ramp(t, 28.6, .7)
            text(c, 'pill', 1120, 530, 46, 500, 'muted', kw); text(c, '→  a warmer ocean', 1310, 530, 46, 600, HOT, kw)
            rich(c, 'Same trap. {y:How do you get out?}', W / 2, 880, 68, 1700, t, 36.0, .06, .5, 1, 'center')
        tag(c, 'illustration', W - MX, 1015, ramp(t, 1, .8), 'right')


class Title(Scene):
    dur = 11.0
    fade_in = 0.2
    cues = [(0.0, 'impact')]

    def draw(self, c, t):
        ring(c, 1520, 480, 290, t, (1 - ramp(t, 2.6, .5)), 0); shufring(c, 1520, 480, 290, t, ramp(t, 2.6, .5))
        tag(c, 'our runs of the paper’s toy planet', 1520, 850, ramp(t, 1.5, .8), 'center')
        x0 = MX + 20
        kicker(c, 'an explainer of arXiv:2612.03601', x0, 300, ramp(t, 0.2, 0.8), 'muted', 18)
        k = ramp(t, 0.1, 1.0, e_expo)
        with layer(c, k):
            text(c, 'Six fixes failed.', x0, 430 + (1 - k) * 40, 108, 700, 'ink', 1, tracking=-0.01)
            text(c, 'Then they shuffled', x0, 550 + (1 - k) * 40, 96, 400, 'y', 1, kind='italic')
            w = text(c, 'the ocean.', x0, 650 + (1 - k) * 40, 96, 400, 'y', 1, kind='italic')
            swash(c, x0 - 4, x0 + w + 6, 676, 'y', 1, ramp(t, 0.8, 0.9, e_io), w=4)
        text(c, 'from “Causal collapse in autoregressive AI emulators of the coupled Earth system”', x0, 770, 25, 500, 'muted', ramp(t, 1.6, 0.8))
        text(c, 'Elizabeth A. Barnes  ·  Lucas Howard  ·  Karen A. McKinnon', x0, 822, 28, 500, 'ink', ramp(t, 1.9, 0.8))
        kicker(c, 'boston university  ·  johns hopkins  ·  preprint, december 2026', x0, 872, ramp(t, 2.3, 0.8), 'muted', 16)


class Charts(Scene):
    """make_clinic.py: 400 simulated patients; fit 2.85 points a pill, built in 10."""
    dur = 42.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (3.5, 'draw'), (13.5, 'draw'), (20.0, 'impact'), (28.5, 'whoosh_soft'), (34.0, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '01', 'the clinic', 'What the charts *say*')
        ax = clinic_axes(); d = cdata()
        draw_axes(c, ax, ramp(t, .5, .8))
        dots(c, ax, 1, ramp(t, 28.5, 1.6), 0, ramp(t, 3.2, 3.5, e_lin))
        fitline(c, ax, d['record']['fit'], REC, 1 - .55 * ramp(t, 33, .8), ramp(t, 13.5, 1.4, e_io))
        for i, s in enumerate((-1.3, 0, 1.3)):                               # true lines for three levels of sickness
            ks = ramp(t, 33.5 + .5 * i, 1.4, e_io)
            xr = ((-.3, 2.6), (.6, 4.4), (2.4, 5.3))[i]
            if ks > 0: fitline(c, ax, (10, 20 - 13 * s), sickcol(s), 1, ks, 7, xr=xr)
        x = 1330
        k = window(t, 14.2, 19.6, .6, .4); slope_tag(c, x, 480, '+3', 'points a pill, say the charts', REC, k)
        k = ramp(t, 20.0, .6, e_back)
        if k > 0:
            text(c, '+3', x, 430, 60, 700, REC, k * .9); text(c, 'what the charts say', x + 110, 428, 30, 500, 'muted', k)
            slope_tag(c, x, 590, '+10', 'points a pill: the truth', TRU, k)
        k = ramp(t, 27.0, .8)
        if k > 0:
            p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([(x, 0), (x + 420, 0)], [col(sickcol(-1.7)), col(sickcol(1.7))])); p.setAlphaf(k)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, 730, 420, 22), 11, 11), p)
            text(c, 'hardly sick', x, 790, 28, 600, WELL, k); text(c, 'very sick', x + 420, 790, 28, 600, SICK, k, 'right')
            text(c, 'not in the charts', x + 210, 708, 28, 400, 'y', k, 'center', kind='italic')
        tag(c, MADEUP, MX, 1015, ramp(t, 1, .8))


class TwoQuestions(Scene):
    dur = 38.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (6.5, 'pop'), (16.5, 'pop'), (19.0, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '01', 'the clinic', 'Two different *questions*')
        ax = clinic_axes(); d = cdata(); R = d['record']
        draw_axes(c, ax, ramp(t, .2, .6))
        act = ramp(t, 16.0, .8); five = ramp(t, 6.0, .8) * (1 - act)
        only = (R['d'] == 5) if five > .5 else (np.zeros(len(R['d']), bool) if act > .5 else None)
        dots(c, ax, ramp(t, .2, .6), 1, 0, 1, only=only)
        fitline(c, ax, R['fit'], REC, 1 - .6 * act)
        if five > 0:
            X, Y = ax.px(5, R['fit'][0] * 5 + R['fit'][1])
            rrect(c, float(X) - 62, ax.y + 10, 124, ax.h - 14, 14, stroke='y', sw=4, a=five)
            circle(c, float(X), float(Y), 15, fill='y', a=five, glow=10)
        if act > 0:
            s = .6; x0, y0 = ax.px(3, 50 - 13 * s); x1, y1 = ax.px(4, 60 - 13 * s); km = ramp(t, 19.0, 1.4, e_io)
            circle(c, float(x0), float(y0), 17, stroke=sickcol(s), sw=5, a=act)
            line(c, float(x0), float(y0), float(lerp(x0, x1, km)), float(lerp(y0, y1, km)), TRU, act, 7, glow=5)
            circle(c, float(lerp(x0, x1, km)), float(lerp(y0, y1, km)), 17, fill=sickcol(s), a=act, glow=8)
            capsule(c, float(x0) + 10, float(y0) + 64, 62, -25, act * ramp(t, 17.5, .5)); text(c, '+1', float(x0) + 52, float(y0) + 76, 36, 700, 'ink', act * ramp(t, 17.5, .5))
            text(c, '+10', float(x1) + 30, float(y1) + 12, 54, 760, TRU, ramp(t, 20.0, .6))
        x = 1310
        k = window(t, 1.5, 15.6, .6, .5)
        if k > 0:
            rich(c, 'Best forecast: {g:the shallow line}', x, 430, 40, 520, t, 1.8, .05, .5, k)
            rich(c, 'five pills is {y:also a hint}: probably very sick', x, 600, 38, 500, t, 9.0, .05, .5, k)
        k = ramp(t, 24.6, .7)
        if k > 0:
            panel(c, x - 20, 360, 530, 200, k, stroke=REC); text(c, 'forecast', x + 12, 428, 46, 400, REC, k, kind='italic')
            text(c, 'what will happen?', x + 12, 490, 36, 500, 'ink', k); text(c, 'the charts: great', x + 12, 534, 26, 500, 'f', ramp(t, 31.5, .6))
        k = ramp(t, 26.6, .7)
        if k > 0:
            panel(c, x - 20, 600, 530, 200, k, stroke='y'); text(c, 'experiment', x + 12, 668, 46, 400, 'y', k, kind='italic')
            text(c, 'what if I step in?', x + 12, 730, 36, 500, 'ink', k); text(c, 'the charts: misleading', x + 12, 774, 26, 500, 'c', ramp(t, 33.5, .6))
        tag(c, MADEUP, MX, 1015, ramp(t, .5, .8))


class StandIn(Scene):
    dur = 32.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (6.0, 'pop'), (16.0, 'pop'), (24.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '02', 'the planet', 'An AI that plays the *air*')
        out = 1 - ramp(t, 23.0, .7)
        if out > 0:
            with layer(c, out):
                k = ramp(t, .4, .8); warm = ramp(t, 17.5, 1.2)
                globe(c, 360, 610, 190, t, k, warm)
                text(c, 'air + ocean, now', 360, 865, 34, 500, 'ink', ramp(t, 4.5, .6), 'center')
                kb = ramp(t, 3.4, .7)
                arrow(c, 580, 610, 690, 610, 'y', kb, 6, head=20); bot(c, 830, 610, 1.25, kb, t, (10, 0)); arrow(c, 970, 610, 1080, 610, 'y', ramp(t, 7, .6), 6, head=20)
                for i in range(4):
                    ki = ramp(t, 7.4 + i * 1.5, .7)
                    globe(c, 1190 + i * 175, 610, 70, t + 3 * i, ki, warm)
                    text(c, f'+{6 * (i + 1)} h', 1190 + i * 175, 725, 28, 500, 'muted', ki, 'center', kind='mono')
                kl = ramp(t, 11.5, .9)
                u = np.linspace(0, 1, 60); draw_poly(c, np.stack([(1-u)**3*1380 + 3*(1-u)**2*u*1330 + 3*(1-u)*u*u*860 + u**3*840, (1-u)**3*520 + 3*(1-u)**2*u*370 + 3*(1-u)*u*u*370 + u**3*470], 1), 'muted', kl, 4, prog=kl, dash=[12, 10])
                text(c, 'its own answer goes back in', 1120, 366, 32, 400, 'muted', kl, 'center', kind='italic')
                rich(c, 'Warm the ocean. {y:What does the air do?}', W / 2, 960, 50, 1600, t, 18.0, .05, .5, 1, 'center')
        rows = [('a pile of old charts', 'a record of the past', 24.0), ('the patient', 'the air', 25.4), ('the pill', 'the ocean', 26.6), ('how sick they are', '?', 28.6)]
        for i, (l, r, ti) in enumerate(rows):
            k = ramp(t, ti, .8); y = 400 + i * 158
            if k <= 0: continue
            text(c, l, 760, y + 14, 52, 500, 'muted', k, 'right'); arrow(c, 830, y, 960, y, 'y', k, 6, head=20)
            text(c, r, 1030, y + 14, 56, 700, ('ink', 'g', HOT, 'y')[i], k)
            if i == 0: chartpage(c, 40, y - 200, .36, k, 3, -6)
            if i == 2: capsule(c, 190, y, 110, -20, k)
        tag(c, 'illustration', MX, 1015, ramp(t, 1, .8))


class AnswerKey(Scene):
    """Sec. 2.1, 2.3; Table 1: 34.0 % (1-state)."""
    dur = 42.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (7.5, 'pop'), (15.0, 'pop'), (22.5, 'pop'), (31.5, 'impact')]

    def draw(self, c, t):
        hdr(self, c, t, '02', 'the planet', 'A planet with an *answer key*')
        pk = ramp(t, 15.0, .6) * (.65 + .35 * math.sin(t * 3.5))
        tt = t if t < 15 else 15.0
        ring(c, 500, 640, 290, tt, ramp(t, 3.0, 1), 0, poke=pk, air=ramp(t, 10.5, 2, e_io), ocean=ramp(t, 7.4, 1.6, e_lin) if t < 9.2 else 1)
        arrow(c, 500, 268, 500, 345, 'y', ramp(t, 15.0, .6), 8, head=22, glow=6)
        x = 1010
        k = window(t, 8.0, 18.5, .6, .5)
        text(c, 'slow numbers: the ocean', x, 470, 42, 600, HOT, k); text(c, 'fast numbers: the air', x, 550, 42, 600, 'ink', k * ramp(t, 11.0, .6))
        k = ramp(t, 19.0, .7); w = 700
        if k > 0:
            text(c, 'how much does the air respond?', x, 400, 36, 500, 'ink', k)
            hbar(c, x, 440, w, 90, 100, 112, TRU, t, 21.0, size=52)
            text(c, 'the equations', x, 576, 30, 500, TRU, ramp(t, 21.5, .6))
            hbar(c, x, 640, w, 90, 34.0, 112, S1, t, 31.2, size=62)
            text(c, 'the AI, trained on this planet’s history', x, 776, 30, 500, S1, ramp(t, 27.0, .6))
        text(c, 'causal collapse', x, 890, 60, 400, 'y', ramp(t, 35.3, .7), kind='italic')
        src(c, 'Table 1 (one snapshot of the averaged air)  ·  planet: our run', MX, 1015, ramp(t, 4, .8))


def bignum(c, x, y, v0, v1, k, color, size=150): text(c, f'{lerp(v0, v1, k):.0f}%', x, y, size, 760, color, 1, 'center')


class MoreData(Scene):
    """Table 1: 34.0 -> 37.1 (17x). Right: our clinic, 400 and 6,800 simulated patients (fit 2.85 and 3.36; truth 10)."""
    dur = 33.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (5.5, 'draw'), (9.0, 'impact'), (14.0, 'pop'), (18.0, 'draw')]

    def draw(self, c, t):
        hdr(self, c, t, '03', 'six ideas', 'More *data*')
        out = 1 - ramp(t, 13.0, .7)
        if out > 0:
            with layer(c, out):
                k = ramp(t, .6, .7)
                rrect(c, MX, 420, 84, 70, 8, fill=S1, a=k); text(c, 'the planet’s history', MX, 396, 32, 500, 'ink', k)
                g = ramp(t, 5.0, 2.4, e_io)
                for i in range(17):
                    ki = clamp(g * 17 - i)
                    rrect(c, MX + i * 96, 560, 84, 70, 8, fill=S1, a=ki)
                text(c, '17 times longer', MX, 536, 32, 500, 'ink', ramp(t, 5.0, .6))
                kn = ramp(t, 9.0, .6)
                text(c, '34%', 720, 850, 130, 760, S1, kn, 'center'); arrow(c, 860, 808, 1000, 808, 'muted', kn, 7, head=22)
                text(c, '37%', 1150, 850, 150, 760, S1, ramp(t, 10.2, .7, e_back), 'center')
                text(c, 'of the correct response', 935, 920, 32, 500, 'muted', kn, 'center'); src(c, 'Table 1 (one snapshot)', MX, 1015, k)
        k = ramp(t, 13.6, .8)
        if k > 0:
            ax = clinic_axes(); d = cdata(); draw_axes(c, ax, k)
            big = ramp(t, 17.6, 2.4, e_lin)
            if big > 0:
                B = d['big']; n = int(len(B['d']) * big); X, Y = ax.px(B['d'][:n] + d['jbig'][:n], B['y'][:n])
                c.drawPoints(skia.Canvas.kPoints_PointMode, [skia.Point(float(p), float(q)) for p, q in zip(X, Y)], paint('#9db4d8', .42, stroke=5))
            dots(c, ax, k * (1 - .6 * big), 0)
            key = 'big' if big > .6 else 'record'; m, b = d[key]['fit']; se = d[key]['se']; xm = float(np.mean(d[key]['d'])); ym = m * xm + b
            xs = np.linspace(-.3, 5.3, 20); lo = ym + (m - 2 * se) * (xs - xm); hi = ym + (m + 2 * se) * (xs - xm)
            p = ax.pts(np.r_[xs, xs[::-1]], np.r_[hi, lo[::-1]]); q = skia.Path(); q.addPoly([skia.Point(*map(float, v)) for v in p], True)
            c.drawPath(q, paint(S1, .35 * k)); fitline(c, ax, (m, b), S1, k, 1, 7)
            fitline(c, ax, (10, 45 - 25), TRU, ramp(t, 24.5, .7) * .9, 1, 5, dash=[16, 12], glow=0)
            x = 1330
            text(c, f'{int(lerp(400, 6800, big)):,}', x, 450, 84, 760, 'ink', k); text(c, 'patients', x, 494, 32, 500, 'muted', k)
            text(c, '+3', x, 660, 110, 760, S1, k * ramp(t, 15.5, .6)); text(c, 'points a pill', x + 160, 656, 32, 500, 'ink', k * ramp(t, 15.5, .6))
            kt = ramp(t, 24.5, .7); text(c, 'the truth is still +10', x, 740, 36, 600, TRU, kt)
            rich(c, 'surer, {c:but still wrong}', x, 850, 42, 480, t, 27.5, .05, .5)
            tag(c, MADEUP, MX, 1015, k)


class FiveMore(Scene):
    """Table 1, 1-state."""
    dur = 42.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (8.5, 'pop'), (14.0, 'pop'), (21.0, 'pop'), (30.0, 'pop'), (33.0, 'pop'), (36.5, 'riser')]
    ROWS = [('17x more data', 'more data', .6, .6), ('no feedback (AMIP-style)', 'one-way influence', 5.5, 9.0), ('one network for both', 'one model for both', 11.8, 14.2),
            ('separate branch for X', 'a separate path', 17.2, 21.2), ('only the unexplained part of X', 'only what’s new', 25.2, 28.0), ('reweighted loss', 'practice the odd cases', 30.2, 32.0)]

    def draw(self, c, t):
        hdr(self, c, t, '03', 'six ideas', 'Five more *ideas*')
        T = pdata()['table1']; x0, w = 720, 900; k = ramp(t, .5, .8)
        line(c, x0, 330, x0, 930, 'muted', k, 2); line(c, x0 + w, 330, x0 + w, 930, 'f', k, 4, dash=[14, 10]); text(c, 'correct: 100%', x0 + w, 314, 28, 600, 'f', k, 'center')
        kh = ramp(t, 36.5, .7); line(c, x0 + w / 2, 330, x0 + w / 2, 930, 'y', kh, 4, dash=[10, 10]); text(c, 'half', x0 + w / 2, 314, 32, 700, 'y', kh, 'center')
        xb = x0 + w * .34; line(c, xb, 330, xb, 930, 'muted', k * .9, 2, dash=[5, 8]); text(c, 'no fix: 34%', xb, 314, 26, 500, 'muted', k, 'center')
        for i, (key, lab, tl, tv) in enumerate(self.ROWS):
            y = 350 + i * 97; kl = ramp(t, tl, .6)
            text(c, f'{i + 1}', MX, y + 48, 52, 300, 'y', kl, kind='italic'); text(c, lab, MX + 60, y + 44, 38, 600, 'ink', kl)
            hbar(c, x0, y, w, 64, T[key][0], 100, S1, t, tv, size=42, inside=True)
        src(c, 'Table 1 (one snapshot)', MX, 1015, k)
