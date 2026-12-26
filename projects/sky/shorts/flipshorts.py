"""Native 9:16 scenes for the shorts of the `flipbook` video, drawn as a flipbook page ten times a second. Each draws in aiglainer.short.BOX (720 x 700).
  sky-redraw  RedrawHook, RedrawJump    sky-copy  CopyHook, CopyKept
Scores measured (Fig. 6, videos/globe/data/paper.json); the maps stand in for pages of numbers."""
from flipkit import *
import narration
from aiglainer.narrated import scene_ends

AT = cuer(narration)
END = scene_ends(narration)
AU, GCV, AR = steps('Aurora'), steps('GCstd'), steps('Arches')


def src(c, s, a=1.0, y=694):
    text(c, s, 360, y, 19, 400, 'muted', a, 'center', kind='mono')


class VFlip(Flip):
    """A flipbook page the size of the shorts' box."""
    vertical = True

    def draw(self, c, t):
        q = math.floor(t * FPS_) / FPS_; r = np.random.default_rng(int(q * FPS_) + 5); x, y, w, h = 4, 2, 704, 664
        for k in range(5, 0, -1):
            rrect(c, x + 2.2 * k, y + 2.4 * k, w, h, 5, fill='#efe3c6' if k % 2 else '#d8c8a2'); rrect(c, x + 2.2 * k, y + 2.4 * k, w, h, 5, stroke='#8f7d58', sw=1.2, a=.8)
        c.save(); c.translate(*(r.uniform(-1.2, 1.2, 2)))
        self.sheet(c, q)
        for tf in self.turns:
            u = (t - tf) / .4
            if 0 < u < 1:
                u = e_io(u); X = lerp(x + w + 30, x - 60, u); s = math.sin(math.pi * u); p = skia.Path(); p.moveTo(x - 4, y - 4); p.lineTo(X, y - 4); p.quadTo(X + 50 * s, y + h * .55, X - 40 * s, y + h + 4); p.lineTo(x - 4, y + h + 4); p.close()
                c.save(); c.clipPath(p, True); self.sheet(c, tf - .06); c.restore(); e = skia.Path(); e.moveTo(X, y - 4); e.quadTo(X + 50 * s, y + h * .55, X - 40 * s, y + h + 4); c.drawPath(e, paint('shadow', .28, stroke=24, blur=9)); c.drawPath(e, paint('#fffdf4', 1, stroke=10)); c.drawPath(e, paint(INK, .9, stroke=3))
        c.restore()
        src(c, self.note(t))

    def note(self, t):
        return SRC + ', Fig. 6 · the maps are stand-ins'

    def sheet(self, c, t):
        x, y, w, h = 4, 2, 704, 664; rrect(c, x, y, w, h, 5, fill='#fdf7e6'); rrect(c, x, y, w, h, 5, stroke=INK, sw=4)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h)); self.page(c, t); c.restore()


class RedrawHook(VFlip):
    dur = END.get('RedrawHook', 9)
    J = AT('RedrawHook', 0, 'One jumps'); T = AT('RedrawHook', 1); P = AT('RedrawHook', 1, 'Think of'); F = AT('RedrawHook', 2); V = AT('RedrawHook', 2, '99 out')
    turns = (F - .3,)
    cues = [(.5, 'pop'), (J, 'impact_soft'), (P, 'count'), (F - .3, 'whoosh_soft'), (V, 'chime')]

    def page(self, c, t):
        if t < self.turns[0]:
            k = clamp(.35 + ramp(t, 0, .4)); j = max(.25, ramp(t, self.J - .1, .3))
            for y, who, a, sc in ((30, 'GCstd', k, .56), (350, 'Aurora', j, .52)):
                ai(c, who, 118, y + 262, sc, t, a, (.7, 0)); s = int(t * 5) % 16 + 1 if who == 'GCstd' else int(t * 6) % 48 + 1
                edited(c, 235, y + 20, 440, t, s, a) if who == 'GCstd' else redrawn(c, 235, y + 20, 440, t, s, a, 915); text(c, f'page {s}', 675, y + 268, 38, 700, 'ink', a * ramp(t, self.P, .4), 'right', kind='hand'); scrawl(c, 'smooth' if who == 'GCstd' else 'jumpy', 235, y + 270, 50, 'f' if who == 'GCstd' else 'v', a)
        else:
            u = ramp(t, self.F, 2.6, e_lin); s = max(1, int(16 * u)); ai(c, 'GCstd', 110, 265, .55, t, 1, (.7, 0)); edited(c, 230, 28, 450, t, s); text(c, f'page {s} of 16', 455, 285, 40, 700, 'ink', 1, 'center', kind='hand')
            text(c, 'compared with the page before', 390, 345, 31, 600, 'ink', 1, 'center'); columns(c, 90, 380, 380, 225, beside('GCstd'), t, (s - 1) / 15, 1, '#2f7a68', first=2, ticks=(2, 9, 16)); big_score(c, 99, 590, 550, 150, 'f', ramp(t, self.V - .1, .4)); text(c, 'most score', 590, 412, 28, 600, 'ink', ramp(t, self.V - .1, .4), 'center')


class RedrawJump(VFlip):
    dur = END.get('RedrawJump', 20)
    S = AT('RedrawJump', 1); J = AT('RedrawJump', 1, 'The next page'); V = AT('RedrawJump', 1, 'scores 22'); L = AT('RedrawJump', 1, "there's one"); W = AT('RedrawJump', 2); H = AT('RedrawJump', 3, 'shrinks'); U = AT('RedrawJump', 3, 'it blows'); N = AT('RedrawJump', 4); A = AT('RedrawJump', 4, 'The second'); Z = AT('RedrawJump', 5)
    turns = (J - .1, W - .2, H + .3, U + .4, N - .2)
    cues = [(J, 'impact_soft'), (L, 'impact_soft'), (H + .3, 'whoosh_soft'), (U + .4, 'whoosh_soft'), (N - .2, 'whoosh_soft'), (Z, 'chime')]

    def page(self, c, t):
        J_ = [7, 17, 33, 43]
        if t < self.turns[1]:
            s = int(1 + 5 * ramp(t, .4, self.J - .8, e_lin)) if t < self.turns[0] else int(7 + 10 * ramp(t, self.V + 1.0, max(.5, self.L - self.V - .9), e_lin))
            ai(c, 'Aurora', 110, 265, .52, t, 1, (.7, 0)); redrawn(c, 230, 28, 450, t, s); text(c, f'page {s} of 48', 455, 285, 40, 700, 'ink', 1, 'center', kind='hand')
            text(c, 'compared with the page before', 390, 345, 31, 600, 'ink', 1, 'center'); columns(c, 90, 380, 590, 225, beside('Aurora'), t, (s - 1) / 48, 1, DARK['Aurora'], first=2, ticks=(2, 7, 17, 33, 43), hot=J_, nums=[p for p in J_ if p <= s], size=50)
        elif t < self.turns[4]:
            st = 0 if t < self.turns[2] else 1 if t < self.turns[3] else 2; f = (6, 17, 48)[st]; redrawn(c, 60, 40, 590, t, f)
            scrawl(c, ('nothing in the weather', 'smaller map, bigger squares', 'blown up again')[st], 356, 375, 56, ('muted', 'v', 'f')[st], 1, 'center')
            sh = stairs(c, 60, 475, 590, t, 1, 1, names=False, drop=62); i = (0, 2, 4)[st]; x0, x1, y = sh[i]; ring(c, (x0 + x1) / 2, y - 24, (x1 - x0) / 2 + 20, t, ry=44, w=7, colour='c', seed=12)
        else:
            z = ramp(t, self.Z, .5)
            for x, who, k, s_, lab in ((185, 'GCstd', 1, .86, 'edits'), (525, 'Aurora', ramp(t, self.A - .1, .4), .8, 'redraws')):
                ai(c, who, x, 400, s_, t, k, (0, -.4), 1); text(c, 'GraphCast' if who == 'GCstd' else 'Aurora', x, 462, 46, 700, 'ink', k, 'center'); scrawl(c, lab, x, 530, 62, 'f' if who == 'GCstd' else 'v', k, 'center')
            scrawl(c, 'its last page? a surprise', 356, 625, 58, 'y', z, 'center')

    def note(self, t):
        return 'illustration' if t > self.turns[4] else SRC + (', A.1.2' if t > self.turns[1] else ', Fig. 6') + ' · the maps are stand-ins'


class CopyHook(VFlip):
    dur = END.get('CopyHook', 9)
    M = AT('CopyHook', 1); B = AT('CopyHook', 2); H = AT('CopyHook', 2, 'How')
    cues = [(.5, 'count'), (M, 'drop'), (B, 'chime')]

    def page(self, c, t):
        s = 1 + 24 * ramp(t, .4, self.M + .3, e_lin) + 24 * ramp(t, self.B - .6, 1.4, e_lin); s = int(s)
        text(c, 'page 1', 178, 44, 36, 700, 'ink', 1, 'center', kind='hand'); redrawn(c, 18, 60, 320, t, 1); text(c, f'page {s} of 48' if s < 49 else 'the last page', 532, 44, 36, 700, 'ink', 1, 'center', kind='hand'); redrawn(c, 372, 60, 320, t, s, seed=915)
        text(c, 'how much it’s like page 1', 380, 280, 32, 600, 'ink', 1, 'center'); columns(c, 90, 330, 590, 270, AU[:, 0], t, s / 49, 1, DARK['Aurora'], ticks=(1, 12, 24, 36, 49), hot=(49,), hotc='#b3541e', nums=(49,), size=56)
        big(c, 'How?', 380, 480, 110, 'y', ramp(t, self.H - .1, .3), 'center')


class CopyKept(VFlip):
    dur = END.get('CopyKept', 20)
    K = AT('CopyKept', 1); E = AT('CopyKept', 2); H = AT('CopyKept', 2, 'So half'); O = AT('CopyKept', 3); W = AT('CopyKept', 3, 'and gets'); L = AT('CopyKept', 3, 'And its last'); B = AT('CopyKept', 4)
    turns = (O - .3, B - .2)
    cues = [(K, 'pop'), (E, 'draw'), (H, 'chime'), (O - .3, 'whoosh_soft'), (W, 'count'), (L + 1, 'drop'), (B - .2, 'whoosh_soft')]

    def page(self, c, t):
        if t < self.turns[0]:
            sh = stairs(c, 40, 300, 630, t, 1, 1, names=False, drop=95); x1, y1 = sh[0][1] - 8, sh[0][2]; x2 = sh[4][1] - 4; k = ramp(t, .6, .5) * (1 - ramp(t, self.K, .4)); scrawl(c, 'fine detail can get lost', 356, 580, 56, 'c', k, 'center')
            q = ramp(t, self.K - .1, .5); u = ramp(t, self.E - .1, 1.6, e_io); h = ramp(t, self.H - .2, .5); ring(c, x1 - 6, y1 - 25, 30, t, w=7, colour='y', a=q, seed=9)
            pts = np.array([(lerp(x1, x2, v), y1 - 58 - 80 * math.sin(math.pi * v) ** .8) for v in np.linspace(0, 1, 40)]); ink(c, pts, t, 8, RUST, 1 if u > 0 else 0, 10, prog=u); p = end_point(pts, u)
            with layer(c, q * (1 - h)):
                flat(c, clamp(p[0] - 90, 20, 510), max(82, p[1] - 118), 180, t, ramp='B', rim=4)
            text(c, 'a copy of page 6', 360, 64, 44, 700, 'y', q * (1 - h), 'center')
            if h > 0:
                redrawn(c, 484, 428, 206, t, 49, h); text(c, 'the last page:', 580, 574, 28, 700, 'y', h, 'center'); text(c, 'half is the copy', 580, 610, 28, 700, 'y', h, 'center')
        elif t < self.turns[1]:
            ai(c, 'Arches', 120, 270, .66, t, 1, (.7, 0)); text(c, 'ArchesWeather', 260, 80, 40, 700, 'ink'); text(c, '32 pages', 260, 124, 32, 500, 'muted')
            X, Y = 40, 385; g = 18; u = (630 - 2 * g) / 32; w = ramp(t, self.W, 1.0); S = ((X, 4, 0), (X + 4 * u + g, 24, 1), (X + 28 * u + 2 * g, 4, 0))
            for i, (x, n, l) in enumerate(S):
                y = Y + 85 * l; ink(c, [(x, y), (x + n * u, y)], t, 8, DARK['Arches'], 1, 20 + i)
                for j in range(n):
                    box(c, x + u * j + 1.5, y - 44, u - 3, 38, t, w=2.4, fill='#d9683c' if i == 2 and w * 4 > j else RAMPS['terra'][4], seed=30 + j, amp=.5)
            x1, x2 = X + 4 * u - 10, S[2][0] + 8; pts = np.array([(lerp(x1, x2, v), Y - 56 - 70 * math.sin(math.pi * v) ** .8) for v in np.linspace(0, 1, 40)]); q = ramp(t, self.O + .8, 1.4, e_io); ink(c, pts, t, 8, RUST, 1 if q > 0 else 0, 10, prog=q)
            k = ramp(t, self.W, .4); scrawl(c, 'worked over', 590, 530, 46, 'c', k, 'center'); k = ramp(t, self.L + .8, .4); big_score(c, AR[-1][0], 180, 645, 140, 'c', k); text(c, 'last page', 250, 590, 34, 600, 'ink', k); text(c, 'against the first', 250, 632, 34, 600, 'ink', k)
        else:
            ai(c, 'Aurora', 190, 470, .95, t, 1, (.4, 0), 1); ai(c, 'Arches', 520, 470, .92, t, 1, (-.4, 0), 1); text(c, 'Aurora', 190, 545, 44, 700, 'ink', 1, 'center'); text(c, 'ArchesWeather', 520, 545, 44, 700, 'ink', 1, 'center')

    def note(self, t):
        return 'Beylich et al. 2026, Fig. 2 · the maps are stand-ins' if t < self.turns[0] else SRC + ', Fig. 6, A.1.3' if t < self.turns[1] else 'illustration'
