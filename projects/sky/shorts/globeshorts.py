"""Native 9:16 scenes for the shorts of the `globe` video. Each draws in aiglainer.short.BOX (720 x 700), origin top-left.
  sky-98      BlankHook, BlankSpin (measured: Figs. 13 and 25, GraphCast Small with GraphCast Standard)
  sky-friday  FridayHook, FridayWeek (measured: Fig. 3, GraphCast Standard); numbers in videos/globe/data/paper.json"""
from skykit import *
import narration
from aiglainer.narrated import scene_ends

AT = cuer(narration)
END = scene_ends(narration)
RAW0, KEPT0 = pair('GCsmall', 'GCstd', False)
RAW1, KEPT1 = pair('GCsmall', 'GCstd')


def src(c, s, a=1.0, y=694):
    text(c, s, 360, y, 19, 400, 'muted', a, 'center', kind='mono')


class BlankHook(Scene):
    vertical = True
    dur = END.get('BlankHook', 9)
    N = AT('BlankHook', 0, 'No training'); S = AT('BlankHook', 1); V = AT('BlankHook', 1, '98 out of')
    cues = [(N, 'pop'), (S, 'whoosh_soft'), (V, 'impact_soft')]

    def draw(self, c, t):
        s = ramp(t, self.S - .1, .6); v = ramp(t, self.V - .1, .4)
        ai(c, 'GCsmall', 190, 650, 1.0, t, 1, (.5, -.5), .3, 1, act=window(t, self.S, self.V)); ai(c, 'GCstd', 530, 650, .9, t, 1, (-.5, -.5), .3, 1, act=window(t, self.S, self.V))
        scrawl(c, 'learned nothing', 360, 150, 84, 'muted', window(t, self.N, self.S - .1), 'center')
        flat(c, 150, 20, 420, t, a=s * (1 - v)); big_score(c, RAW0, 360, 230, 260, 'y', v)
        src(c, 'measured: ' + SRC + ', Fig. 25' if v > .5 else 'illustration · weather: ERA5')


class BlankSpin(Scene):
    vertical = True
    dur = END.get('BlankSpin', 20)
    C = AT('BlankSpin', 0, 'That the poles'); W = AT('BlankSpin', 0, 'and the tropics'); S = AT('BlankSpin', 1, 'So researchers'); O = AT('BlankSpin', 1, 'Cold still'); D = AT('BlankSpin', 2); E = AT('BlankSpin', 2, 'Any score'); T = AT('BlankSpin', 3); Z = AT('BlankSpin', 3, 'go from'); A = AT('BlankSpin', 4); V = AT('BlankSpin', 4, '81')
    cues = [(C, 'draw'), (W, 'draw'), (S, 'sweep'), (D, 'drop'), (T, 'whoosh_soft'), (Z, 'drop'), (V, 'chime')]

    def draw(self, c, t):
        b = ramp(t, self.T - .2, .5, e_io); a = 1 - b; turn = 97 * ramp(t, self.S + .3, 2.6, e_io)
        if a > 0:
            for i, (x, r, lon) in enumerate(((160, 'A', 0), (560, 'B', turn))):
                globe(c, x, 210, 140, t, -18 - lon, 8, ramp=r, a=a, seed=900 + i)
            for lat, s, cc, t0 in ((66, 'cold', 'g', self.C), (0, 'warm', 'c', self.W)):
                k = a * ramp(t, t0, .5)
                for x in (160, 560):
                    (x0, y0, _), (x1, y1, _) = (spot(x, 210, 140, q, lat, 0, 8) for q in (-88, 88)); (xm, ym, _) = spot(x, 210, 140, 0, lat, 0, 8); ink(c, smooth([(x0, y0), (xm, ym), (x1, y1)], False), t, 8, cc, k, 6, prog=k)
                scrawl(c, s, 360, (108, 224)[lat == 0], 46, cc, k, 'center')
            scrawl(c, 'turned', 560, 425, 58, 'v', a * ramp(t, self.S + .4, .4), 'center'); arrowink(c, 472, 376, 648, 376, t, 'v', a * ramp(t, self.S + .4, .4), 7)
            k = a * ramp(t, self.O, .4); text(c, 'cold on cold, warm on warm', 360, 520, 36, 700, 'f', k, 'center'); k = a * ramp(t, self.D, .4); text(c, 'storms: no match', 360, 575, 36, 700, 'c', k, 'center'); k = a * ramp(t, self.E, .4); scrawl(c, 'what’s left is mostly easy', 360, 645, 56, 'y', k, 'center')
        if b > 0:
            m = ramp(t, self.A - .1, .7); ai(c, 'GCsmall', 210, 290, .78, t, b, (.4, .2), .3 + .6 * m, 1 - m); ai(c, 'GCstd', 510, 290, .7, t, b, (-.4, .2), .3 + .6 * m, 1 - m)
            k = ramp(t, self.Z, 1.4, e_io)
            if m < .5:
                bar(c, 60, 360, 600, 84, RAW0, KEPT0, '#7b858c', b * (1 - 2 * m), t, 1, k, num=False); big_score(c, lerp(RAW0, KEPT0, k), 360, 620, 180, 'y' if k < .5 else 'c', b * (1 - 2 * m))
            else:
                u = 2 * m - 1; bar(c, 60, 360, 600, 84, RAW1, KEPT1, '#2f7a68', u, t, 1, ramp(t, self.A + .5, .8), num=False); big_score(c, KEPT1, 360, 620, 180, 'f', ramp(t, self.V - .1, .4)); text(c, 'untrained: 0', 590, 600, 34, 700, 'c', u, 'center')
            text(c, 'after training' if m > .5 else 'before training', 360, 340, 30, 600, 'muted', b * abs(2 * m - 1), 'center')
        src(c, 'measured: ' + SRC + ', Figs. 13, 25' if b > .5 else 'illustration · weather: ERA5')


DAYS = np.array(paper()['days']['kept']) * 100


def track(c, x, y, w, h, t, prog, a, marks=()):
    """The score of each day's picture against Friday's (Fig. 3, line read from the PDF)."""
    X = lambda d: x + w * d / 28; Y = lambda q: y + h * (1 - q / 100)
    for q in (0, 50, 100):
        line(c, x, Y(q), x + w, Y(q), INK, .15 * a, 2.5); text(c, str(q), x - 14, Y(q) + 9, 28, 500, 'muted', a, 'right')
    for d in (0, 7, 14, 21, 28):
        text(c, ('Friday', '1 week', '2', '3', '4 weeks')[d // 7], X(d) + (18 if d == 0 else -22 if d == 28 else 0), y + h + 38, 28, 500, 'muted', a, 'center')
    v = DAYS; n = max(2, int(prog * len(v))); ink(c, np.array([(X(i / 4), Y(v[i])) for i in range(n)]), t, 7, DARK['GCstd'], a, 7, .5)
    for d, k in marks:
        circle(c, X(d), Y(v[int(d * 4)]), 12, fill=INK, a=a * k); circle(c, X(d), Y(v[int(d * 4)]), 8, fill='#e9b84a', a=a * k)


def day(c, name, key, t, a=1.0, w=620, y=20):
    if a <= .003:
        return
    flat(c, 360 - w / 2, y, w, t, key, 'A', a=a); text(c, name, 360, y + w * .46 + 52, 42, 700, 'ink', a, 'center')


class FridayHook(Scene):
    vertical = True
    dur = END.get('FridayHook', 9)
    N = AT('FridayHook', 1); V = AT('FridayHook', 1, 'about 31')
    cues = [(.6, 'pop'), (N, 'whoosh_soft'), (V, 'impact_soft')]

    def draw(self, c, t):
        n = ramp(t, self.N + .6, .7, e_io)
        w = lerp(620, 338, n); h = w * .456
        flat(c, lerp(50, 12, n), 20, w, t, '0703', 'A'); text(c, 'Friday, noon', lerp(360, 181, n), 20 + h + 50, lerp(44, 34, n), 700, 'ink', 1, 'center')
        flat(c, 370, 20, 338, t, '0704', 'A', a=n); text(c, 'Saturday, noon', 539, 224, 34, 700, 'ink', n, 'center')
        ai(c, 'GCstd', lerp(360, 150, n), 660, .75, t, 1, (0, -.8)); big_score(c, DAYS[4], 460, 560, 250, 'y', ramp(t, self.V - .1, .4)); text(c, 'about', 460, 340, 40, 500, 'muted', ramp(t, self.V - .3, .4), 'center')
        src(c, SRC + ', Fig. 3 · maps: ERA5, recolored')


class FridayWeek(Scene):
    vertical = True
    dur = END.get('FridayWeek', 20)
    W = AT('FridayWeek', 0, 'By Wednesday'); F = AT('FridayWeek', 0, 'and there it'); T = AT('FridayWeek', 1); I = AT('FridayWeek', 1, "It isn't"); O = AT('FridayWeek', 2); G = AT('FridayWeek', 2, 'Storms grow'); D = AT('FridayWeek', 2, "it's mostly"); S = AT('FridayWeek', 3); H = AT('FridayWeek', 4)
    cues = [(.6, 'pop'), (W, 'pop'), (F, 'draw'), (T, 'whoosh_soft'), (O, 'whoosh_soft'), (S, 'chime')]

    def draw(self, c, t):
        a = 1 - ramp(t, self.O - .2, .5); s = ramp(t, self.S - .1, .6); w = ramp(t, self.W - .2, .5)
        if a > 0:
            for name, key, k in (('Sunday', '0705', 1 - w), ('Wednesday', '0708', w)):
                k *= a; flat(c, 20, 20, 400, t, key, 'A', a=k); text(c, name, 220, 250, 38, 700, 'ink', k, 'center')
            big_score(c, DAYS[8], 565, 190, 190, 'y', a * (1 - w)); big_score(c, DAYS[20], 565, 190, 190, 'y', a * w)
            pr = 2.2 / 28 * ramp(t, .2, .8) + 3 / 28 * ramp(t, self.W - .4, .8) + 23 / 28 * ramp(t, self.F, 1.8); track(c, 80, 320, 590, 280, t, min(1, pr), a, ((2, ramp(t, .8, .3)), (5, ramp(t, self.W + .3, .3))))
            k = a * ramp(t, self.I, .5); scrawl(c, 'not forgetting', 420, 420, 66, 'c', k, 'center')
        g = (1 - a) * (1 - s)
        if g > 0:
            K = ('0703', '0704', '0705', '0708'); u = clamp((t - self.G + .5) / max(1, self.D - self.G)) * 3; i = min(2, int(u)); f = e_io(clamp((u - i) * 1.6))
            globe(c, 360, 290, 260, t, -30, 40, K[i], a=g); globe(c, 360, 290, 260, t, -30, 40, K[i + 1], a=g * f)
            text(c, ('Friday', 'Saturday', 'Sunday', 'Wednesday')[i + (f > .5)], 360, 640, 52, 700, 'ink', g, 'center')
        if s > 0:
            ai(c, 'GCstd', 170, 640, .95, t, s, (.7, -.3), 1); globe(c, 500, 200, 165, t, -30 + 6 * t, 30, a=s); scrawl(c, 'following', 500, 470, 76, 'f', s, 'center'); scrawl(c, 'the weather', 500, 545, 76, 'f', s, 'center')
        src(c, SRC + ', Fig. 3 · maps: ERA5, recolored' if a > .5 else 'real weather, 3 to 8 July 2020, ERA5' if s < .5 else 'illustration · weather: ERA5')
