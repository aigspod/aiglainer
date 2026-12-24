"""Native 9:16 scenes for the shorts of the `choir` video. Each draws in aiglainer.short.BOX (720 x 700), origin top-left. All illustration.
  choir-trees  TreesOff, TreesGone (Bau et al. 2020; Morcos et al. 2018)
  choir-swap   SwapJob, SwapSong (Tigges et al. 2024)"""
from choirkit import *
import narration
from aiglainer.narrated import scene_ends

B = {s['scene']: [b[0] for b in s['beats']] for s in narration.SCENES}
END = scene_ends(narration)
BW, BH = 720, 700
TREES = ((40, 1.0, 1), (140, .85, 1), (245, .95, 0), (395, 1.0, 1), (500, .9, 1), (600, 1.05, 1), (690, .85, 0), (300, .9, 1), (385, .95, 1), (465, .9, 1))   # the last three stand in front, over the wall


def src(c, s, a=1.0, y=694):
    text(c, s, BW / 2, y, 19, 400, 'muted', a, 'center', kind='mono')


def scene(c, t, gone, bricks, a=1.0):
    """The AI's picture, 720 x 430, as we draw it."""
    with layer(c, a):
        rrect(c, 2, 2, 716, 436, 8, fill='#8a6238', stroke='#4a3320', sw=4, fa=1)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(14, 14, 692, 412), True); rrect(c, 14, 14, 692, 412, 0, fill='#a9c5dc', fa=1); circle(c, 610, 80, 32, fill='#f7dfa0')
        c.drawOval(skia.Rect.MakeLTRB(-160, 345, 880, 600), paint('#c9b583', 1)); church(c, 235, 386, .66, 1, bricks, bricks)
        for i, (x, s, go) in enumerate(TREES):
            tree(c, x + 6, 412 - 6 * (i % 2) + 42 * (i > 6), s * .82, 1 - gone * go, t, i)
        c.restore()


class TreesOff(Scene):
    vertical = True
    b = B.get('TreesOff', [0] * 9); dur = END.get('TreesOff', 9)
    cues = [(b[0] + .8, 'pop'), (b[0] + 10.7, 'impact_soft')]

    def draw(self, c, t):
        b = self.b; off = ramp(t, b[0] + 10.6, .4)
        scene(c, t, 0, 0)
        for i in range(20):
            k = ramp(t, b[0] + .5 + .04 * i, .4)
            singer(c, 45 + 70 * (i % 10), 556 + 104 * (i // 10), .42, t, .05 + (.8 + .15 * math.sin(2 * t + i)) * (1 - off), .9 * (1 - off), i, k, robe='#5a8a5e', sheet=False)
        src(c, 'after Bau et al. (2020); each singer is one part')


class TreesGone(Scene):
    vertical = True
    b = B.get('TreesGone', [0] * 9); dur = END.get('TreesGone', 9)
    cues = [(b[0] + .3, 'whoosh_soft'), (b[0] + 5.2, 'draw'), (b[1] + 5.6, 'whoosh_soft'), (b[2] + .4, 'pop')]

    def draw(self, c, t):
        b = self.b; f = ramp(t, b[1] + 5.2, .8, e_io)
        if f < 1:
            scene(c, t, ramp(t, b[0] + .2, 2.0, e_io), ramp(t, b[0] + 5.0, 2.2), 1 - f)
            for i in range(20):
                singer(c, 45 + 70 * (i % 10), 556 + 104 * (i // 10), .42, t, .05, 0, i, (1 - f) * (1 - ramp(t, b[0] + 1.2, .8)), sheet=False)
            big(c, 'over half the greenery, gone', 360, 520, 50, 'f', (1 - f) * window(t, b[0] + 1.6, b[0] + 4.8), 'center'); big(c, 'and a wall, drawn in', 360, 520, 50, 'y', (1 - f) * window(t, b[0] + 5.2, b[1] - .2), 'center')
            big(c, 'sometimes, a few parts', 360, 520, 50, 'ink', (1 - f) * ramp(t, b[1] + .8, .5), 'center'); big(c, 'do the job', 360, 580, 50, 'ink', (1 - f) * ramp(t, b[1] + .8, .5), 'center')
        if f > 0:
            q = ramp(t, b[2] - .1, .5)
            for x, y, s, i in places(2, 5, 90, 630, 330, 230, .95, .12):
                star = i == 6
                singer(c, x, y, s, t, .95 if star and q < .5 else .4 + .25 * math.sin(1.7 * t + i) + .3 * q, .9 if star else .55 + .3 * math.sin(2 * t + i), i + 3, f)
                if star or i in (1, 8): song(c, x, y - 200 * s, t, f, .8, 'y' if star else 'g', i, 2, 150)
            k = window(t, b[1] + 10.0, b[2] - .5, .5, .4)
            big(c, 'standing out isn’t the same', 360, 604, 44, 'y', k, 'center'); big(c, 'as mattering more', 360, 652, 44, 'y', k, 'center')
            big(c, 'one, a few, or everyone?', 360, 640, 52, 'ink', ramp(t, b[2], .5), 'center')
        src(c, 'after Morcos et al. (2018); each singer is one part' if f > .5 else 'illustration, after Bau et al. (2020)')


def sentence(c, t, t0, out=0.0, hot=0.0):
    rows = (('When', 'John', 'and', 'Mary'), ('went to the store,',), ('John', 'gave a drink to'))
    n = 0
    for r, ws in enumerate(rows):
        x = 14
        for w in ws:
            nm = w in ('John', 'Mary'); wt = 650 if nm else 450; wd = text_width(w, 46, wt); k = ramp(t, t0 + .32 * n, .3) if t0 > -1 else 1; n += len(w.split())
            cc = mix(CREAM, '#f08a66', out) if w == 'John' else mix(CREAM, '#f4bd62', hot) if w == 'Mary' else 'ink'
            text(c, w, x, 50 + 62 * r, 46, wt, cc, k * (1 - .4 * out * (w == 'John')))
            if w == 'John' and out > 0: line(c, x - 4, 35 + 62 * r, x + wd + 4, 35 + 62 * r, 'c', 1, 6 * out)
            x += wd + 14
    return x


def copiers(c, t, stop, oth, a=1.0, y=590, up=1.0):
    for i, x in enumerate((95, 272, 449, 626)):
        main = i == 1; lv = (1 - stop) * up if main else .06 + .84 * oth
        singer(c, x, y, 1.1, t, .04 + .9 * lv, .9 * (lv > .5), (3, 12, 9, 4)[i], a, asleep=stop if main else 0, sheet=False)
        h = a * ((1 - stop) * up if main else oth)
        with xform(c, x, y - 88, 1, rot=-4 + 3 * i):
            card(c, -58, -30, 116, 58, h, r=8); text(c, 'Mary', 0, 11, 36, 700, '#2a1c2c', h, 'center')


class SwapJob(Scene):
    vertical = True
    b = B.get('SwapJob', [0] * 9); dur = END.get('SwapJob', 9)
    cues = [(b[0] + 5.3, 'chime'), (b[1] + 2.5, 'whoosh_soft')]

    def draw(self, c, t):
        b = self.b
        x = sentence(c, t, -9); km = ramp(t, b[0] + 5.3, .4)
        rrect(c, x, 128, 136, 62, 12, fill='#212c52', stroke='y', sw=4, fa=.9); text(c, '?', x + 68, 175, 48, 700, 'y', 1 - km, 'center'); text(c, 'Mary', x + 68, 174, 46, 700, 'y', km, 'center')
        stop = ramp(t, b[1] + 2.4, .8, e_io)
        with layer(c, 1): copiers(c, t, stop, 0, up=ramp(t, b[0] + 7.4, .6))
        text(c, 'its job: copy', 272, 296, 30, 600, 'y', ramp(t, b[0] + 8.0, .5) * (1 - stop), 'center'); text(c, 'stopped', 250, 290, 34, 600, 'c', stop, 'center')
        u = ramp(t, b[1], 2.6, e_lin); k = ramp(t, b[1] - .2, .4)
        line(c, 60, 640, 560, 640, 'faint', k, 6); line(c, 60, 640, 60 + 50 * u, 640, 'y', k, 6); circle(c, 60 + 50 * u, 640, 10, fill='y', a=k); text(c, 'training', 580, 649, 27, 500, 'muted', k)
        src(c, 'illustration, after Tigges et al. (2024)')


class SwapSong(Scene):
    vertical = True
    b = B.get('SwapSong', [0] * 9); dur = END.get('SwapSong', 9)
    cues = [(b[0] + .2, 'whoosh_soft'), (b[1] + 4.2, 'pop'), (b[1] + 6.3, 'pop'), (b[1] + 7.4, 'pop'), (b[2] + 4.3, 'chime')]
    ST = ('spot the name that comes twice', 'rule it out', 'copy the other one')

    def draw(self, c, t):
        b = self.b
        s = [b[1] + 4.1, b[1] + 6.2, b[1] + 7.3]; m = ramp(t, b[1] + 3.3, .7, e_io)
        x = sentence(c, t, -9, ramp(t, s[1], .4), ramp(t, s[2], .4))
        rrect(c, x, 128, 136, 62, 12, fill='#212c52', stroke='y', sw=4, fa=.9); text(c, 'Mary', x + 68, 174, 46, 700, 'y', 1, 'center')
        e = ramp(t, b[2] + 4.1, .7, e_io)
        copiers(c, t, 1, ramp(t, b[0] + .3, .7), (1 - m) + e, 590)
        for i, l in enumerate(self.ST):
            k = ramp(t, s[i], .4) * (1 - e); y = 235 + 116 * i; q = ramp(t, b[2] + 2.8, .4)
            rrect(c, 20, y, 680, 96, 18, fill='#161f3d', stroke=mix('#8fb7e8', '#f4bd62', q), sw=4 + 2 * q, a=k, fa=1); circle(c, 72, y + 48, 27, fill='g', a=k); text(c, str(i + 1), 72, y + 61, 35, 700, '#0e1428', k, 'center'); text(c, l, 120, y + 60, 36, 550, 'ink', k)
        big(c, 'the part, or the steps?', 360, 640, 52, 'y', window(t, b[2] + 2.2, b[2] + 3.7, .4, .3), 'center')
        big(c, 'different singers, same song', 360, 655, 50, 'y', e, 'center')
        src(c, 'illustration, after Tigges et al. (2024)')
