"""Native 9:16 scenes for the shorts of the `six` video. Each draws in aiglainer.short.BOX (720 x 700), origin top-left.
  sky-notebooks  BooksHook, BooksAsk (illustration; how many numbers: Table 1)
  sky-july       JulyHook, JulyWhy (measured: Figs. 5 and 15, videos/globe/data/paper.json)"""
from skykit import *
import narration
from aiglainer.narrated import scene_ends

AT = cuer(narration)
END = scene_ends(narration)
MON = 'JFMAMJJASOND'


def src(c, s, a=1.0, y=694):
    text(c, s, 360, y, 19, 400, 'muted', a, 'center', kind='mono')


class BooksHook(Scene):
    vertical = True
    dur = END.get('BooksHook', 9)
    W = AT('BooksHook', 0, 'Each one'); F = AT('BooksHook', 1); O = AT('BooksHook', 1, 'The other'); Q = AT('BooksHook', 2)
    cues = [(W, 'draw'), (F, 'pop'), (O, 'pop'), (Q + .3, 'drop')]

    def draw(self, c, t):
        b = ramp(t, self.W - .2, .6)
        flat(c, 210, 14, 300, t, a=1 - .0 * b); ai(c, 'GCstd', 110, 655, .6, t, 1, (.7, -.6 + .4 * b)); ai(c, 'Aurora', 610, 655, .56, t, 1, (-.7, -.6 + .4 * b))
        for i, (w, x, sz, n, t0) in enumerate((('GCstd', 36, 32, 'about 500', self.F), ('Aurora', 384, 13, '4,000', self.O))):
            leaf(c, w, 'London', x, 186, 300, 232, t, ramp(t, self.W - .2 + .3 * i, .5), (-2, 2)[i], sz, clamp((t - self.W - .3 * i) / 2.4), seed=5 + i, top=44)
            k = ramp(t, t0 + .2, .4); X = (272, 462)[i]; text(c, n, X, 520, 37, 700, 'y' if i == 0 else 'v', k, 'center'); text(c, 'numbers', X, 556, 28, 500, 'muted', k, 'center')
        scrawl(c, 'same thing?', 364, 640, 60, 'c', ramp(t, self.Q + .2, .4), 'center')
        src(c, 'signs made up · counts: ' + SRC + ', Table 1')


class BooksAsk(Scene):
    vertical = True
    dur = END.get('BooksAsk', 20)
    Q = AT('BooksAsk', 0, 'Which places'); P = AT('BooksAsk', 1); C = AT('BooksAsk', 1, 'Is Paris like Cairo'); D = AT('BooksAsk', 2); I = AT('BooksAsk', 2, 'If the answers'); S = AT('BooksAsk', 3); L = AT('BooksAsk', 3, 'You have to'); M = AT('BooksAsk', 4); H = AT('BooksAsk', 4, 'How much')
    cues = [(Q, 'pop'), (P, 'draw'), (C, 'draw'), (D, 'count'), (I + 1, 'chime'), (S, 'whoosh_soft'), (M, 'draw')]

    def draw(self, c, t):
        d = ramp(t, self.D - .2, .5); s = ramp(t, self.S - .2, .5); p = 1 - d
        if p > 0:                                               # two pages from each notebook, the same question
            for i, (w, y, sz) in enumerate((('GCstd', 20, 22), ('Aurora', 350, 17))):
                k = p * ramp(t, .3 + .5 * i, .5); ai(c, w, 100, y + 290, .56, t, k, (.7, 0))
                second = ramp(t, self.C - .1, .3); 
                for j, pl in enumerate(('Paris', 'London', 'Cairo')):
                    a = k if j == 0 else k * (1 - second) if j == 1 else k * second
                    leaf(c, w, pl, 205 if j == 0 else 372, y, 152, 290, t, a, (-1.5, 1.5, 1.5)[j], sz, 1, match=ramp(t, self.P, .4) if j == 1 else 0, seed=11 + j + 20 * i, top=40)
                q = p * ramp(t, self.P + .7 + .2 * i, .3) * (1 - second); scrawl(c, 'alike', 620, y + 160, 58, 'f', q, 'center'); q = p * ramp(t, self.C + .8 + .2 * i, .3); scrawl(c, 'not alike', 622, y + 160, 48, 'c', q, 'center')
        m = d * (1 - s)
        if m > 0:                                               # the two lists of answers
            r = np.random.default_rng(4); n = 9; pr = int(max(0, t - self.D) * 3)
            for i, (w, x) in enumerate((('GCstd', 118), ('Aurora', 412))):
                ai(c, w, x + 95, 180, .42, t, m, ((.7, -.7)[i], .3)); box(c, x, 195, 190, 400, t, r=8, w=5, fill=PAPER, a=m, seed=41 + i)
                for j in range(n):
                    e = j + max(0, pr - n); ok = '1010010110100110010110100101101001'[e % 34] == '1'; k = m if j < pr else 0; scrawl(c, 'alike' if ok else 'not alike', x + 95, 236 + 42 * j, 38, 'f' if ok else 'c', k, 'center')
            text(c, 'thousands of places', 360, 640, 34, 600, 'muted', m * (1 - ramp(t, self.I + .8, .3)), 'center'); scrawl(c, 'sorted the same way', 360, 646, 58, 'f', m * ramp(t, self.I + 1, .4), 'center')
        if s > 0:
            for i, w in enumerate(WHO):
                ai(c, w, 125 + 235 * (i % 3), 262 + 235 * (i // 3), .52, t, clamp(s * ramp(t, self.S + .12 * i, .4, e_back)), (.75 * math.sin(.9 * t + 1.9 * i), .35 * math.cos(.7 * t + i)), .5)
            k = window(t, self.L, self.M - .1); text(c, 'leave out:', 360, 545, 32, 600, 'muted', k, 'center'); scrawl(c, 'cold poles', 200, 610, 54, 'g', k, 'center'); scrawl(c, 'warm tropics', 520, 610, 54, 'c', k, 'center'); ink(c, [(100, 596), (300, 588)], t, 5, INK, ramp(t, self.L + 1.6, .4) * k, 4); ink(c, [(400, 596), (640, 588)], t, 5, INK, ramp(t, self.L + 2.2, .4) * k, 5)
            k = ramp(t, self.M, .5); scrawl(c, 'only partly', 360, 600, 84, 'y', k, 'center')
        src(c, 'illustration: made-up pages and answers' if t < self.S else 'results: ' + SRC)


def months(c, x, y, w, h, key, t, prog=1.0, a=1.0, colour='#2f6690', mark=(), size=46, lo=0, hi=80):
    v = np.array(paper()['months'][key]) * 100; X = lambda i: x + w * i / 11; Y = lambda q: y + h * (1 - (q - lo) / (hi - lo))
    for q in range(lo, hi + 1, 20):
        line(c, x - 12, Y(q), x + w + 12, Y(q), INK, .13 * a, 2.5); text(c, str(q), x - 20, Y(q) + 9, 28, 500, 'muted', a, 'right')
    for i, m in enumerate(MON):
        text(c, m, X(i), y + h + 38, 28, 700 if i in mark else 500, 'ink' if i in mark else 'muted', a, 'center')
    pts = [(X(i), Y(q)) for i, q in enumerate(v)]; ink(c, np.array(pts), t, 8, colour, a, 7, .6, prog=prog)
    for i in mark:
        k = a * clamp(prog * 11 - i); circle(c, *pts[i], 13, fill=INK, a=k); circle(c, *pts[i], 9, fill=colour, a=k); text(c, str(int(round(v[i]))), pts[i][0], pts[i][1] + (64 if i == 6 else -26), size, 700, colour, k, 'center')
    return X, Y


def belt(c, x, y, w, t, la0, la1, colour, a):
    ya, yb = (y + (84 - q) / 360 * w for q in (la0, la1)); box(c, x - 5, ya, w + 10, yb - ya, t, w=7, colour=colour, a=a, seed=71, fill=None)


class JulyHook(Scene):
    vertical = True
    dur = END.get('JulyHook', 9)
    I = AT('JulyHook', 0, "This isn't"); S = AT('JulyHook', 1); W = AT('JulyHook', 1, 'Over the whole'); B = AT('JulyHook', 2); D = AT('JulyHook', 2, "there's a dip")
    cues = [(I, 'pop'), (W, 'draw'), (B, 'whoosh_soft'), (D, 'drop')]

    def draw(self, c, t):
        m = ramp(t, self.S - .2, .6, e_io); b = ramp(t, self.B - .1, .6)
        if m < 1:
            a = 1 - m; ai(c, 'AIFS', 200, 640, .86, t, a, (.7, 0)); ai(c, 'GCstd', 520, 640, .88, t, a, (-.7, 0))
            for x, r_ in ((200, 'blue'), (520, 'A')):
                globe(c, x, 150, 120, t, 10 + 8 * t, 22, '0705', r_, a=a)
            text(c, 'the picture inside', 360, 312, 32, 600, 'muted', a * ramp(t, self.I + 1, .5), 'center')
        if m > 0:
            flat(c, 130, 14, 460, t, '0705', a=m, warm=1 - .6 * b, cloud=1 - .5 * b); belt(c, 130, 14, 460, t, 60, 40, 'c', m * b)
            text(c, 'the whole world' if t < self.B else '40 to 60 degrees north', 360, 288, 32, 700, 'ink' if t < self.B else 'c', m, 'center')
            k = m * (1 - b); months(c, 80, 330, 590, 270, 'all/AIFS-GCstd', t, ramp(t, self.W, 2.2, e_io), k, '#5b6f86') if k > .01 else None
            months(c, 80, 330, 590, 270, 'north/AIFS-GCstd', t, ramp(t, self.B + .6, 2.4, e_io), m * b, '#c0392b', (6,)) if b > .01 else None
        src(c, SRC + ', Figs. 5, 15 · map: ERA5' if m > .5 else 'illustration · weather: ERA5')


class JulyWhy(Scene):
    vertical = True
    dur = END.get('JulyWhy', 20)
    M = AT('JulyWhy', 0, 'In March'); J = AT('JulyWhy', 0, 'In July'); Y = AT('JulyWhy', 1); W = AT('JulyWhy', 1, 'In winter'); U = AT('JulyWhy', 1, 'In summer'); S = AT('JulyWhy', 2); N = AT('JulyWhy', 2, "there's no dip"); P = AT('JulyWhy', 3); Q = AT('JulyWhy', 3, 'What would')
    cues = [(M, 'pop'), (J, 'drop'), (Y, 'whoosh_soft'), (S, 'whoosh_soft'), (N, 'draw'), (Q, 'chime')]

    def draw(self, c, t):
        g = window(t, self.Y - .2, self.S - .2); a = 1 - ramp(t, self.Y - .2, .5); s = ramp(t, self.S - .1, .5) * (1 - ramp(t, self.P - .1, .5)); p = ramp(t, self.P, .5)
        if a > 0:
            ai(c, 'AIFS', 220, 215, .5, t, a, (.7, .2)); ai(c, 'GCstd', 500, 215, .5, t, a, (-.7, .2)); text(c, '40 to 60 degrees north', 360, 268, 30, 700, 'ink', a, 'center')
            pr = 2.05 / 11 * ramp(t, self.M - .8, .8) + (6.05 - 2.05) / 11 * ramp(t, self.J - .8, .9) + 5 / 11 * ramp(t, self.J + 1.2, 1.2); months(c, 80, 330, 590, 270, 'north/AIFS-GCstd', t, min(1, pr), a, '#c0392b', (2, 6), 56)
        if g > 0:
            for i, (x, s_, key, t0) in enumerate(((20, 'winter', '0124', self.W), (375, 'summer', '0705', self.U))):
                k = g * ramp(t, t0 - .1, .5); globe(c, x + 162, 235, 150, t, -40, 48, key, a=g); text(c, s_, x + 162, 440, 40, 700, 'g' if i == 0 else 'c', g, 'center')
                r = np.random.default_rng(6)
                if i == 0:
                    for q, (u, v, R) in enumerate(((-45, 20, 58), (62, -20, 48))):
                        th = np.linspace(0, 4.4 * math.pi, 70); rr = R * th / th[-1]; X, Y = x + 162 + u, 235 + v; ink(c, np.stack([X + rr * np.cos(th + 1.2 * t), Y + rr * np.sin(th + 1.2 * t)], 1), t, 6, INK, k, 20 + q)
                else:
                    for q in range(12):
                        z = r.uniform(0, 2 * math.pi); R = 125 * math.sqrt(r.random()); X, Y = x + 162 + R * math.cos(z), 235 + R * math.sin(z); th = np.linspace(0, 3.4 * math.pi, 24); rr = 15 * th / th[-1]; ink(c, np.stack([X + rr * np.cos(th + 3 * t + q), Y + rr * np.sin(th + 3 * t + q)], 1), t, 4, INK, k, 30 + q)
                text(c, ('big storms,', 'small ones,')[i], x + 162, 490, 32, 500, 'ink', k, 'center'); text(c, ('across oceans', 'here and there')[i], x + 162, 530, 32, 500, 'ink', k, 'center')
            scrawl(c, 'our guess', 360, 630, 74, 'y', g, 'center')
        if s > 0:
            flat(c, 130, 14, 460, t, '0124', a=s, warm=.4, cloud=.5); belt(c, 130, 14, 460, t, -40, -60, '#2f7a55', s); text(c, 'the south: no dip', 360, 288, 32, 700, 'f', s, 'center')
            months(c, 80, 330, 590, 270, 'south/AIFS-GCstd', t, ramp(t, self.S + .6, 2, e_io), s, '#2f7a55')
        if p > 0:
            ai(c, 'AIFS', 210, 610, .86, t, p, (.6, -.4)); ai(c, 'GCstd', 520, 610, .88, t, p, (-.6, -.4)); big(c, 'Your guess?', 360, 170, 96, 'y', ramp(t, self.Q, .5), 'center')
        src(c, 'illustration: our guess · weather: ERA5' if g > .5 else 'not settled in the paper' if p > .5 else SRC + ', Fig. 15 · AIFS, GraphCast Std')
