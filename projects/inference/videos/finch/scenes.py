"""Scenes for `finch`. Everything drawn here is illustration; the paper has no data. Facts: ../../AGENTS.md. Iterate with
`make preview P=inference/videos/finch SCENE=X T="2 8 14"`."""
from finchkit import *


class ColdOpen(Scene):
    """He sings; a spot is switched off and the song breaks; in other birds it is gone for good and the song comes back."""
    dur = 30.4
    fade_in = .9
    cues = [(7.9, 'whoosh_soft'), (12.2, 'blip'), (20.0, 'whoosh'), (24.6, 'draw')]

    @staticmethod
    def order(te):
        if te < 19.6:
            return 1 - ramp(te, 12.3, .5)
        return ramp(te, 22.6, 2.4, e_io)

    def draw(self, c, t):
        X, Y, S = 430, 850, 1.45
        sw = 1 - ramp(t, 19.4, .5) * (1 - ramp(t, 20.1, .6))        # a blink between the first bird and the others
        a = ramp(t, 0, 1.0)
        bx, by = beak(X, Y, S)
        ribbon(c, bx + 26, 1920, by + 225, 330, t, self.order, a * sw, start=.8)
        branch(c, 60, 900, Y, a)
        bird(c, X, Y, S, t, loud(t, self.order) if t > .8 else 0, a * sw)
        px, py = X + SPOT1[0] * S, Y + SPOT1[1] * S
        k = ramp(t, 8.0, .8) * sw
        if t < 19.8:
            on = 1 - ramp(t, 12.1, .35, e_io)
            glow(c, px, py, 62 + 6 * math.sin(4 * t), mix(HOT, 'y', on), k * (.35 + .65 * on))
            circle(c, px, py, 15, fill=mix('#10191c', 'y', on), stroke=mix(HOT, 'y', on), sw=4, a=k)
            line(c, px, py - 20, px, 130, 'muted', k, 2.5); line(c, px, 130, px + 130, 130, 'muted', k, 2.5)
            switch(c, px + 200, 130, on, k, label=False)
            text(c, 'a small spot in the brain', px + 290, 142, 34, 500, 'ink', k)
        else:
            circle(c, px, py, 17, fill='#10191c', stroke=HOT, sw=4, a=sw)
            line(c, px, py - 20, px, 130, 'muted', sw, 2.5); line(c, px, 130, px + 60, 130, 'muted', sw, 2.5)
            text(c, 'other birds: the same spot, destroyed for good', px + 80, 142, 34, 500, 'ink', sw)
        big(c, 'his one song', 1120, 850, 50, 'g', window(t, 2.4, 7.2))
        big(c, 'the song falls apart', 1120, 850, 50, 'c', window(t, 13.3, 15.4))
        big(c, 'so that’s the singer?', 1120, 850, 56, 'y', window(t, 15.9, 19.3))
        big(c, 'days later', 1120, 850, 50, 'g', window(t, 24.4, 26.8))
        big(c, 'What was that spot doing?', 1000, 860, 66, 'y', ramp(t, 27.2, .8))
        tag(c, 'illustration, after Otchy et al. (2015)', a=a)


class Title(Scene):
    dur = 9.0
    fade_in = .2
    cues = [(0.0, 'impact_soft')]

    def draw(self, c, t):
        a = ramp(t, 0, .9)
        ribbon(c, beak(1180, 860, 1.25)[0] + 20, 1960, beak(0, 860, 1.25)[1] + 95, 260, t + 3, a=.75 * a)
        branch(c, 930, 1710, 860, a)
        bird(c, 1180, 860, 1.25, t, loud(t + 3), a)
        x0 = MX + 20
        kicker(c, 'an explainer of arxiv:2611.14483', x0, 300, ramp(t, .2, .8), 'muted', 18)
        k = ramp(t, .1, 1.0, e_expo)
        with layer(c, k):
            text(c, 'The bird that', x0, 430 + (1 - k) * 40, 104, 700, 'ink', 1, tracking=-.01)
            w = text(c, 'sang again', x0, 550 + (1 - k) * 40, 104, 400, 'y', 1, kind='italic')
            swash(c, x0 - 4, x0 + w + 6, 578, 'y', 1, ramp(t, .8, .9, e_io), w=4)
        ka = ramp(t, 1.6, .8)
        text(c, 'from “Mechanistic Interpretability Needs', x0, 680, 25, 500, 'muted', ka); text(c, 'a Logic of Inference”', x0, 714, 25, 500, 'muted', ka)
        ka = ramp(t, 1.9, .8)
        text(c, 'Z. Hu  ·  C. Jiang  ·  H. Xie', x0, 772, 26, 500, 'ink', ka); text(c, 'N. A. Ratan Murty  ·  S. Varma', x0, 808, 26, 500, 'ink', ka)
        kicker(c, 'workshop paper  ·  november 2026', x0, 860, ramp(t, 2.3, .8), 'muted', 16)


class Parts(Scene):
    """Examples stream in, the network grows; one part goes off, a rhyme breaks, a label gets pinned on."""
    dur = 27.2
    chapter = 0
    cues = [(0.2, 'whoosh'), (15.7, 'blip'), (23.2, 'pop')]
    WORDS = ['once upon a time', 'two plus two', 'how to bake bread', 'dear diary', 'the cat in the hat', 'breaking news', 'to be or not', 'it was raining']
    N = dict(cols=10, rows=7, r=15, edges=.2)
    OFF = (5, 3)

    def draw(self, c, t):
        header(c, t, '01', 'switch it off', 'Made of *small parts*')
        box = (640, 290, 1120, 600)
        z = ramp(t, 10.2, 1.6, e_io)
        x, y, w, h = lerp(box[0], 560, z), box[1], lerp(box[2], 760, z), box[3]
        for i in range(24):                                                   # examples, streaming in from the left
            tt = .7 + i * .38
            u = clamp((t - tt) / 1.9)
            if 0 < u < 1:
                yy = 340 + 100 * ((i * 5) % 6)                                  # six lanes, so phrases never overlap
                text(c, self.WORDS[i % 8], lerp(MX, x - 210, e_in(u)), lerp(yy, 590, .5 * u ** 3), 27, 500, 'y', math.sin(math.pi * u) ** .6, kind='sans')
        text(c, 'examples', MX, 940, 32, 500, 'y', window(t, .9, 10.0))
        off = ramp(t, 15.6, .4)
        net(c, x, y, w, h, t, off=self.OFF, dim=off, grown=.12 + .88 * ramp(t, .4, 8.5, e_lin), **self.N)
        px, py = net_xy(*self.OFF, x, y, w, h, 10, 7)
        k = ramp(t, 11.6, .8)
        circle(c, px, py, 34, stroke='y', sw=4, a=k * (1 - .6 * ramp(t, 22, 1)))
        line(c, px, py + 36, px, 945, 'muted', k, 2.5); line(c, px, 945, px - 60, 945, 'muted', k, 2.5); switch(c, px - 130, 945, 1 - off, k, .9, label=False)
        ka = ramp(t, 12.2, .8)
        if ka > 0:
            panel(c, 1400, 400, 420, 300, ka)
            kicker(c, 'the ai writes', 1432, 450, ka, 'muted', 17)
            text(c, 'The cat in the hat', 1432, 520, 36, 500, 'ink', ka)
            text(c, 'sat down on the', 1432, 575, 36, 500, 'ink', ka)
            b = ramp(t, 17.0, .4)
            text(c, 'mat.', 1432, 635, 46, 600, 'f', ka * (1 - b)); text(c, 'chair.', 1432, 635, 46, 600, 'c', ka * b)
            arrow(c, 1322, 550, 1388, 550, 'g', ka, 4, head=16)
        kl = ramp(t, 23.0, .5, e_back)
        if kl > .03:
            with xform(c, px + 16, py - 150, max(.01, kl)):
                c.save(); c.rotate(-4)
                rrect(c, 0, 0, 330, 96, 8, fill='sticky', a=1); text(c, 'does the rhymes', 24, 64, 48, 600, 'sticky_ink', 1, kind='hand')
                c.restore()
            line(c, px, py - 16, px + 30, py - 56, 'sticky', clamp(kl), 5)
            big(c, 'tempting', 1610, 800, 50, 'y', ramp(t, 21.4, .8), 'center')
        tag(c, 'illustration; the rhyme is our example', a=ramp(t, 1, .8))


def head(c, t, x, y, s, sing, a):
    c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 130, 1920, 810)); bird(c, x, y, s, t * .5, sing, a); c.restore()


class Jolt(Scene):
    """The head, close up: spot one feeds spot two; without it spot two goes wild, then settles."""
    dur = 27.3
    chapter = 1
    cues = [(0.2, 'whoosh'), (10.8, 'impact_soft'), (15.4, 'draw'), (24.0, 'pop')]

    @staticmethod
    def order(te):
        return 1 - ramp(te, 10.8, .4) * (1 - ramp(te, 15.0, 4.0, e_io))

    def draw(self, c, t):
        a = ramp(t, .1, .9)
        X, Y, S = 330, 1660, 3.0
        o = self.order(t); gone = ramp(t, 10.7, .3)
        bx, by = beak(X, Y, S)
        ribbon(c, bx + 40, 1920, by + 80, 340, t, self.order, a)
        head(c, t, X, Y, S, loud(t, self.order) * .8, a)
        header(c, t, '02', 'who really broke?', 'Next door in the *brain*')
        p1, p2 = (X + 18 * S, Y - 398 * S), (X + 62 * S, Y - 336 * S)
        k1, k2 = ramp(t, 2.6, .8), ramp(t, 4.6, .8)
        for i in range(3):                                                    # signals from one to two
            u = (t * .9 + i / 3) % 1
            circle(c, lerp(p1[0], p2[0], u), lerp(p1[1], p2[1], u), 8, fill='#fff3d6', a=k2 * (1 - gone) * math.sin(math.pi * u))
        line(c, *p1, *p2, mix('y', 'faint', gone), .8 * k2, 5, dash=[10, 10])
        glow(c, *p1, 74, 'y', k1 * (1 - gone)); circle(c, *p1, 25, fill=mix('y', '#10191c', gone), stroke=mix('y', HOT, gone), sw=5, a=k1)
        if gone > .5:
            tick(c, *p1, False, k1, .8)
        wild = (1 - o)
        jx, jy = wild * 7 * math.sin(41 * t), wild * 7 * math.sin(33 * t + 1)
        glow(c, p2[0] + jx, p2[1] + jy, 84 + 34 * wild * abs(math.sin(9 * t)), mix('g', HOT, wild), k2); circle(c, p2[0] + jx, p2[1] + jy, 27, fill=mix('g', HOT, wild), stroke='#ffffff', sw=3, a=k2)
        # the second spot's activity, as a trace: steady, wild, steady again
        x0, x1, yy = 1010, 1800, 790
        line(c, p2[0] + 26, p2[1] + 14, 760, yy, 'ink', k2 * .8, 3); line(c, 760, yy, x0 - 20, yy, 'ink', k2 * .8, 3)
        tt = np.linspace(t - 5, t, 260)
        amp = np.array([1 - self.order(v) for v in tt])
        v = (1 - amp) * .32 * np.sin(5.2 * tt) + amp * (.75 * np.sin(17 * tt) * np.sin(3.1 * tt + 1) + .35 * np.sin(29.0 * tt))
        draw_poly(c, np.stack([np.linspace(x0, x1, 260), yy - 66 * v], 1), mix('g', HOT, wild), k2, 4.5)
        text(c, 'the second spot', x0, 706, 32, 600, mix('g', HOT, wild), k2)
        line(c, p1[0] - 24, p1[1] - 18, 250, 362, 'ink', k1 * .8, 3); text(c, 'the first spot', MX, 350, 32, 600, mix('y', HOT, gone), k1)
        big(c, 'thrown off', x1, 706, 40, 'c', window(t, 11.6, 14.6), 'right'); big(c, 'a few days later: settling', x1, 706, 40, 'g', window(t, 15.2, 21.6), 'right')
        kd = ramp(t, 23.8, .7)
        if kd > 0:
            circle(c, *p2, 74 + 5 * math.sin(3 * t), stroke='y', sw=6, a=kd)
            rrect(c, 1010, 880, 790, 88, 16, fill='#0a1215', fa=.9 * kd, stroke='y', sw=2.5, a=kd)
            big(c, 'some of the damage was here', 1405, 940, 52, 'y', kd, 'center')
        tag(c, 'illustration, after Otchy et al. (2015); not where the spots really sit', a=a)


class Repair(Scene):
    """A part goes off, later parts light up and the answer mostly recovers; by how much depends on the text."""
    dur = 25.9
    chapter = 1
    cues = [(0.2, 'whoosh'), (4.8, 'blip'), (7.6, 'draw'), (10.2, 'whoosh_soft'), (19.8, 'pop')]
    OFF = (1, 2)
    TEXTS = [('text 1', .86), ('text 2', .47), ('text 3', .72), ('text 4', .34), ('text 5', .64)]

    def draw(self, c, t):
        header(c, t, '02', 'who really broke?', 'When the others *cover*')
        off, boost = ramp(t, 4.7, .4), ramp(t, 7.2, 1.8, e_io)
        m = ramp(t, 9.8, 1.2, e_io) * (1 - ramp(t, 19.6, 1.0, e_io)); mc = m if t < 15 else 1 - ramp(t, 19.1, .5)   # the chart leaves first
        x, y, w, h = 150, 320, lerp(1120, 760, m), 580
        a = ramp(t, .4, .9)
        last = ramp(t, 19.4, 1.0)
        net(c, x, y, w, h, t, cols=6, rows=5, off=self.OFF, dim=off, boost=boost, a=a, r=22)
        px, py = net_xy(*self.OFF, x, y, w, h, 6, 5)
        circle(c, px, py, 44, stroke=HOT, sw=4, a=ramp(t, 4.2, .6))
        text(c, 'off', px - 56, py + 10, 28, 600, 'c', off * (1 - last), 'right', kind='mono')
        ka = a * ((1 - m) if t < 15 else ramp(t, 20.4, .6))
        v = 1 - .62 * ramp(t, 4.9, .7) + .40 * boost
        bx = 1390
        text(c, 'how well it answers', bx, 520, 34, 500, 'ink', ka)
        bar(c, bx, 560, 400, 46, v, mix('c', 'g', clamp((v - .35) / .6)), ka, ghost=1.0)
        arrow(c, 1285, 583, 1365, 583, 'g', ka, 4, head=16)
        big(c, 'later parts step in', bx, 690, 44, 'y', ka * window(t, 7.6, 18))
        if mc > 0:
            text(c, 'how much gets repaired', 1040, 330, 36, 600, 'ink', mc); text(c, 'made-up example', 1770, 330, 27, 500, 'y', mc, 'right')
            for i, (s, r) in enumerate(self.TEXTS):
                k = mc * ramp(t, 11.2 + .5 * i, .8); yy = 385 + 104 * i
                text(c, s, 1040, yy + 34, 32, 500, 'muted', k)
                bar(c, 1290, yy, 480, 44, r * ramp(t, 14.4 + .28 * i, 1.0), 'y', k)
        if last > 0:
            big(c, 'that part', px - 10, 960, 50, 'c', last, 'center'); line(c, px, py + 48, px, 912, HOT, last, 3)
            kk = ramp(t, 22.3, .8)
            x0 = net_xy(2, 0, x, y, w, h, 6, 5)[0] - 50
            rrect(c, x0, y - 12, x + w - x0 + 6, h + 24, 26, stroke='y', sw=3.5, a=kk)
            big(c, '+ how everything else reacts', x0 + 10, 960, 50, 'y', kk)
        tag(c, 'illustration, not measurements; after Rushing & Nanda (2024)', a=a)


class Stories(Scene):
    """One result fits two stories; a second question splits them (the idea of Fig. 1, panel P3)."""
    dur = 37.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (7.0, 'blip'), (10.6, 'pop'), (14.0, 'pop'), (21.6, 'whoosh_soft'), (35.0, 'chime')]

    def draw(self, c, t):
        header(c, t, '03', 'two stories', 'One result, *two stories*')
        m = ramp(t, 9.9, 1.1, e_io); n = ramp(t, 21.3, 1.0, e_io)
        a = ramp(t, .6, .8)
        low = ramp(t, 7.0, .9, e_io); v = .94 - .20 * low
        # act one: the question, big, with a dial
        b = a * (1 - m)
        if b > 0:
            for i, s in enumerate('123'):
                chip(c, s, 420 + i * 170, 480, b * ramp(t, 1.0 + .45 * i, .4, e_back), size=80, w=130)
            arrow(c, 860, 480, 960, 480, 'muted', b * ramp(t, 2.3, .5), 5, head=20)
            ans = ramp(t, 5.7, .3); chip(c, '4' if ans > .5 else '?', 1060, 480, b * ramp(t, 2.6, .4, e_back) * abs(2 * ans - 1), 'y', 80, 130, stroke='y')
            text(c, 'how sure it is', 1240, 440, 32, 500, 'muted', b * ramp(t, 5.7, .4)); bar(c, 1240, 465, 480, 46, v * ramp(t, 5.7, .7), 'g', b * ramp(t, 5.7, .4), ghost=.94 if low > 0 else None)
            kd = b * ramp(t, 6.1, .6); cx, cy = 960, 770
            circle(c, cx, cy, 88, stroke='faint', sw=10, a=kd); ang = math.radians(-50 - 38 * low)
            circle(c, cx, cy, 66, fill='panel2', stroke=mix('g', 'c', low), sw=4, a=kd); line(c, cx, cy, cx + 56 * math.cos(ang), cy + 56 * math.sin(ang), mix('g', 'c', low), kd, 9)
            text(c, 'one part, turned down a little', cx, 912, 34, 500, 'ink', kd, 'center')
        if m > 0:
            for i, (who, s, colr, t0, x) in enumerate((('A', 'It does the counting.', 'g', 10.6, 600), ('B', 'It makes the AI more sure.', 'x', 13.9, 1330))):
                k = m * ramp(t, t0, .8)
                person(c, x - 230, 420, 1.0, colr, k)
                rrect(c, x - 170, 330, 500, 92, 22, fill='panel2', stroke=colr, sw=3, a=k); text(c, s, x + 80, 388, 34, 500, 'ink', k, 'center')
            text(c, 'the story says…', MX, 545, 26, 500, 'muted', m * ramp(t, 16.6, .6))
            rows = ((620, '1, 2, 3, …', 16.8, (.74, .74), (17.4, 17.4)), (800, 'The sky is …', 24.7, (.94, .74), (28.6, 32.9)))
            for (y, q, t0, vals, t1) in rows:
                k = m * ramp(t, t0, .7)
                chip(c, q, 235, y + 12, k, 'y', 34, 240)
                for x, vv, colr, tb in ((430, vals[0], 'g', t1[0]), (1160, vals[1], 'x', t1[1])):
                    bar(c, x, y - 12, 500, 48, lerp(.94, vv, ramp(t, tb, .9, e_io)), colr, k, ghost=.94)
            for x in (980, 1710):
                tick(c, x, 632, True, m * ramp(t, 18.6, .6), 1.2)
            big(c, 'both fit', 1090, 720, 44, 'f', m * window(t, 18.8, 21.4), 'center')
            big(c, 'no change', 680, 895, 40, 'g', m * window(t, 28.8, 34.4), 'center'); big(c, 'this drops too', 1410, 895, 40, 'x', m * window(t, 33.1, 34.4), 'center')
            kd = ramp(t, 34.8, .7)
            if kd > 0:
                rrect(c, 404, 762, 1390, 100, 20, stroke='y', sw=4, a=kd)
                big(c, 'they disagree: at least one is wrong', 1090, 935, 52, 'y', kd, 'center')
        tag(c, 'illustration; after the idea in the paper’s Fig. 1 (P3); the counting example is ours', a=a)


class Recipe(Scene):
    """Say the job; say what breaks and what doesn't; run it twice, once wrong and once right."""
    dur = 21.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (7.6, 'draw'), (14.9, 'blip'), (17.6, 'chime')]

    def draw(self, c, t):
        header(c, t, '04', 'a better test', 'Say the *job* first')
        a = ramp(t, .5, .8)
        flip = ramp(t, 14.4, .3) * (1 - ramp(t, 16.9, .3)) + ramp(t, 17.3, .3)
        wrong = window(t, 14.4, 16.9, .3, .3); right = ramp(t, 17.3, .3)
        net(c, MX, 330, 640, 540, t, cols=5, rows=5, off=(2, 2), dim=clamp(flip), a=a, r=20, seed=5)
        px, py = net_xy(2, 2, MX, 330, 640, 540, 5, 5, 5)
        circle(c, px, py, 42, stroke='y', sw=4, a=a)
        switch(c, px, 925, 1 - clamp(flip), ramp(t, 1.8, .7), .9, label=False); line(c, px, py + 44, px, 892, 'muted', ramp(t, 1.8, .7), 2.5)
        k = ramp(t, 3.8, .7, e_back)
        if k > .03:
            with xform(c, 860, 300, max(.01, k)):
                c.save(); c.rotate(-2)
                rrect(c, 0, 0, 640, 104, 8, fill='sticky'); text(c, 'my guess: it does the counting', 26, 68, 50, 600, 'sticky_ink', 1, kind='hand'); c.restore()
        wob = lambda i: .015 * math.sin(3 * t + i)
        for i, (s, t0, say, drop_w, drop_r) in enumerate((('counting', 8.6, 'should break', .55, .62), ('spelling', 10.9, 'should stay the same', .5, 0))):
            y = 520 + 170 * i; kk = ramp(t, t0, .7)
            v = .92 - drop_w * wrong - drop_r * right + wob(i)
            text(c, s, 860, y, 42, 600, 'ink', kk); big(c, say, 1490, y, 36, 'c' if i == 0 else 'f', kk, 'right')
            bar(c, 860, y + 28, 630, 50, v, mix('c', 'g', clamp((v - .3) / .6)), kk, ghost=.92)
            tick(c, 1570, y + 50, i == 0, wrong, 1.3); tick(c, 1570, y + 50, True, right, 1.3)
        big(c, 'your story was wrong', 1175, 910, 58, 'c', wrong, 'center')
        big(c, 'now you know more than “it broke”', 1175, 910, 58, 'f', right, 'center')
        tag(c, 'illustration; the counting and spelling checks are our example', a=a)


def mouse(c, x, y, s, t, a=1.0):
    """From the side, sitting still; whiskers move."""
    with layer(c, a), xform(c, x, y, s):
        pts = np.array([[-150 - 30 * u - 80 * math.sin(2.6 * u) * .8, -24 - 60 * u + 10 * math.sin(4 * u + 2 * t)] for u in np.linspace(0, 1.4, 20)])
        draw_poly(c, pts, '#c99a90', 1, 9)
        blob(c, [(-160, -20), (-160, -110), (-70, -170), (40, -160), (110, -120), (180, -70), (186, -44), (110, -10), (-60, 0)], '#b7a89a')
        circle(c, 52, -160, 38, fill='#b7a89a'); circle(c, 52, -160, 25, fill='#d9a79b'); circle(c, 118, -98, 9, fill='#0b0f11'); circle(c, 121, -101, 3, fill='#ffffff')
        circle(c, 186, -58, 9, fill='#d98a80')
        for k in range(3):
            line(c, 168, -52, 222, -74 + 22 * k + 5 * math.sin(6 * t + k), '#e8ddd0', .8, 2.5)
        for fx in (-70, 70):
            rrect(c, fx, -10, 56, 16, 8, fill='#d9a79b')


class Mice(Scene):
    """Two halves hold a plan. One off: it comes back. Both off: it doesn't. Then the first test again, watching the link."""
    dur = 36.5
    chapter = 3
    cues = [(0.2, 'whoosh'), (13.9, 'blip'), (17.9, 'draw'), (21.2, 'whoosh_soft'), (22.6, 'blip'), (31.6, 'chime')]
    T1, T2, T3 = (14.0, 16.6), (22.7, 24.8), (29.8, 31.2)      # switched off between these times: test one, test two, test one again
    RUN = {1: (12.9, 20.7), 2: (21.6, 27.6), 3: (29.0, 35.0)}  # each test's wait

    def plan(self, t, side):
        """How firmly each half holds the plan, 0..1."""
        if t < 21.0:
            v = ramp(t, 6.8, 1.6, e_io)
            return v * (1 - .92 * ramp(t, self.T1[0], .5) * (1 - ramp(t, 17.7, 1.5, e_io))) if side == 0 else v
        if t < 28.4:
            return 1 - .92 * ramp(t, self.T2[0], .5)
        v = lerp(.08, 1, ramp(t, 28.4, .5))
        return v * (1 - .92 * ramp(t, self.T3[0], .5) * (1 - ramp(t, 32.4, 1.4, e_io))) if side == 0 else v

    def draw(self, c, t):
        header(c, t, '04', 'a better test', 'Two switches, one *plan*')
        a = ramp(t, .5, .8)
        mouse(c, 330, 800, 1.15, t, a)
        kt = ramp(t, 2.6, .8)
        rrect(c, 250, 380, 330, 170, 30, fill='panel2', stroke='faint', sw=2.5, a=kt)
        for i, r in enumerate((13, 8)):
            circle(c, 420 + 8 * i, 580 + 28 * i, r, fill='panel2', stroke='faint', sw=2, a=kt)
        arrow(c, 480, 465, 345, 465, 'y', kt, 9, head=34, prog=ramp(t, 3.0, .7)); text(c, 'going left', 415, 522, 26, 500, 'muted', kt, 'center')
        run = 1 if t < 21.0 else 2 if t < 28.4 else 3
        kw = ramp(t, 4.8, .7)
        u = clamp((t - self.RUN[run][0]) / (self.RUN[run][1] - self.RUN[run][0]))
        text(c, {1: 'test one: one side off', 2: 'test two: both sides off', 3: 'test one, once more'}[run], MX, 848, 32, 600, 'y', ramp(t, 12.6, .6))
        text(c, 'the wait', MX, 890, 28, 500, 'muted', kw); bar(c, MX, 908, 480, 26, u, 'ink', kw)
        # the two halves, from above
        cx, cy = 960, 600
        kb = ramp(t, 6.0, .9)
        link = ramp(t, 17.0, .8) * (1 - ramp(t, 20.4, .6)) + ramp(t, 31.6, .8)
        for s in (0, 1):
            d = -1 if s == 0 else 1
            off = max(window(t, *self.T1, .25, .25), window(t, *self.T3, .25, .25)) if s == 0 else 0
            off = max(off, window(t, *self.T2, .25, .25))
            pts = [(cx + d * q[0], cy + q[1]) for q in ((14, -210), (110, -230), (196, -120), (210, 40), (160, 180), (60, 226), (14, 190))]
            blob(c, pts, '#3a4a50', .9 * kb); blob(c, pts, mix('faint', HOT, off), kb, 4)
            v = self.plan(t, s); qx, qy = cx + d * 104, cy - 50
            glow(c, qx, qy, 40 + 62 * v, 'y', kb * (.12 + .88 * v)); circle(c, qx, qy, 46, stroke=mix('faint', 'y', v), sw=3.5, a=kb)
            arrow(c, qx + 26, qy, qx - 28, qy, mix('faint', '#2a1c05', v), kb * (.35 + .65 * v), 7, head=20)
            switch(c, cx + d * 120, 890, 1 - off, ramp(t, 12.6, .6), .8, label=False)
            # traces
            y0 = 440 + 230 * s
            xs = np.linspace(0, 1, 160); r0, r1 = self.RUN[run]
            ts = r0 + xs * (r1 - r0); vis = ts <= t
            kc = ramp(t, 12.4, .8) * (1 - (1 - ramp(t, 21.6, .4)) * ramp(t, 20.7, .3)) * (1 - (1 - ramp(t, 29.0, .4)) * ramp(t, 28.1, .3))
            line(c, 1280, y0 + 80, 1790, y0 + 80, 'faint', kc, 2)
            text(c, 'left side' if s == 0 else 'right side', 1280, y0 - 58, 28, 600, 'ink', ramp(t, 12.4, .8))
            hit = {1: self.T1, 2: self.T2, 3: self.T3}[run]
            if run == 2 or s == 0:
                xa, xb = [1280 + 510 * (q - r0) / (r1 - r0) for q in hit]
                rrect(c, xa, y0 - 36, max(1, min(xb, 1280 + 510 * u) - xa), 116, 6, fill=HOT, fa=.22 * kc * (t > hit[0]), a=kc)
                text(c, 'off', (xa + xb) / 2, y0 + 20, 26, 600, 'c', kc * ramp(t, hit[1], .4), 'center', kind='mono')
            if vis.sum() > 1:
                vv = np.array([self.plan(q, s) for q in ts[vis]])
                draw_poly(c, np.stack([1280 + 510 * xs[vis], y0 + 72 - 92 * vv], 1), 'y', kc, 6)
        if link > 0:
            for i in range(5):
                q = (t * .8 + i / 5) % 1
                circle(c, cx + 62 - 124 * q, cy - 50 - 26 * math.sin(math.pi * q), 9, fill='#fff3d6', a=link * math.sin(math.pi * q))
        text(c, 'how firmly each side holds the plan', 1280, 290, 28, 500, 'ink', ramp(t, 12.4, .8)); text(c, 'a sketch, not measurements', 1280, 326, 25, 500, 'y', ramp(t, 12.4, .8))
        big(c, 'it comes back', 1535, 860, 48, 'f', window(t, 18.8, 20.8), 'center'); big(c, 'it doesn’t come back in time', 1535, 860, 48, 'c', window(t, 26.4, 28.4), 'center')
        big(c, 'one side can help', 1535, 850, 48, 'y', ramp(t, 32.2, .8), 'center'); big(c, 'restore the other', 1535, 910, 48, 'y', ramp(t, 32.2, .8), 'center')
        tag(c, 'illustration, after Li et al. (2016) as described in the paper', a=a)


class Caution(Scene):
    dur = 12.7
    chapter = 3
    cues = [(0.2, 'whoosh_soft'), (7.2, 'pop')]

    def draw(self, c, t):
        a = ramp(t, .3, .8)
        kicker(c, 'one caution', MX, 180, a, 'y', 22)
        big(c, 'An argument, not an experiment', MX, 260, 66, 'ink', ramp(t, .5, .8))
        for i, (s, y) in enumerate((('songbirds', '2015'), ('mice', '2016'), ('language models', '2024'))):
            k = ramp(t, 1.6 + .5 * i, .7, e_back)
            rrect(c, MX + i * 380, 320, 350, 84, 12, fill='panel2', stroke='faint', sw=2, a=clamp(k)); text(c, s, MX + 22 + i * 380, 372, 30, 500, 'ink', clamp(k)); text(c, y, MX + 330 + i * 380, 372, 22, 500, 'muted', clamp(k), 'right', kind='mono')
        text(c, 'older studies it builds on', MX + 1160, 372, 28, 500, 'muted', ramp(t, 3.2, .8))
        k = ramp(t, 5.6, .8)
        branch(c, 260, 820, 900, k); bird(c, 500, 900, .98, t, .3 * loud(t), k)
        text(c, '≠', 960, 760, 150, 500, 'y', ramp(t, 7.4, .6), 'center', kind='sans')
        net(c, 1130, 480, 620, 440, t, cols=6, rows=5, a=k, r=16)
        tag(c, ILLUS, a=a)


class Payoff(Scene):
    """The bird, off and on, then a guess that has to survive a test."""
    dur = 14.2
    chapter = 3
    cues = [(0.2, 'whoosh_soft'), (7.2, 'pop'), (10.0, 'draw')]

    @staticmethod
    def order(te):
        return 1 - ramp(te, 1.9, .4)

    def draw(self, c, t):
        a = ramp(t, .1, .9); X, Y, S = 430, 850, 1.45
        bx, by = beak(X, Y, S); off = ramp(t, 1.8, .3)
        quiet = 1 - ramp(t, 3.0, 1.2)
        ribbon(c, bx + 26, 1920, by + 90, 270, t, self.order, a * quiet)
        branch(c, 60, 900, Y, a); bird(c, X, Y, S, t, loud(t, self.order) * quiet, a)
        px, py = X + SPOT1[0] * S, Y + SPOT1[1] * S
        glow(c, px, py, 62, 'y', a * (1 - off)); circle(c, px, py, 16, fill=mix('y', '#10191c', off), stroke=mix('y', HOT, off), sw=4, a=a)
        rows = ((3.6, 'breaking it wrecks the song', 'f', True), (7.2, 'what it does', 'c', None))
        for i, (t0, s, colr, ok) in enumerate(rows):
            k = ramp(t, t0, .8); y = 330 + 120 * i
            if ok:
                tick(c, 960, y - 16, True, k, 1.5)
            else:
                text(c, '?', 960, y + 6, 70, 600, 'c', k, 'center')
            text(c, s, 1020, y, 50, 500, 'ink', k)
        k1, k2 = ramp(t, 9.3, .7), ramp(t, 11.0, .7)
        chip(c, 'guess', 1080, 680, k1, 'y', 54, 230, stroke='y'); arrow(c, 1215, 680, 1330, 680, 'y', k2, 6, head=22, prog=k2)
        chip(c, 'try to break the guess', 1590, 680, k2, 'ink', 44, 500, stroke='y')
        if k2 > 0:                                                             # and round again
            th = np.linspace(0, math.pi, 40); pts = np.stack([1335 + 255 * np.cos(th), 735 + 100 * np.sin(th)], 1)
            draw_poly(c, pts, 'y', k2 * .8, 4, prog=ramp(t, 11.3, .9), dash=[12, 10])
            poly(c, [(1080, 728), (1066, 756), (1096, 756)], 'y', ramp(t, 12.1, .2))
        tag(c, ILLUS, a=a)


class End(Scene):
    dur = 16.0
    fade_out = 1.6
    cues = [(0.3, 'whoosh_soft'), (4.5, 'blip'), (10.7, 'pop')]

    def draw(self, c, t):
        kicker(c, 'a question to think about', MX, 170, ramp(t, .2, .7), 'y', 22)
        rich(c, 'You pull a fuse, and the {c:music stops.}', MX, 260, 60, 1600, t, 4.2, .06, .5)
        rich(c, 'What would you {y:test next?}', MX, 345, 60, 1600, t, 6.4, .05, .5)
        a = ramp(t, .5, .9); out = ramp(t, 4.6, .4, e_io)
        rrect(c, 260, 460, 380, 380, 24, fill='panel2', stroke='faint', sw=3, a=a); text(c, 'fuses', 450, 812, 26, 500, 'muted', a, 'center', kind='mono')
        for i in range(4):
            x, y = 330 + 80 * i, 620; me = i == 2
            rrect(c, x - 24, y - 90, 48, 180, 10, fill='#0c1518', a=a)
            dy = -150 * out if me else 0
            rrect(c, x - 18, y - 62 + dy, 36, 124, 10, fill='y' if me else 'g', a=a); rrect(c, x - 18, y - 26 + dy, 36, 52, 4, fill='#fff3d6', a=a * .8)
        on = 1 - out
        pts = np.array([[640, 660], [820, 660], [860, 700], [1080, 700]], float)
        draw_poly(c, pts, mix('faint', 'y', on), a, 6); flow_dots(c, pts, t, 'y', a * on, 4, .5, 7, 0)
        rrect(c, 1080, 470, 260, 380, 26, fill='panel2', stroke='faint', sw=3, a=a)
        amp = on * abs(math.sin(7 * t))
        for cy, r in ((570, 48), (725, 88)):
            circle(c, 1210, cy, r, fill='#0c1518', stroke='muted', sw=4, a=a); circle(c, 1210, cy, r * (.52 + .1 * amp), fill=mix('faint', 'g', on), a=a)
        ribbon(c, 1370, 1900, 830, 300, t, a=a * (1 - ramp(t, 4.8, .3)), speed=220)
        k = ramp(t, 10.6, .8)
        text(c, 'Hu, Jiang, Xie, Ratan Murty & Varma, November 2026', MX, 925, 28, 600, 'ink', k)
        text(c, 'arxiv.org/abs/2611.14483', MX, 968, 28, 500, 'g', k, kind='mono')
        text(c, 'an unofficial explainer, not made by the authors', 1800, 968, 21, 500, 'muted', k, 'right', kind='mono')
        tag(c, ILLUS, 1800, 1005, a, 'right')
