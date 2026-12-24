"""Native 9:16 scenes for the shorts of the `finch` video. Each draws in aiglainer.short.BOX (720 x 700), origin top-left. All illustration.
  finch-song   SongGone, SongBack (Otchy et al. 2015)
  finch-cover  CoverOff, CoverUp (Rushing & Nanda 2024)"""
from finchkit import *
import narration

B = {s['scene']: [b[0] for b in s['beats']] for s in narration.SCENES}
END = {s['scene']: s['beats'][-1][0] + len(s['beats'][-1][1].split()) / 2.3 + 3.0 for s in narration.SCENES}
BW, BH = 720, 700
ON = lambda te: 1.0


def src(c, s, a=1.0, y=694):
    text(c, s, BW / 2, y, 19, 400, 'muted', a, 'center', kind='mono')


class SongGone(Scene):
    vertical = True
    b = B.get('SongGone', [0] * 9); dur = END.get('SongGone', 9)
    cues = [(b[0] + 2.4, 'blip'), (b[0] + 5.6, 'whoosh_soft')]

    def draw(self, c, t):
        off = ramp(t, self.b[0] + 2.3, .4, e_io)
        order = lambda te: 1 - ramp(te, self.b[0] + 2.3, .5)
        X, Y, S = 235, 535, 1.12
        bx, by = beak(X, Y, S)
        ribbon(c, bx + 18, 716, by + 175, 205, t, order, 1, 170, start=-9)
        branch(c, 20, 470, Y); bird(c, X, Y, S, t, loud(t, order))
        px, py = X + SPOT1[0] * S, Y + SPOT1[1] * S
        glow(c, px, py, 58, mix(HOT, 'y', 1 - off), 1 - .5 * off); circle(c, px, py, 14, fill=mix('y', '#10191c', off), stroke=mix('y', HOT, off), sw=4)
        line(c, px, py - 18, px, 52, 'muted', 1, 2.5); line(c, px, 52, px + 60, 52, 'muted', 1, 2.5); switch(c, px + 124, 52, 1 - off, 1, label=False)
        text(c, 'one small spot', px + 204, 63, 30, 500, 'ink')
        big(c, 'So that’s the singer?', 360, 655, 50, 'y', ramp(t, self.b[0] + 6.4, .5), 'center')
        src(c, 'illustration, after Otchy et al. (2015)')


class SongBack(Scene):
    vertical = True
    b = B.get('SongBack', [0] * 9); dur = END.get('SongBack', 9)
    cues = [(b[0] + 3.6, 'draw'), (b[1] + 2.8, 'impact_soft'), (b[2], 'whoosh_soft'), (b[2] + 4.0, 'pop')]

    def draw(self, c, t):
        b = self.b
        z = ramp(t, b[1] - .3, 1.0, e_io) * (1 - ramp(t, b[2] - .3, 1.0, e_io))          # into the head and out again
        order = lambda te: ramp(te, b[0] + 3.2, 1.6, e_io) if te < b[1] else 1 - ramp(te, b[1] + 2.8, .4) * (1 - ramp(te, b[1] + 6.0, 2.4, e_io))
        o = order(t)
        X, Y, S = lerp(235, 150, z), lerp(535, 1290, z), lerp(1.12, 2.7, z)
        bx, by = beak(X, Y, S)
        ribbon(c, bx + 18, 716, by + 175, 205, t, order, 1 - z, 170, start=-9)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, 720, 640)); branch(c, 20, 470, Y, 1 - z); bird(c, X, Y, S, t, loud(t, order)); c.restore()
        p1, p2 = (X + lerp(SPOT1[0], 18, z) * S, Y + lerp(SPOT1[1], -398, z) * S), (X + 62 * S, Y - 336 * S)
        gone = 1.0 if t < b[1] else ramp(t, b[1] + 2.8, .4) if t < b[2] else 1.0
        circle(c, *p1, lerp(14, 24, z), fill=mix('y', '#10191c', gone), stroke=mix('y', HOT, gone), sw=4)
        if z > .02:
            wild = 1 - o; jx = wild * 6 * math.sin(41 * t)
            for i in range(3):
                u = (t * .9 + i / 3) % 1; circle(c, lerp(p1[0], p2[0], u), lerp(p1[1], p2[1], u), 7, fill='#fff3d6', a=z * (1 - gone) * math.sin(math.pi * u))
            glow(c, p2[0] + jx, p2[1], 80 + 30 * wild, mix('g', HOT, wild), z); circle(c, p2[0] + jx, p2[1], 25, fill=mix('g', HOT, wild), stroke='#ffffff', sw=3, a=z)
            line(c, p1[0] + 12, p1[1] - 24, 330, 62, 'ink', .8 * z, 3); text(c, 'the first spot', 342, 60, 32, 600, mix('y', HOT, gone), z)
            line(c, p2[0] + 18, p2[1] + 20, 480, 470, 'ink', .8 * z, 3); text(c, 'the second spot', 476, 500, 32, 600, mix('g', HOT, wild), z)
            big(c, 'thrown off', 600, 560, 46, 'c', z * window(t, b[1] + 3.6, b[1] + 6.2), 'center'); big(c, 'settling', 600, 560, 46, 'g', z * ramp(t, b[1] + 7.0, .6), 'center')
        big(c, 'destroyed for good', 550, 48, 42, 'c', window(t, b[0] + .8, b[1] - .4), 'center')
        big(c, 'days later', 560, 640, 46, 'g', window(t, b[0] + 4.4, b[1] - .4), 'center')
        k = ramp(t, b[2] + 3.6, .6)
        text(c, 'you learn: what breaks', 360, 630, 32, 600, 'g', k, 'center'); text(c, 'not: what it was for', 360, 667, 32, 600, 'c', ramp(t, b[2] + 6.0, .6), 'center')
        src(c, 'illustration, after Otchy et al. (2015)')


OFF = (1, 2)


class CoverOff(Scene):
    vertical = True
    b = B.get('CoverOff', [0] * 9); dur = END.get('CoverOff', 9)
    cues = [(b[0] + .8, 'blip')]

    def draw(self, c, t):
        off = ramp(t, self.b[0] + .8, .4)
        net(c, 20, 10, 680, 480, t, cols=5, rows=5, off=OFF, dim=off, boost=ramp(t, 2.4, 1.6), r=20)
        px, py = net_xy(*OFF, 20, 10, 680, 480, 5, 5); circle(c, px, py, 40, stroke=HOT, sw=4, a=off)
        v = 1 - .3 * ramp(t, 1.2, .5) + .18 * ramp(t, 2.4, 1.4, e_io)
        text(c, 'how well it guesses the next word', 60, 545, 32, 500, 'ink'); bar(c, 60, 565, 600, 42, v, 'g', 1, 1.0)
        big(c, 'So it did nothing?', 360, 660, 48, 'y', ramp(t, self.b[0] + 4.6, .5), 'center')
        src(c, 'illustration, not measurements')


class CoverUp(Scene):
    vertical = True
    b = B.get('CoverUp', [0] * 9); dur = END.get('CoverUp', 9)
    cues = [(b[0] + 1.4, 'draw'), (b[1], 'whoosh_soft'), (b[2], 'whoosh_soft'), (b[2] + 5.0, 'pop')]
    R = (.86, .47, .72, .34)

    def draw(self, c, t):
        b = self.b
        m = ramp(t, b[1] + 2.6, .8, e_io) * (1 - ramp(t, b[2] - .3, .8, e_io)); boost = ramp(t, b[0] + .8, 1.4, e_io)
        h = lerp(520, 260, m)
        net(c, 20, 10, 680, h, t, cols=5, rows=5, off=OFF, dim=1, boost=boost, r=lerp(20, 13, m))
        px, py = net_xy(*OFF, 20, 10, 680, h, 5, 5); circle(c, px, py, lerp(40, 26, m), stroke=HOT, sw=4)
        big(c, 'later parts step in', 360, 610, 48, 'y', window(t, b[0] + 2.4, b[1] + 2.4), 'center')
        if m > 0:
            text(c, 'how much gets repaired', 60, 322, 32, 600, 'ink', m)
            for i, r in enumerate(self.R):
                k = m * ramp(t, b[1] + 3.0 + .3 * i, .6); y = 350 + 78 * i
                text(c, f'text {i + 1}', 60, y + 29, 28, 500, 'muted', k); bar(c, 170, y, 490, 38, r * ramp(t, b[1] + 3.4 + .4 * i, .9), 'y', k)
        q = ramp(t, b[2] + 4.0, .6)
        big(c, 'that part', px, 590, 44, 'c', q, 'center'); line(c, px, py + 44, px, 552, HOT, q, 3)
        q = ramp(t, b[2] + 5.0, .6); x0 = net_xy(2, 0, 20, 10, 680, 520, 5, 5)[0] - 46
        rrect(c, x0, 4, 712 - x0, 530, 24, stroke='y', sw=4, a=q); big(c, '+ everything else', 712, 640, 44, 'y', q, 'right')
        src(c, ('made-up amounts' if m > .5 else 'illustration') + ', after Rushing & Nanda (2024)')
