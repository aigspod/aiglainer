"""Scenes for `flipbook`: everything is drawn in a flipbook (flipkit.py). The page scores are measured (Fig. 6, globe/data/paper.json); the maps on the pages are
illustration. Cues hang on the words. Preview: make preview P=sky/videos/flipbook SCENE=X T="2 8 14"."""
from flipkit import *
import narration
from aiglainer.narrated import scene_ends

AT = cuer(narration)
END = scene_ends(narration)
AU, GCV, AR = steps('Aurora'), steps('GCstd'), steps('Arches')
FIG6 = 'measured: ' + SRC + ', Fig. 6'
MAPS = 'the maps stand in for pages of numbers'


class ColdOpen(Flip):
    dur = END['ColdOpen']; fade_in = .8
    N = AT('ColdOpen', 0, 'Inside, it takes'); E = AT('ColdOpen', 1, 'you might expect'); H = AT('ColdOpen', 2); J = AT('ColdOpen', 2, 'Then it jumps'); L = AT('ColdOpen', 3)
    turns = (AT('ColdOpen', 1) - .3, AT('ColdOpen', 2) - .3)
    cues = [(N, 'count'), (turns[0], 'whoosh_soft'), (turns[1], 'whoosh_soft'), (J, 'impact_soft'), (L + .8, 'chime')]

    def page(self, c, t):
        a = ramp(t, .1, .6); u = ramp(t, self.N, 2.6, e_lin)
        if t < self.turns[0]:
            ai(c, 'Aurora', 430, 900, 1.9, t, a, (.7, -.1), act=window(t, self.N, None)); s = max(1, int(48 * u)); redrawn(c, 800, 250, 880, t, s, a, seed=905 + s % 5)
            text(c, f'step {s} of 48', 1240, 730, 58, 700, 'ink', ramp(t, self.N - .2, .4), 'center')
            for k in range(48):
                rrect(c, 806 + 18.2 * k, 780, 13, 34, 2, fill=DARK['Aurora'] if k < 48 * u else '#cbbd9c', a=a)
            ptag(c, 'illustration: ' + MAPS, a); return
        X0, Y0, W_, H_ = 330, 330, 1350, 480; real = t >= self.turns[1]
        big(c, 'What you’d expect' if not real else 'What it does', 330, 230, 76, 'ink' if not real else 'v', 1); text(c, 'how much each page is like page 1', 330, 285, 32, 500, 'muted', 1); ai(c, 'Aurora', 190, 930, .62, t, 1, (.7, -.4))
        if not real:
            k = ramp(t, self.E - .1, 3.6, e_io); v = 100 - 80 * e_smooth(np.linspace(0, 1, 48)); columns(c, X0, Y0, W_, H_, v, t, k, 1, '#8a9aa6', ticks=(1, 12, 24, 36, 48)); ptag(c, 'illustration: made-up numbers')
        else:
            p = .13 * ramp(t, self.H, 1.6, e_lin) + .74 * ramp(t, self.J - .1, self.L - self.J + .5, e_io) + .13 * ramp(t, self.L + .7, 1.4, e_io)
            columns(c, X0, Y0, W_, H_, AU[:, 0], t, p, 1, DARK['Aurora'], ticks=(1, 6, 12, 24, 36, 49), hot=(49,), hotc='#b3541e', nums=(49,))
            ptag(c, FIG6 + ', out of 100  ·  the last column is the final page')


class Title(Flip):
    dur = END['Title']; fade_in = .2
    S = AT('Title', 1)
    turns = (S - .3,)
    cues = [(0.0, 'impact_soft'), (S - .3, 'whoosh_soft')]

    def page(self, c, t):
        x0 = MX + 60; k = ramp(t, .1, 1.0, e_expo); f = t * 7
        c.save(); c.translate(1340, 560); c.rotate(3)                       # a small flipbook, being flicked
        for j in range(10, -1, -1):
            rrect(c, -300 + 4 * j, -230 + 5 * j, 600, 440, 4, fill='#f6ecd2'); rrect(c, -300 + 4 * j, -230 + 5 * j, 600, 440, 4, stroke=INK, sw=2.4)
        PG = (1, 3, 6, 7, 12, 17, 24, 33, 40, 43, 48, 49); f = max(0, t - .5) * 1.5; u = clamp((f % 1 - .55) / .45); q = PG[(int(f) + (u > 0)) % len(PG)]; redrawn(c, -262, -168, 524, t, q, 1); text(c, str(q) if q < 49 else 'last', 262, 178, 40, 700, 'ink', 1, 'right', kind='hand')
        p = skia.Path(); X = lerp(300, -300, e_io(u)); s = math.sin(math.pi * u); p.moveTo(-300, -230); p.lineTo(X, -230 - 60 * s); p.lineTo(X + 24 * s, 210 - 60 * s); p.lineTo(-300, 210); p.close()
        if 0 < u < 1:
            c.drawPath(p, paint('#fdf7e6', 1)); c.drawPath(p, paint(INK, .9, stroke=3.5))
        c.restore()
        kicker(c, 'an explainer', x0, 270, ramp(t, .2, .8), 'muted', 18)
        with layer(c, k):
            text(c, 'The last page', x0, 400 + (1 - k) * 40, 104, 700, 'ink', 1, tracking=-.01); text(c, 'looks like', x0, 520 + (1 - k) * 40, 104, 700, 'ink', 1, tracking=-.01)
            w = text(c, 'the first', x0, 645 + (1 - k) * 40, 116, 400, 'y', 1, kind='italic'); swash(c, x0 - 4, x0 + w + 6, 674, 'y', 1, ramp(t, .8, .9, e_io), w=4)
        ka = ramp(t, 1.4, .8)
        text(c, '“Representational Similarity Across', x0, 772, 27, 500, 'muted', ka); text(c, 'AI Weather Models”', x0, 806, 27, 500, 'muted', ka)
        text(c, 'K. Tempest  ·  M. Beylich  ·  L. Peralt  ·  G. Craig', x0, 862, 27, 500, 'ink', ka); kicker(c, 'arxiv  ·  december 2026  ·  a preprint', x0, 912, ka, 'muted', 18)


class Flipbook(Flip):
    dur = END['Flipbook']; chapter = 0
    E = AT('Flipbook', 0, 'Each step'); W = AT('Flipbook', 1); T = AT('Flipbook', 1, 'This is the AI'); D = AT('Flipbook', 2); O = AT('Flipbook', 2, "Only it's drawn"); C = AT('Flipbook', 3); H = AT('Flipbook', 4); Z = AT('Flipbook', 4, 'Zero means')
    turns = (D - .3, C - .3)
    cues = [(0.2, 'whoosh'), (W, 'pop'), (D - .3, 'whoosh_soft'), (O, 'count'), (C - .3, 'whoosh_soft'), (H, 'chime'), (Z, 'drop')]

    def page(self, c, t):
        a = ramp(t, .2, .6)
        if t < self.turns[0]:
            header(c, t, '01', 'a flipbook', 'Each step is *a page*')
            k = ramp(t, self.W, .5); globe(c, 440, 600, 190, t, 10, 18, a=k); text(c, 'the weather: one moment,', 440, 850, 32, 600, 'ink', k, 'center'); text(c, 'standing still', 440, 892, 32, 600, 'ink', k, 'center')
            ai(c, 'Aurora', 900, 900, 1.35, t, a, (.7, -.2), act=window(t, self.T, None))
            q = int(max(0, t - self.E) * 2.5) % 48 + 1; x, y = 1190, 400
            for j in range(5, 0, -1):
                rrect(c, x + 5 * j, y + 6 * j, 520, 330, 3, fill='#f1e6c9'); rrect(c, x + 5 * j, y + 6 * j, 520, 330, 3, stroke=INK, sw=2.4)
            rrect(c, x, y, 520, 330, 3, fill='#fffdf4'); box(c, x, y, 520, 330, t, w=4.5, seed=6); redrawn(c, x + 24, y + 24, 472, t, q, ramp(t, self.E, .4), 910); text(c, f'page {q}', x + 494, y + 308, 46, 700, 'ink', ramp(t, self.E, .4), 'right', kind='hand')
            ptag(c, 'illustration: ' + MAPS, a); return
        if t < self.turns[1]:
            header(c, 9, '01', 'a flipbook', 'Drawn in *numbers*')
            u = ramp(t, self.O - .2, 1.6, e_io); h = flat(c, 420, 300, 1080, t, ramp='B', a=1)
            r = np.random.default_rng(8)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(424, 304, 1072 * u, h - 8)); rrect(c, 424, 304, 1072, h - 8, 0, fill='#fffdf4', fa=.72)
            tx = texture('0601', 'B')
            for i in range(17):
                for j in range(19):
                    X, Y = 430 + 56.5 * j, 330 + 28 * i; la = 84 - (Y - 308) / 1080 * 360; lo = (X + 26 - 420) / 1080 * 360 - 180; cc = tx[min(720, max(0, int((90 - la) * 4))), int((lo % 360) * 4) % 1440][:3]
                    text(c, f'{r.normal(0, 1):+.1f}'.replace('-', '−'), X, Y, 21, 700, mix('#%02X%02X%02X' % tuple(cc), INK, .45), 1, kind='mono')
            c.restore(); box(c, 420, 300, 1080, h, t, w=5, seed=905); scrawl(c, 'one drawing of the whole world', 960, 895, 62, 'v', 1, 'center')
            ptag(c, 'illustration: the numbers and colors are made up  ·  weather underneath: ERA5, 1 June 2020'); return
        header(c, 9, '01', 'a flipbook', 'Which places look *alike?*')
        for i, (x, s, rr) in enumerate(((130, 'one page', 'B'), (1010, 'another page', 'odd2'))):
            links(c, x, 370, 760, t, self.C + .5 + .25 * i, 1, .55, rr); text(c, s, x + 380, 352, 34, 600, 'ink', 1, 'center')
        k = ramp(t, self.H - .1, .5); big_score(c, 100, 420, 880, 130, 'f', k); text(c, 'the same answers', 540, 865, 38, 600, 'ink', k)
        k = ramp(t, self.Z - .1, .5); big_score(c, 0, 1090, 880, 130, 'c', k); text(c, 'no better than', 1160, 845, 38, 600, 'ink', k); text(c, 'two unrelated maps might', 1160, 890, 38, 600, 'ink', k)
        ptag(c, 'illustration: the links are made up  ·  green: similar  ·  red: not')


class Edits(Flip):
    dur = END['Edits']; chapter = 0
    S = AT('Edits', 0, '16 steps'); N = AT('Edits', 1); V = AT('Edits', 1, '99 out of'); B = AT('Edits', 2); L = AT('Edits', 2, 'By the last'); D = AT('Edits', 3); E = AT('Edits', 3, 'with a bigger')
    turns = (B - .3,)
    cues = [(0.2, 'whoosh'), (S, 'count'), (V, 'pop'), (B - .3, 'whoosh_soft'), (L + 1.2, 'drop'), (E, 'pop')]

    def page(self, c, t):
        header(c, t, '01', 'a flipbook', 'One that *edits*'); a = ramp(t, .3, .8); late = t >= self.turns[0]
        u = ramp(t, self.S, 1.6, e_lin) if t < self.N else ramp(t, self.N, self.V - self.N + 1.2, e_lin) if not late else ramp(t, self.B + .2, self.L - self.B + .9, e_io)
        s = max(1, int(round(16 * u))) if t > self.S else 1
        ai(c, 'GCstd', 250, 950, .8, t, a, (.7, -.5)); edited(c, 390, 330, 560, t, s, a); text(c, f'page {s} of 16', 670, 650, 48, 700, 'ink', a, 'center', kind='hand')
        x, y, w, h = 1110, 350, 620, 430
        if not late:
            k = ramp(t, self.N, .5); text(c, 'compared with the page before', x, y - 24, 32, 600, 'ink', k); columns(c, x, y, w, h, beside('GCstd'), t, clamp((s - 1) / 15) if t > self.N else 0, k, '#2f7a68', first=2, ticks=(2, 6, 11, 16)); big_score(c, 99, 670, 880, 170, 'f', ramp(t, self.V, .4)); 
        else:
            text(c, 'compared with page 1', x, y - 24, 32, 600, 'ink'); columns(c, x, y, w, h, GCV[:, 0], t, s / 16, 1, '#2f7a68', ticks=(1, 6, 11, 16), nums=(16,), hot=(16,), hotc='#b3541e'); k = ramp(t, self.L + .9, .5); text(c, 'about', 560, 880, 46, 500, 'muted', k, 'right'); big_score(c, 30, 680, 890, 170, 'y', k)
            k = ramp(t, self.E, .5); arrowink(c, x + 560, y + 78, x + w - 24, y + 232, t, 'c', k, 6, k, -.12); scrawl(c, 'a bigger step', x + 385, y + 62, 52, 'c', k)
        ptag(c, FIG6 + ' (GraphCast Standard), out of 100  ·  ' + MAPS, a)


class Jumps(Flip):
    dur = END['Jumps']; chapter = 1
    A = AT('Jumps', 1); S7 = AT('Jumps', 2); V7 = AT('Jumps', 2, 'it scores 22'); J = AT('Jumps', 3); V17 = AT('Jumps', 3, 'that one scores'); F = AT('Jumps', 4); C = AT('Jumps', 4, "It's a book")
    turns = (S7 + .1, J + .5)
    cues = [(0.2, 'whoosh'), (turns[0], 'whoosh_soft'), (V7, 'impact_soft'), (turns[1], 'whoosh_soft'), (V17, 'impact_soft'), (F + .3, 'tick'), (F + .9, 'tick'), (C, 'chime')]

    def page(self, c, t):
        header(c, t, '02', 'the jumps', 'One that *jumps*'); a = ramp(t, .3, .8); J_ = [7, 17, 33, 43]
        s = 1 + 5 * ramp(t, self.A, self.S7 - self.A - .5, e_lin) if t < self.turns[0] else 7 + 9 * ramp(t, self.V7 + 1.9, max(.4, self.J - self.V7 - 1.5), e_lin) if t < self.turns[1] else 17 + 32 * ramp(t, self.F - .2, 2.6, e_lin); s = int(s)
        ai(c, 'Aurora', 235, 560, .72, t, a, (.7, -.1)); redrawn(c, 400, 300, 560, t, s, a); text(c, f'page {s}' if s < 49 else 'the final page', 1000, 350, 56, 700, 'ink', a, kind='hand'); text(c, 'of 48' if s < 49 else '', 1150 + (22 if s > 9 else 0), 350, 34, 500, 'muted', a)
        b = beside('Aurora'); x, y, w, h = 210, 650, 1540, 235; k = ramp(t, .6, .6); hot = [p for p in J_ if p <= s]
        columns(c, x, y, w, h, b, t, (s - 1) / 48 if s > 1 else 0, k, DARK['Aurora'], first=2, ticks=(2, 7, 17, 33, 43, 49), hot=J_, nums=hot, size=44); text(c, 'compared with the page before', 1750, y - 24, 30, 600, 'ink', k, 'right')
        for p, t0, v in ((7, self.V7, 22), (17, self.V17, 6)):
            q = window(t, t0 - .1, (self.V7 + 1.7 if p == 7 else self.F) - .1); big_score(c, v, 1240, 545, 210, 'c', q)
        q = ramp(t, self.C, .5); scrawl(c, 'a book with chapters', 1010, 500, 74, 'v', q); 
        ptag(c, FIG6 + ' (Aurora), out of 100  ·  ' + MAPS, a)


class Shrink(Flip):
    dur = END['Shrink']; chapter = 1
    N = AT('Shrink', 0, 'Nothing in'); B = AT('Shrink', 0, "It's how"); A = AT('Shrink', 1); Q = AT('Shrink', 1, 'so that every'); S = AT('Shrink', 2); U = AT('Shrink', 3); U2 = AT('Shrink', 3, 'it blows')
    turns = (A + .1, S + .3, U + .9, U2 + .7)
    cues = [(0.2, 'whoosh')] + [(q, 'whoosh_soft') for q in turns]

    def page(self, c, t):
        header(c, t, '02', 'the jumps', 'The map *changes size*'); a = ramp(t, .3, .8); st = sum(t >= q for q in self.turns); s = (6, 7, 17, 33, 43)[st]
        redrawn(c, 330, 285, 900, t, s, a)
        L = ('full detail', 'bigger squares', 'bigger still', 'smaller again', 'full detail'); scrawl(c, L[st], 1290, 420, 72, 'v', a); text(c, 'the same world,', 1290, 480, 34, 500, 'muted', a); text(c, ('the same moment', 'cut into fewer pieces', 'cut into fewer pieces', 'in more pieces again', 'the same moment')[st], 1290, 522, 34, 500, 'muted', a)
        k = ramp(t, self.B, .6); sh = stairs(c, 260, 782, 1400, t, 1, k, names=False, drop=62); x0, x1, y = sh[st]
        ring(c, (x0 + x1) / 2, y - 24, (x1 - x0) / 2 + 24, t, ry=42, w=7, colour='c', a=k, seed=12); text(c, ('pages 1 to 6', '7 to 16', '17 to 32', '33 to 42', '43 to 48')[st], (x0 + x1) / 2, y + 46, 30, 700, 'c', k, 'center')
        ptag(c, 'where the map changes size: ' + SRC + ', A.1.2  ·  illustration: the squares are drawn larger than they are', a)


class Wire(Flip):
    dur = END['Wire']; chapter = 2
    L = AT('Wire', 1); K = AT('Wire', 1, 'So it helps'); S = AT('Wire', 2, 'is saved'); H = AT('Wire', 2, 'and handed'); E = AT('Wire', 3); F = AT('Wire', 3, 'Half of'); N = AT('Wire', 4); V = AT('Wire', 4, 'It scores')
    turns = (E - .3,)
    cues = [(0.2, 'whoosh'), (K, 'pop'), (H, 'draw'), (E - .3, 'whoosh_soft'), (F, 'chime'), (V + .3, 'impact_soft')]

    def page(self, c, t):
        header(c, t if t < self.turns[0] else 9, '03', 'the last page', 'A copy, *kept aside*'); a = ramp(t, .3, .8)
        if t < self.turns[0]:
            sh = stairs(c, 260, 610, 1400, t, 1, a, drop=120); x1, y1 = sh[0][1] - 14, sh[0][2]; x2 = sh[4][0] + 14
            k = ramp(t, self.L, .5) * (1 - ramp(t, self.S, .4)); scrawl(c, 'fine detail can get lost down here', 960, 940, 46, 'c', k, 'center')
            q = ramp(t, self.S - .4, .5); u = ramp(t, self.H - .1, 1.8, e_io); ring(c, x1, y1 - 25, 34, t, w=7, colour='y', a=q, seed=9)
            pts = np.array([(lerp(x1, x2, v), y1 - 60 - 190 * math.sin(math.pi * v) ** .8) for v in np.linspace(0, 1, 40)]); ink(c, pts, t, 9, RUST, 1 if u > 0 else 0, 10, prog=u); p = end_point(pts, u)
            with layer(c, q):
                flat(c, p[0] - 95, p[1] - 90, 190, t, ramp='B', rim=4); 
            text(c, 'a copy of page 6', p[0] + (0 if u > .1 else 40), p[1] - 112, 36, 700, 'y', q, 'center')
            ptag(c, 'where the copy goes: Beylich et al. 2026, Fig. 2  ·  illustration', a); return
        h = redrawn(c, 200, 330, 880, t, 49); k = ramp(t, self.F - .1, .5)
        text(c, 'the final page', 640, 312, 34, 600, 'ink', 1, 'center'); text(c, 'half its numbers: worked on', 420, 330 + h + 50, 38, 700, 'g', k, 'center'); text(c, 'the copy of page 6', 890, 330 + h + 50, 38, 700, 'v', k, 'center')
        flat(c, 1230, 330, 480, t, ramp='B', seed=915); text(c, 'page 1', 1470, 312, 34, 600, 'ink', 1, 'center')
        k = ramp(t, self.N, .6); arrowink(c, 1225, 480, 1095, 480, t, 'y', k, 7, k); arrowink(c, 1095, 480, 1225, 480, t, 'y', k, 7, k)
        k = ramp(t, self.V + .2, .5); text(c, 'about', 1360, 760, 42, 500, 'muted', k, 'right'); big_score(c, 66, 1480, 780, 200, 'y', k, 'out of 100, last page against first')
        ptag(c, FIG6 + '; the copy: Beylich et al. 2026, Fig. 2  ·  stand-in maps: the halves mix in every place')


class OtherWire(Flip):
    dur = END['OtherWire']; chapter = 2
    S = AT('OtherWire', 1); C = AT('OtherWire', 1, 'It hands'); F = AT('OtherWire', 2); W = AT('OtherWire', 2, 'and gets worked'); V = AT('OtherWire', 3); D = AT('OtherWire', 4); P = AT('OtherWire', 4, "The paper doesn't")
    cues = [(0.2, 'whoosh'), (S, 'draw'), (C, 'draw'), (W, 'count'), (V + 1.2, 'impact_soft'), (P, 'drop')]

    def page(self, c, t):
        header(c, t, '03', 'the last page', 'Another AI’s *copy*'); a = ramp(t, .3, .8); ai(c, 'Arches', 250, 900, 1.05, t, a, (.7, -.1), label='ArchesWeather')
        k = ramp(t, self.S - .1, .8); X, Y, W_ = 480, 560, 1230; g = 26; u = (W_ - 2 * g) / 32; sh = ((X, 4, 0), (X + 4 * u + g, 24, 1), (X + 28 * u + 2 * g, 4, 0)); w = ramp(t, self.W, 1.2)
        for i, (x, n, l) in enumerate(sh):
            y = Y + 130 * l; ink(c, [(x, y), (x + n * u, y)], t, 9, DARK['Arches'], k, 20 + i)
            for j in range(n):
                hot = i == 2 and w * 4 > j; box(c, x + u * j + 2, y - 48, u - 4, 42, t, w=2.6, fill='#e3a078' if hot else RAMPS['terra'][3 if not l else 4], a=k, seed=30 + j, amp=.6)
            text(c, ('1 to 4', '5 to 28', '29 to 32')[i], x + n * u / 2, y + 38, 28, 600, 'muted', k, 'center')
        q = ramp(t, self.C, 1.6, e_io); x1, x2 = sh[0][0] + 4 * u - 14, sh[2][0] + 14; pts = np.array([(lerp(x1, x2, v), Y - 60 - 130 * math.sin(math.pi * v) ** .8) for v in np.linspace(0, 1, 40)]); ink(c, pts, t, 9, RUST, 1 if q > 0 else 0, 10, prog=q)
        text(c, 'a copy', (x1 + x2) / 2, Y - 214, 38, 700, 'y', ramp(t, self.C + .5, .5), 'center'); k = ramp(t, self.F + .4, .5); text(c, 'four more steps', 1690, Y + 78, 32, 700, 'c', k, 'center')
        k = ramp(t, self.V + 1.1, .5); big_score(c, 4, 760, 905, 170, 'c', k); text(c, 'last page', 840, 855, 36, 600, 'ink', k); text(c, 'against first', 840, 898, 36, 600, 'ink', k)
        k = ramp(t, self.V + 1.5, .5); big_score(c, 66, 1300, 905, 170, 'v', .55 * k); text(c, 'Aurora', 1420, 880, 36, 600, 'muted', k)
        ptag(c, FIG6 + '; where the copy goes in: A.1.3  ·  that this explains the 4 is our guess', a)


class Handwriting(Flip):
    dur = END['Handwriting']; chapter = 2
    O = AT('Handwriting', 0, 'or only the'); T = AT('Handwriting', 1); R = AT('Handwriting', 1, 'trained to rewrite'); G = AT('Handwriting', 2); A = AT('Handwriting', 2, "Aurora's"); X = AT('Handwriting', 3); M = AT('Handwriting', 4); N = AT('Handwriting', 4, 'Not all')
    turns = (T - .3, G - .3)
    cues = [(0.2, 'whoosh'), (O, 'pop'), (T - .3, 'whoosh_soft'), (R, 'count'), (G - .3, 'whoosh_soft'), (G + .8, 'draw'), (A, 'draw'), (N, 'drop')]

    def words(self, c, x, y, s, kind, colour, a, prog=1.0):
        L = ('rain in the west,', 'clear by evening')
        for i, q in enumerate(L):
            text(c, q[:int(math.ceil(len(q) * clamp(prog * 2 - i)))], x, y + s * 1.35 * i, s, 600, colour, a, kind=kind)

    def page(self, c, t):
        header(c, t if t < self.turns[0] else 9, '03', 'the last page', 'New picture, or new *handwriting?*'); a = ramp(t, .3, .8)
        if t < self.turns[0]:
            for i, (x, kd, cc, t0) in enumerate(((230, 'hand', 'ink', .4), (1010, 'mono', 'v', 1.1))):
                k = ramp(t, t0, .6); box(c, x, 400, 680, 330, t, w=5, fill='#fffdf4', a=k, seed=5 + i); self.words(c, x + 60, 540, 72 if i == 0 else 54, kd, cc, k, (t - t0) / 1.6)
            k = ramp(t, self.O, .5); scrawl(c, 'the same message', 960, 860, 78, 'y', k, 'center'); ptag(c, 'illustration', a); return
        if t < self.turns[1]:
            box(c, 170, 400, 520, 330, t, w=5, fill='#fffdf4', seed=5); write(c, 'GCstd', signs('GCstd', 'Lima', 36)[0][:18], 200, 440, 470, 62, 1.35); text(c, 'an early page', 430, 380, 34, 600, 'ink', 1, 'center')
            reader(c, 960, 590, 1.7, t); text(c, 'a translator', 960, 812, 36, 700, 'ink', 1, 'center')
            u = ramp(t, self.R, 2.8, e_lin); box(c, 1230, 400, 520, 330, t, w=5, fill='#fffdf4', seed=6); write(c, 'Aurora', signs('Aurora', 'Lima', 36)[0][:18], 1260, 440, 470, 62, 1.35, colour=DARK['GCstd'], prog=u); text(c, 'in the style of the last page', 1490, 380, 34, 600, 'ink', 1, 'center')
            for x0, x1, k in ((705, 830, 1), (1090, 1215, ramp(t, self.R - .3, .5))):
                arrowink(c, x0, 570, x1, 570, t, BLUE, k, 7, k)
            text(c, 'one for each page, from the team’s earlier work', 960, 880, 34, 500, 'muted', 1, 'center'); ptag(c, 'illustration: made-up signs'); return
        for y, w, v0, v1, t0, lab in ((400, 'GCstd', GCV.min(), 86, self.G + .5, 'GraphCast: the two least alike pages'), (650, 'Aurora', AU.min(), 58, self.A, 'Aurora: the two least alike pages')):
            ai(c, w, 260, y + 160, .62, t, 1, (.7, 0)); k = ramp(t, t0, 1.6, e_io); v = lerp(v0, v1, k); cc = DARK[w]
            bar(c, 430, y + 30, 950, 92, v, v, cc, 1, t, size=110, label=lab, seed=980 + y, num=True)
            text(c, 'as it is' if k < .5 else 'translated', 1590, y + 95, 34, 600, 'muted', 1)
        k = window(t, self.X, self.M - .1); scrawl(c, 'some of that is just what they were trained for', 960, 900, 58, 'muted', k, 'center')
        scrawl(c, 'a good part was handwriting', 760, 900, 66, 'y', ramp(t, self.M + .3, .5), 'center'); scrawl(c, 'not all', 1460, 900, 66, 'c', ramp(t, self.N, .4), 'center')
        ptag(c, 'measured: ' + SRC + ', Figs. 6 and 7 (GraphCast Standard, Aurora), out of 100')


class Payoff(Flip):
    dur = END['Payoff']; chapter = 2
    B = AT('Payoff', 0, 'It depends'); G = AT('Payoff', 1); A = AT('Payoff', 1, 'Aurora redraws'); K = AT('Payoff', 1, 'and keeps'); F = AT('Payoff', 2)
    turns = (F - .2,)
    cues = [(0.2, 'whoosh_soft'), (G, 'pop'), (A, 'pop'), (K, 'draw'), (F - .2, 'whoosh_soft'), (F + .6, 'chime')]

    def page(self, c, t):
        a = ramp(t, .2, .6)
        if t < self.turns[0]:
            big(c, 'It depends how it’s built', 960, 190, 76, 'ink', ramp(t, self.B, .5), 'center'); kg, ka = (.6 + .4 * ramp(t, q, .5) for q in (self.G, self.A))
            with layer(c, a * kg):
                s = int(max(0, t) * 5) % 16 + 1; edited(c, 200, 300, 620, t, s); ai(c, 'GCstd', 510, 930, .85, t, 1, (0, -.7)); scrawl(c, 'edits one drawing', 510, 648, 60, 'f', 1, 'center')
            with layer(c, a * ka):
                s = (int(max(0, t) * 6) % 49) + 1; redrawn(c, 1080, 300, 620, t, s, seed=915); ai(c, 'Aurora', 1390, 930, .8, t, 1, (0, -.7)); scrawl(c, 'redraws it, again and again', 1390, 648, 60, 'v', 1, 'center')
                k = ramp(t, self.K, .5); flat(c, 1560, 740, 190, t, ramp='B', a=k, rot=5, rim=4, seed=920); text(c, 'an early sketch', 1655, 880, 28, 600, 'y', k, 'center')
            ptag(c, 'illustration: ' + MAPS, a); return
        big(c, 'Both make good forecasts', 960, 230, 84, 'f', 1, 'center')
        for x, w in ((620, 'GCstd'), (1300, 'Aurora')):
            ai(c, w, x, 900, 1.5, t, 1, (0, 0), 1)
        ptag(c, 'illustration')


class End(Flip):
    dur = END['End']; fade_out = 1.6; rough = .6
    I = AT('End', 0, 'When you work'); H = AT('End', 0, 'Or do you'); P = AT('End', 1)
    cues = [(0.3, 'whoosh_soft'), (H, 'pop'), (P, 'pop')]

    def page(self, c, t):
        kicker(c, 'a question to think about', MX + 20, 180, ramp(t, .2, .7), 'y', 22); a = ramp(t, .4, .8)
        rich(c, 'When you work something out, do you keep {y:fixing one draft?}', MX + 20, 270, 58, 1600, t, self.I, .08, .5); rich(c, 'Or do you start over, and then go back to your {y:first idea?}', MX + 20, 350, 58, 1600, t, self.H, .08, .5)
        person(c, 960, 830, 1.05, t, a, '#7fa9c4', RUST, .5 * math.sin(.8 * t))
        for i, (x, y, r) in enumerate(((330, 480, -7), (560, 560, 4), (1190, 550, -5), (1420, 480, 6))):
            k = ramp(t, .8 + .35 * i, .5); rrect(c, x, y, 190, 240, 3, fill='#fffdf4', a=k); c.save(); c.rotate(r, x + 95, y + 120); box(c, x, y, 190, 240, t, w=4.5, fill='#fffdf4', a=k, seed=60 + i)
            u = np.linspace(0, 5.4 * math.pi * (.6 + .13 * i), 60); ink(c, np.stack([x + 95 + 3.6 * u * np.cos(u + i * (i < 3)), y + 120 + 3.6 * u * np.sin(u + i * (i < 3))], 1), t, 5, RUST if i in (0, 3) else BLUE, k, 70 + i); c.restore()
        k = ramp(t, self.P, .8)
        text(c, 'Tempest, Beylich, Peralt and Craig, December 2026 (a preprint)', MX + 20, 940, 28, 600, 'ink', k); text(c, 'arxiv.org/abs/2612.30599', MX + 20, 980, 28, 500, 'g', k, kind='mono')
        text(c, 'an unofficial explainer, not made by the authors', 1800, 980, 21, 500, 'muted', k, 'right', kind='mono')
