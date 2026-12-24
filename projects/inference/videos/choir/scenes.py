"""Scenes for `choir`. Every drawing is illustration; no measured numbers are drawn. Facts and sources: ../../AGENTS.md.
Each scene keys on its lines' authored times, read from narration.py. Iterate with `make preview P=inference/videos/choir SCENE=X T="2 8 14"`."""
from choirkit import *
import narration

B = {s['scene']: [b[0] for b in s['beats']] for s in narration.SCENES}
END = {s['scene']: s['beats'][-1][0] + len(s['beats'][-1][1].split()) / 2.3 + 3.0 for s in narration.SCENES}


class ColdOpen(Scene):
    """A dark choir, a microphone, the singer on the high notes; sent home; the high notes go on."""
    b = B['ColdOpen']; dur = END['ColdOpen']
    fade_in = 1.0
    cues = [(b[1] + 4.2, 'chime'), (b[2] + 3.2, 'whoosh_soft'), (b[3] + .4, 'chime')]
    P = places(3, 9, 250, 1670, 640, 135, 1.0, .16)
    STAR = 20                                                       # front row, the fifth singer
    PATH = (18, 22, 24, 20)

    def draw(self, c, t):
        b, P, S = self.b, self.P, self.STAR
        stars(c, t, ramp(t, 0, 1.5)); floor(c, 800)
        found = ramp(t, b[1] + 4.0, .5); away = ramp(t, b[2] + 3.0, 3.2, e_io); back = ramp(t, b[3] + .2, 1.0); who = ramp(t, b[4] + .1, .8)
        # which singer the microphone is at
        tt = [b[0] + 5.0, b[0] + 7.4, b[1] + 1.4, b[1] + 3.4]
        i = sum(t > q for q in tt) - 1
        xs = [P[k][0] for k in self.PATH]
        mx = xs[0] if i < 0 else xs[i] if i == 0 else lerp(xs[i - 1], xs[i], ramp(t, tt[i], .7, e_io))
        on = self.PATH[max(i, 0)] if t > tt[0] + .5 else -1

        def lit(k):
            if k == S: return max(.02, found) * (1 - away) if t > tt[3] else .04
            return max(.04, (.75 * (k == on) * (1 - found)), .5 * back * (.6 + .4 * math.sin(2 * t + k)), .15 * who)

        def sing(k):
            if k == S: return (found * (math.sin(1.9 * (t - b[1])) > -.2) if t < b[2] + 2.6 else 0)
            return max(.35 + .3 * math.sin(2.1 * t + k) if t > .8 else 0, .8 * back)
        for x, y, s, k in P:
            if k != S:
                singer(c, x, y, s, t, lit(k), sing(k), k, ramp(t, .03 * k, .9))
        x, y, s, _ = P[S]
        if found > 0 and away < .6: beam(c, x, y, 130, found * (1 - away * 1.6))
        if away < 1:
            singer(c, x + 1150 * away, y + 6 * math.sin(14 * away) * (away > 0), s, t, lit(S) + .5 * (away > .02) * (1 - away), sing(S), 6, ramp(t, .6, .9), robe='#b5574a')
        if t > 1:
            for k in (1, 5, 11, 15, 19, 23):
                song(c, P[k][0], P[k][1] - 190 * P[k][2], t, .38 * (1 - .4 * who), .8, 'g', k, 2, 130)
        song(c, x, y - 200 * s, t, found * (1 - ramp(t, b[2] + 2.8, .6)), 1.35, 'y', 3, 4, 560, 90)
        for k in (3, 6, 10, 13, 21, 24):                             # the high notes, now from everywhere
            song(c, P[k][0], P[k][1] - 200 * P[k][2], t, back * (1 - who), 1.1, 'y', k, 2, 190, 60)   # kept below the words
            song(c, P[k][0], P[k][1] - 200 * P[k][2], t, who, 1.0, 'y', k, 2, 150, 50)
        mic(c, mx + 62, y - 172 * s, 1.0, ramp(t, b[0] + 4.4, .7) * (1 - ramp(t, b[2] + 1.6, .6)))
        big(c, 'only the high notes', x + 190, 250, 56, 'y', window(t, b[1] + 4.6, b[2] + 2.4))
        big(c, 'still there', 960, 200, 64, 'y', window(t, b[3] + .5, b[4] - .45, .5, .4), 'center')
        big(c, 'So who was singing them?', 960, 200, 72, 'ink', who, 'center')
        tag(c, ILLUS, a=ramp(t, .3, .8))


class Title(Scene):
    dur = END['Title']
    fade_in = .2
    cues = [(0.0, 'impact_soft')]

    def draw(self, c, t):
        a = ramp(t, 0, .9); x0 = MX + 20
        stars(c, t, a); floor(c, 880, a)
        for i, (x, y, s) in enumerate([(1130, 800, 1.1), (1330, 800, 1.1), (1530, 800, 1.1), (1730, 800, 1.1), (1230, 930, 1.35), (1430, 930, 1.35), (1630, 930, 1.35)]):
            g = .5 + .5 * math.sin(1.1 * t + 1.7 * i)
            singer(c, x, y, s, t, .35 + .5 * g, .5 + .4 * g, i, a); song(c, x, y - 200 * s, t, .6 * a * g, 1, 'y', i, 2, 260)
        kicker(c, 'an explainer of arxiv:2611.14483', x0, 300, ramp(t, .2, .8), 'muted', 18)
        k = ramp(t, .1, 1.0, e_expo)
        with layer(c, k):
            text(c, 'The choir with', x0, 420 + (1 - k) * 40, 104, 700, 'ink', 1, tracking=-.01)
            w = text(c, 'no soloist', x0, 540 + (1 - k) * 40, 112, 400, 'y', 1, kind='italic')
            swash(c, x0 - 4, x0 + w + 6, 570, 'y', 1, ramp(t, .8, .9, e_io), w=4)
        ka = ramp(t, 1.6, .8)
        text(c, 'from “Mechanistic Interpretability Needs', x0, 684, 25, 500, 'muted', ka); text(c, 'a Logic of Inference”', x0, 718, 25, 500, 'muted', ka)
        ka = ramp(t, 1.9, .8)
        text(c, 'Z. Hu  ·  C. Jiang  ·  H. Xie', x0, 776, 26, 500, 'ink', ka); text(c, 'N. A. Ratan Murty  ·  S. Varma', x0, 812, 26, 500, 'ink', ka)
        kicker(c, 'workshop paper  ·  november 2026', x0, 864, ramp(t, 2.3, .8), 'muted', 16)


class Picky(Scene):
    """Pictures go in; the parts light up; one lights only for aeroplanes; it gets a name badge."""
    b = B['Picky']; dur = END['Picky']; chapter = 0
    cues = [(0.2, 'whoosh'), (b[1] + .3, 'pop'), (b[1] + 6.2, 'chime'), (b[2] + 3.4, 'pop')]
    P = places(4, 8, 820, 1720, 480, 150, .72, .06)
    STAR = 19
    ORDER = (0, 1, 2)

    def draw(self, c, t):
        b, S = self.b, self.STAR
        head(c, t, '01', 'who stands out?', 'Many small parts, *all at once*')
        a = ramp(t, .4, .8)
        k = int(max(0, t - b[1]) / 2.2) % 3; f = (max(0, t - b[1]) / 2.2) % 1
        if t > b[2] + .4: k, f = 0, .5
        pa = ramp(t, b[1] + .1, .6)
        picture(c, k, 190, 430, t, pa * min(1, 7 * f, 7 * (1 - f)), 380, 316)
        text(c, 'picture in', 380, 810, 32, 500, 'muted', pa, 'center')
        arrow(c, 620, 590, 735, 590, 'y', pa, 5, 20, ramp(t, b[1] + .5, .5))
        found = ramp(t, b[1] + 5.8, .7); r0 = np.random.default_rng(5).uniform(0, 1, (3, 40))

        def act(i):
            if i == S: return (.95 if k == 0 else .06) * pa * min(1, 8 * f, 8 * (1 - f))
            v = .3 + .3 * math.sin(1.6 * t + 1.9 * i) if t < b[1] else .12 + .6 * r0[k][i] * min(1, 8 * f, 8 * (1 - f))
            return v * (1 - .65 * ramp(t, b[2], .7))
        for x, y, s, i in self.P:
            if i == S: beam(c, x, y, 78, found * act(S), 250)
            singer(c, x, y, s, t, act(i), 1.0 * (act(i) > .45), i, ramp(t, .4 + .02 * i, .6), sheet=False)
        x, y, s, _ = self.P[S]
        song(c, x, y - 200 * s, t, found * act(S), 1.1, 'y', 1, 3, 260)
        kb = ramp(t, b[2] + 3.3, .5, e_back)
        if kb > .02:
            with xform(c, x, y - 78 * s, kb):
                card(c, -96, -25, 192, 50, 1, r=8); text(c, 'aeroplanes', 0, 10, 31, 700, '#2a1c2c', 1, 'center')
        big(c, 'only for aeroplanes', 1270, 1000, 44, 'y', window(t, b[1] + 6.4, b[2] + 2.8), 'center')
        big(c, '“This is the aeroplane part.”', 1270, 1000, 48, 'c', ramp(t, b[2] + 4.2, .7), 'center')
        tag(c, 'illustration; the parts are drawn as singers', a=a)


class SendHome(Scene):
    """Two choirs: send a picky one home, send a messy one home; the song dips by about the same."""
    b = B['SendHome']; dur = END['SendHome']; chapter = 0
    cues = [(0.2, 'whoosh'), (b[0] + 5.6, 'blip'), (b[1] + 2.8, 'blip'), (b[2] + 2.8, 'pop')]

    def side(self, c, t, x0, title, t0, picky, a):
        P = places(2, 5, x0 + 90, x0 + 680, 610, 135, .9, .12)
        S = 6
        away = ramp(t, t0, 2.0, e_io)
        text(c, title, x0 + 385, 318, 38, 600, 'y' if picky else 'g', a, 'center')
        for x, y, s, i in P:
            if i == S:
                solo = .95 if picky else .55
                if away < 1:
                    singer(c, x - 330 * away, y, s, t, solo * (1 - away), .8 * (away < .05), 14 if picky else 8, a * (1 - away))
                if away > .5:
                    ring_a = a * ramp(away, .5, .5)
                    c.drawOval(skia.Rect.MakeLTRB(x - 62, y - 14, x + 62, y + 14), paint('y' if picky else 'g', ring_a * .8, stroke=3))
                if away < .1:
                    song(c, x, y - 200 * s, t, a, 1, 'y' if picky else 'g', i, 3 if picky else 2, 200)
            else:
                v = .42 + .22 * math.sin(1.4 * t + i)
                singer(c, x, y, s, t, v, .5 + .4 * math.sin(2 * t + i), i + (0 if picky else 11), a)
        # how well the whole AI does: a made-up level with a small dip, the same on both sides
        k = a * ramp(t, self.b[0] + 6.8, .7); y = 838
        text(c, 'how well the whole AI does', x0 + 90, y - 20, 28, 500, 'ink', k)
        rrect(c, x0 + 90, y, 590, 34, 17, fill='#212c52', a=k, fa=1)
        v = .9 - .07 * ramp(t, t0 + 1.4, 1.0, e_io)
        rrect(c, x0 + 90, y, 590 * v, 34, 17, fill='y' if picky else 'g', a=k, fa=1)
        line(c, x0 + 90 + 531, y - 8, x0 + 90 + 531, y + 42, 'ink', k, 3, dash=[5, 6])

    def draw(self, c, t):
        b = self.b
        head(c, t, '01', 'who stands out?', 'Send one *home*')
        a = ramp(t, .4, .8)
        self.side(c, t, 110, 'a picky part leaves', b[0] + 5.4, True, a)
        self.side(c, t, 1000, 'a messy part leaves', b[1] + 2.6, False, a * (.35 + .65 * ramp(t, b[1] - .2, .7)))
        line(c, 948, 330, 948, 890, 'faint', a, 3, dash=[12, 12])
        big(c, 'no more important', 948, 945, 52, 'ink', ramp(t, b[2] + 2.8, .7), 'center')
        tag(c, 'illustration, after Morcos et al. (2018); the dips are not to scale', a=a)


class Monkeys(Scene):
    """A monkey recalls two pictures; its cells; blurred until none is picky; one can't tell, all can."""
    b = B['Monkeys']; dur = END['Monkeys']; chapter = 1
    cues = [(0.2, 'whoosh'), (b[1] + .3, 'pop'), (b[1] + 3.2, 'whoosh_soft'), (b[2] + 4.0, 'chime')]
    HUE = ('#f4bd62', '#8fb7e8', '#f08a66', '#9bcf9a')

    def draw(self, c, t):
        b = self.b
        head(c, t, '02', 'few or many?', 'The same thing *in brains*')
        a = ramp(t, .4, .8)
        monkey(c, 400, 890, 1.5, t, a, math.sin(.8 * t))
        th = ramp(t, 2.6, .8)
        for r, x, y in ((9, 497, 478), (14, 520, 456)): circle(c, x, y, r, fill='#fbf3df', a=th)
        for i, k in enumerate((0, 2)):
            with xform(c, 250 + 210 * i, 290, 1): picture(c, k, 0, 0, t, ramp(t, 2.6 + .8 * i, .7), 170, 140)
        ka = ramp(t, b[0] + 1.6, .8)
        rng = np.random.default_rng(21); pick = rng.integers(0, 4, 24); strong = rng.uniform(0, 1, 24) > .45
        blur = ramp(t, b[1] + 2.8, 2.8, e_io)
        line(c, 640, 560, 830, 560, 'muted', ka, 3, dash=[8, 9])
        text(c, 'single cells', 1290, 330, 34, 600, 'ink', ka, 'center')
        for i in range(24):
            x, y = 900 + 112 * (i % 8), 410 + 118 * (i // 8)
            pulse = .5 + .5 * math.sin(2.2 * t + 1.7 * i)
            hue = self.HUE[pick[i]] if strong[i] else '#7f89b0'
            cc = mix(hue, '#8f98bb', blur)
            halo(c, x, y, 74 + 26 * blur, cc, ka * (.35 + .3 * pulse) * (1 if strong[i] else .6))
            one = ramp(t, b[2], .5) * (1 - ramp(t, b[2] + 2.6, .6))
            q = ka * ramp(t, b[0] + 1.6 + .05 * i, .5) * (1 - .75 * one * (i != 11))
            wob = [(x + (32 + 3 * math.sin(3 * an + i) + 5 * blur * math.sin(5 * an + 3 * t + i)) * math.cos(an), y + (32 + 3 * math.sin(3 * an + i) + 5 * blur * math.sin(5 * an + 3 * t + i)) * math.sin(an)) for an in np.linspace(0, 2 * math.pi, 26, endpoint=False)]
            poly(c, wob, cc, q * (1 - .35 * blur), '#0e1428', 3); circle(c, x, y, 9, fill='#0e1428', a=q * .7)
        big(c, 'some are picky', 1290, 800, 48, 'y', window(t, b[1] + .3, b[1] + 3.2), 'center')
        big(c, 'static added, until none is', 1290, 800, 48, 'g', window(t, b[1] + 3.7, b[2] - .1), 'center')
        big(c, 'one cell:  no idea', 1290, 800, 52, 'c', window(t, b[2] + .4, b[2] + 3.2), 'center')
        kk = ramp(t, b[2] + 3.9, .7)
        big(c, 'all together:  they still know', 1290, 800, 52, 'f', kk, 'center')
        rrect(c, 838, 348, 904, 370, 40, stroke='f', sw=5, a=kk)
        tag(c, 'illustration, after Rigotti et al. (2013)', a=a)


class Trees(Scene):
    """An AI draws a church with trees; twenty parts go quiet; most trees go; the wall is drawn in."""
    b = B['Trees']; dur = END['Trees']; chapter = 1
    cues = [(0.2, 'whoosh'), (b[1] + 1.2, 'draw'), (b[1] + 8.4, 'impact_soft'), (b[2] + 3.6, 'draw')]
    T = ((95, 905, 1.12, 1), (215, 925, 1.0, 1), (330, 912, 1.05, 0), (560, 915, 1.15, 1), (690, 928, 1.05, 1), (478, 932, 1.0, 1), (622, 934, 1.0, 1), (815, 910, 1.2, 1), (930, 925, .95, 0))

    def draw(self, c, t):
        b = self.b
        head(c, t, '02', 'few or many?', 'Sometimes it *is* a few')
        a = ramp(t, .4, .8); off = ramp(t, b[1] + 8.2, .5); gone = ramp(t, b[1] + 8.8, 2.6, e_io)
        d = ramp(t, b[1] + .4, 1.0)
        # the picture the AI draws
        X, Y = 130, 330
        with layer(c, d):
            rrect(c, X - 12, Y - 12, 964, 604, 8, fill='#8a6238', stroke='#4a3320', sw=5, fa=1)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(X, Y, 940, 580), True)
            rrect(c, X, Y, 940, 580, 0, fill='#a9c5dc', fa=1); circle(c, X + 800, Y + 90, 42, fill='#f7dfa0')
            c.drawOval(skia.Rect.MakeLTRB(X - 200, Y + 470, X + 1140, Y + 800), paint('#c9b583', 1))
            u = ramp(t, b[2] + 3.4, 2.4, e_io); church(c, X + 330, Y + 515, .86, 1, u, u)
            for i, (x, y, s, go) in enumerate(self.T):
                k = ramp(t, b[1] + 1.2 + .25 * i, .7)
                tree(c, X + x - 40, y - 5, s * (.6 + .4 * k), k * (1 - gone * go), t, i)
            c.restore()
        text(c, 'an AI’s drawing', X + 470, 978, 28, 500, 'muted', 0, 'center')
        # the twenty parts
        kp = ramp(t, b[1] + 5.0, .8)
        text(c, 'twenty parts that go with trees', 1465, 372, 33, 600, 'f', kp, 'center')
        for i in range(20):
            x, y = 1230 + 118 * (i % 5) , 555 + 122 * (i // 5)
            v = (.75 + .2 * math.sin(2 * t + i)) * (1 - off)
            singer(c, x, y, .5, t, .05 + v, .9 * (1 - off), i, kp * ramp(t, b[1] + 5.0 + .05 * i, .4), robe='#5a8a5e', sheet=False, asleep=0)
        big(c, 'switched off', 1465, 985, 46, 'c', window(t, b[1] + 8.4, b[2] + .3, .5, .4), 'center')
        big(c, 'over half the greenery, gone', 1465, 985, 46, 'f', window(t, b[2] + .8, b[2] + 4.2), 'center')
        big(c, 'and a wall, drawn in', 1465, 985, 46, 'y', ramp(t, b[2] + 4.6, .6), 'center')
        k0 = window(t, .6, b[1] + .1)
        for i, x in enumerate((800, 960, 1120)):
            beam(c, x, 860, 90, k0, 250); singer(c, x, 860, 1.25, t, .9, .9, i + 2, k0); song(c, x, 600, t, k0, 1.2, 'y', i, 2, 220)
        tag(c, 'illustration, after Bau et al. (2020)', a=a)


class Levels(Scene):
    """One, a few, or all: a guess; then test it against the few and the many."""
    b = B['Levels']; dur = END['Levels']; chapter = 1
    cues = [(0.2, 'whoosh'), (b[1] + 4.5, 'pop'), (b[2] + 2.9, 'pop'), (b[2] + 7.4, 'pop')]
    P = places(2, 9, 330, 1590, 640, 160, 1.0, .14)
    STAR = 12

    def draw(self, c, t):
        b, S = self.b, self.STAR
        head(c, t, '02', 'few or many?', 'One, a few, *or everyone?*')
        a = ramp(t, .4, .8)
        few = (S - 1, S, S + 1)
        u = t - b[0]
        if t < b[1]:
            mode = 'one' if u < 3.3 else 'few' if u < 4.7 else 'all'
        elif t < b[2]:
            mode = 'one' if t < b[1] + 4.4 else 'few' if t < b[1] + 5.6 else 'all'
        else:
            u2 = t - b[2]; mode = 'one' if u2 < 2.8 else 'crowd' if u2 < 5.2 else 'all' if u2 < 7.3 else 'alone'
        for x, y, s, i in self.P:
            v = dict(one=i == S, few=i in few, all=True, crowd=i != S, alone=i in few)[mode]
            t1 = 0
            lit = .85 if v else .05
            if mode == 'alone' and not v: lit = .03
            singer(c, x, y, s, t, lit, .9 * v, i, a * (.25 if mode == 'crowd' and i == S else 1))
            if v and (mode != 'all' and mode != 'crowd' or i % 3 == 0): song(c, x, y - 200 * s, t, a, .95, 'y', i, 2, 170)
        x, y, s, _ = self.P[S]
        if mode in ('one', 'few', 'alone'): beam(c, x, y + 4, 110 if mode == 'one' else 270, 1, 230)
        lab = dict(one='one singer?', few='a small group?', all='the whole choir?')
        if t < b[1]: big(c, lab[mode], 960, 930, 60, 'y', ramp(u, 1.6, .5), 'center')
        elif t < b[2]:
            big(c, 'a guess to test', 960, 930, 60, 'ink', ramp(t, b[1] + 1.8, .6), 'center')
        k1, k2 = window(t, b[2] + .3, b[2] + 5.0, .5, .3), ramp(t, b[2] + 5.4, .5)
        big(c, 'one stands out?  Try the crowd without it.', 960, 930, 56, 'y', k1, 'center'); big(c, 'a pattern in the crowd?  Try a few alone.', 960, 930, 56, 'g', k2, 'center')
        tag(c, ILLUS, a=a)


class Swap(Scene):
    """The sentence; three steps; the copier falls asleep partway through training; others carry on; the steps stay."""
    b = B['Swap']; dur = END['Swap']; chapter = 2
    cues = [(0.2, 'whoosh'), (b[1], 'draw'), (b[1] + 5.4, 'chime'), (b[2] + 1.6, 'pop'), (b[2] + 4.0, 'pop'), (b[2] + 5.4, 'pop'), (b[3] + .4, 'whoosh_soft'), (b[4], 'chime')]
    WORDS = ('When', 'John', 'and', 'Mary', 'went to the store,', 'John', 'gave a drink to')
    STEPS = ('spot the name\nthat comes twice', 'rule it out', 'copy the\nother one')

    def draw(self, c, t):
        b = self.b
        head(c, t, '03', 'what stays the same?', 'The part that *stopped*')
        a = ramp(t, .4, .8)
        # an AI learning: a class of singers, before the sentence arrives
        k0 = window(t, .5, b[2] - .3)
        for i in range(7):
            v = clamp((t - 1 - .8 * i) / 3)
            singer(c, 420 + 180 * i, 850, 1.15, t, .15 + .65 * v, .8 * v, i, k0)
        big(c, 'still learning', 960, 930, 50, 'y', k0 * ramp(t, 2.2, .7), 'center')
        # the sentence
        ks = ramp(t, b[1] - .2, .6); x = 170; y = 350
        s1, s2, s3 = b[2] + 1.6, b[2] + 4.0, b[2] + 5.4
        for i, w in enumerate(self.WORDS):
            kw = ks * ramp(t, b[1] + .1 + .55 * i, .4); name = w in ('John', 'Mary')
            cc = 'ink'
            if w == 'John' and t > s1: cc = mix(CREAM, '#f08a66', ramp(t, s1, .4))
            if w == 'Mary' and t > s3: cc = mix(CREAM, '#f4bd62', ramp(t, s3, .4))
            wd = text_width(w, 52, 650 if name else 450)
            text(c, w, x, y, 52, 650 if name else 450, cc, kw * (1 - .45 * ramp(t, s2, .4) * (w == 'John')))
            if w == 'John':
                line(c, x - 4, y - 17, x + wd + 4, y - 17, 'c', kw, 6 * ramp(t, s2, .4) + .01)
                rrect(c, x - 10, y - 50, wd + 20, 70, 12, stroke='c', sw=4, a=kw * ramp(t, s1, .4) * (1 - ramp(t, s2, .4)))
            if w == 'Mary': mxx = x + wd / 2
            x += wd + 17
        km = ramp(t, b[1] + 5.2, .5)
        rrect(c, x, y - 52, 170, 74, 12, stroke='y', sw=4, a=ks * ramp(t, b[1] + 3.4, .5), fill='#212c52', fa=.8)
        text(c, 'Mary', x + 85, y, 52, 700, 'y', km, 'center')
        # the steps
        for i, (s, tk) in enumerate(zip(self.STEPS, (s1, s2, s3))):
            k = ramp(t, tk, .5, e_back)
            if k > .02:
                gl = ramp(t, b[4] - .2, .6)
                with xform(c, 170, 430 + 145 * i, 1):
                    rrect(c, 0, 0, 400, 122, 18, fill='#161f3d', stroke=mix('#8fb7e8', '#f4bd62', gl), sw=4 + 2 * gl, a=clamp(k), fa=1)
                    circle(c, 52, 61, 28, fill='g', a=clamp(k)); text(c, str(i + 1), 52, 74, 36, 700, '#0e1428', clamp(k), 'center')
                    ls = s.split('\n')
                    for q, l in enumerate(ls): text(c, l, 98, (73 if len(ls) == 1 else 54 + 38 * q), 32, 550, 'ink', clamp(k))
        # the copiers
        t0 = b[2] + 8.0                                              # "one part had learned to do the copying"
        kq = ramp(t, b[2] + .3, .8); kc = ramp(t, t0, .8); stop = ramp(t, b[2] + 13.2, 1.2, e_io); oth = ramp(t, b[3] + .3, .8)
        for i, (xx, main) in enumerate(((820, 0), (1080, 1), (1340, 0), (1600, 0))):
            lv = (1 - stop) if main else .12 + .78 * oth
            singer(c, xx, 865, 1.35, t, .04 + .9 * lv * kc, .9 * (lv > .5) * kc, (3, 12, 9, 4)[i], kq, asleep=stop if main else 0, sheet=not True)
            hold = (1 - stop) if main else oth
            if kc > 0:                                               # the copied name, held up
                with xform(c, xx, 760, 1, rot=-4 + 3 * i):
                    card(c, -62, -34, 124, 62, kc * hold, r=8); text(c, 'Mary', 0, 10, 38, 700, '#2a1c2c', kc * hold, 'center')
        text(c, 'its job: copy', 1080, 515, 32, 600, 'y', kc * (1 - stop), 'center')
        text(c, 'stopped', 1050, 515, 34, 600, 'c', stop, 'center')
        # the training clock
        kt = ramp(t, t0 + 1.0, .6); u = .1 * ramp(t, t0 + 1.0, b[2] + 13.4 - t0 - 1.0, e_lin) + .9 * ramp(t, b[3], 6.0, e_lin)   # it stopped a tenth of the way through
        line(c, 780, 925, 1700, 925, 'faint', kt, 6); line(c, 780, 925, 780 + 920 * u, 925, 'y', kt, 6); circle(c, 780 + 920 * u, 925, 11, fill='y', a=kt); text(c, 'training', 1722, 934, 27, 500, 'muted', kt)
        big(c, 'different singers, same song', 1240, 990, 50, 'y', ramp(t, b[4] + .1, .6), 'center')
        tag(c, 'illustration, after Tigges et al. (2024)', a=a)


class Song(Scene):
    """Two cards: the part (out of date), the steps (still true). Then the loop back to the start."""
    b = B['Song']; dur = END['Song']; chapter = 3
    cues = [(0.2, 'whoosh'), (b[0] + 3.8, 'impact_soft'), (b[0] + 8.2, 'pop'), (b[1] + .8, 'whoosh_soft')]
    Q = ('which thing\nam I looking at?', 'is it used?', 'change it,\nand watch', 'what stays\nthe same?')

    def draw(self, c, t):
        b = self.b
        head(c, t, '04', 'go round again', 'The singer, or *the song?*')
        a = ramp(t, .4, .8); f = ramp(t, b[1] - .3, .9, e_io); g = 1 - f
        if g > 0:
            for i, (x, r) in enumerate(((230, -2.5), (1010, 2))):
                k = ramp(t, (.8, b[0] + 5.6)[i], .7) * g
                with xform(c, x, 370, 1, rot=r, cx=330, cy=220):
                    card(c, 0, 0, 660, 440, k); text(c, 'how it does the job', 46, 62, 26, 500, '#7a6a5a', k, kind='mono')
                    if i == 0:
                        singer(c, 190, 352, 1.0, t, .9, 0, 12, k, asleep=ramp(t, b[0] + 3.4, .6)); text(c, 'this part does it', 330, 405, 38, 600, '#2a1c2c', k, 'center')
                        ks = ramp(t, b[0] + 3.7, .3)
                        with xform(c, 455, 205, 1.6 - .6 * ks, rot=-13):
                            rrect(c, -150, -44, 300, 80, 8, stroke='#b5342e', sw=6, a=ks * k); text(c, 'OUT OF DATE', 0, 12, 36, 700, '#b5342e', ks * k, 'center', kind='mono')
                    else:
                        for q, s in enumerate(('spot the name twice', 'rule it out', 'copy the other')):
                            text(c, f'{q + 1}', 60, 165 + 78 * q, 44, 700, '#4c7fa8', k); text(c, s, 112, 163 + 78 * q, 41, 600, '#2a1c2c', k)
                        ks = ramp(t, b[0] + 8.0, .3)
                        with xform(c, 500, 385, 1.6 - .6 * ks, rot=-8):
                            rrect(c, -135, -44, 270, 80, 8, stroke='#3c7a4c', sw=6, a=ks * k); text(c, 'STILL TRUE', 0, 12, 36, 700, '#3c7a4c', ks * k, 'center', kind='mono')
        if f > 0:
            cx, cy, R = 960, 620, 235
            u = ramp(t, b[1] + .3, 3.4, e_io)
            an = np.linspace(-math.pi / 2, 1.5 * math.pi, 90)
            pts = np.stack([cx + 1.75 * R * np.cos(an), cy + R * np.sin(an)], 1)
            draw_poly(c, pts, 'y', f, 5, prog=u, dash=None)
            v = -math.pi / 2 + max(0, t - b[1] - 3.6) * .9; k = ramp(t, b[1] + 3.6, .5)
            px, py = cx + 1.75 * R * math.cos(v), cy + R * math.sin(v)
            singer(c, cx, cy + 118, .95, t, .9, 0, 12, f, sheet=False)
            halo(c, px, py, 60, a=k * .9); circle(c, px, py, 12, fill='y', a=k)
            for i, s in enumerate(self.Q):
                q = -math.pi / 2 + i * math.pi / 2; x, y = cx + 1.75 * R * math.cos(q), cy + R * math.sin(q); k = f * ramp(t, b[1] + .3 + .8 * i, .5)
                hot = ramp(t, b[1] + 4.0, .6) if i == 0 else 0
                rrect(c, x - 180, y - 62, 360, 124, 22, fill=mix('#161f3d', '#5a4320', hot), stroke=mix('#8fb7e8', '#f4bd62', hot), sw=4 + 3 * hot, a=k, fa=1)
                ls = s.split('\n')
                for z, l in enumerate(ls): text(c, l, x, y + (12 if len(ls) == 1 else -8 + 42 * z), 35, 600, 'ink', k, 'center')
        tag(c, ILLUS, a=a)


class Caution(Scene):
    b = B['Caution']; dur = END['Caution']; chapter = 3
    cues = [(0.2, 'whoosh_soft'), (6.6, 'pop')]

    def draw(self, c, t):
        a = ramp(t, .3, .8)
        kicker(c, 'one caution', MX, 180, a, 'y', 22)
        big(c, 'An argument, not an experiment', MX, 262, 66, 'ink', ramp(t, .5, .8))
        for i, (s, y, r) in enumerate((('monkeys', '2013', -6), ('picky parts', '2018', 3), ('churches', '2020', -3), ('the copier', '2024', 5))):
            k = ramp(t, 2.2 + .45 * i, .7, e_back); x = 190 + 250 * i
            with layer(c, clamp(k)):
                c.save(); c.rotate(r, x + 110, 540); card(c, x, 390 + 40 * (1 - k), 220, 300); text(c, s, x + 110, 450, 31, 600, '#2a1c2c', 1, 'center'); text(c, y, x + 110, 490, 25, 500, '#7a6a5a', 1, 'center', kind='mono')
                for q in range(5): line(c, x + 28, 535 + 27 * q, x + 192 - 34 * (q % 3), 535 + 27 * q, '#c9b99a', 1, 4)
                c.restore()
        k = ramp(t, 6.4, .8)
        singer(c, 1480, 660, 1.15, t, .9 * k, .8, 9, k); text(c, 'one small job: the same steps', 1480, 725, 33, 600, 'y', k, 'center')
        k = ramp(t, 9.2, .8)
        for i in range(5): singer(c, 1300 + 90 * i, 885, .55, t, .1, 0, i + 20, k, sheet=False)
        text(c, 'harder jobs: may be different', 1480, 940, 33, 600, 'muted', k, 'center')
        tag(c, ILLUS, a=a)


class End(Scene):
    b = B['End']; dur = END['End'] + 1.5
    fade_out = 1.6
    cues = [(0.3, 'whoosh_soft'), (4.0, 'pop'), (b[1] + .1, 'pop')]

    def draw(self, c, t):
        b = self.b
        kicker(c, 'a question to think about', MX, 170, ramp(t, .2, .7), 'y', 22)
        rich(c, 'Every player has {c:changed.}', MX, 262, 60, 1600, t, 2.0, .06, .5)
        rich(c, 'So what are you still {y:a fan of?}', MX, 347, 60, 1600, t, 6.2, .06, .5)
        a = ramp(t, .5, .9)
        c.drawOval(skia.Rect.MakeLTRB(90, 790, 1830, 960), paint('#2f5a45', .75 * a))
        for i in range(8):                                           # players are replaced one by one; the shirt stays
            x = 253 + 202 * i
            q = (t - 1.6 - .42 * i) / 3.6
            gen = max(0, int(q)) if q > 0 else 0; f = q - int(q) if q > 0 else .5
            v = min(1, 5 * f, 5 * (1 - f)) if q > 0 else 1
            num = f'{i + 2}'

            def shirt(cc, n=num):
                text(cc, n, 0, -48, 66, 700, '#f7ecd6', 1, 'center')
            singer(c, x, 880 + 12 * (1 - v), 1.4, t, .95, .2, i * 5 + 13 * gen + 1, a * v, robe='#c0453c', sheet=False, badge=shirt)
        k = ramp(t, b[1], .8)
        text(c, 'Hu, Jiang, Xie, Ratan Murty & Varma, November 2026', MX, 985, 27, 600, 'ink', k)
        text(c, 'arxiv.org/abs/2611.14483', MX, 1022, 27, 500, 'g', k, kind='mono')
        text(c, 'an unofficial explainer, not made by the authors', 1800, 1022, 21, 500, 'muted', k, 'right', kind='mono')
        tag(c, ILLUS, 1800, 985, a, 'right')
