"""Scenes for `average`. Threads: redrawn from the paper's Fig. 3 (toy atmosphere) and Fig. 16 (temperature). The two storms are our example. Iterate with
`make preview P=mundo/videos/average SCENE=X T="2 8 14"`."""
from mundokit import *
from averagelook import DUSK, MANY
look(**DUSK)
F3, F16 = CURVES['fig3'], CURVES['fig16']
XR, YR = (64, 320), (-22, 31)
XS = np.linspace(65, 318, 420)


def on(curve):
    q = np.asarray(curve); return np.interp(XS, q[:, 0], q[:, 1])


MEM = np.stack([on(q) for q in F3['dis_r6']['members']]); TRUE = on(F3['dis_r6']['truth']); SMOOTH = on(F3['dis_smooth']['line'])
AVG = MEM.mean(0)
pk = lambda v: np.stack([XS, v], 1)
STEP = F3['dis_r6']['means']
WIN = [(64, 128, STEP[0][1]), (128, 192, STEP[2][1]), (192, 256, STEP[4][1]), (256, 320, STEP[6][1])]
HR = np.linspace(0, 24, 300)
bump = lambda m, w=1.5, g=1.: g * np.exp(-((HR - m) / w) ** 2)
AM, PM = bump(8), bump(18.5)


def day(v, box, vmax=1.18):
    x, y, w, h = box; return np.stack([x + w * HR / 24, y + h * (1 - v / vmax)], 1)


def area(c, pts, y0, colour, a):
    if a <= 0:
        return
    b = skia.PathBuilder(); b.moveTo(float(pts[0][0]), y0)
    for p in pts:
        b.lineTo(float(p[0]), float(p[1]))
    b.lineTo(float(pts[-1][0]), y0); b.close()
    g = skia.GradientShader.MakeLinear([skia.Point(0, float(min(p[1] for p in pts))), skia.Point(0, y0)], [col(colour, .55 * a), col(colour, .04 * a)])
    c.drawPath(b.detach(), skia.Paint(AntiAlias=True, Shader=g))


def daybox(c, box, a, labels=True, size=26):
    x, y, w, h = box
    line(c, x, y + h, x + w, y + h, 'faint', a, 3)
    if labels:
        for hh, s in ((0, 'midnight'), (6, '6 am'), (12, 'noon'), (18, '6 pm'), (24, 'midnight')):
            text(c, s, x + w * hh / 24, y + h + 44, size, 500, 'muted', a, 'center')


def windows(c, box, a, avg=1.0, colour='y', u=1.0):
    """The kept averages as steps, with the window walls."""
    x, y, w, h = box; fx = lambda q: x + w * (q - XR[0]) / (XR[1] - XR[0]); fy = lambda v: y + h * (1 - (v - YR[0]) / (YR[1] - YR[0]))
    for i, (p, q, v) in enumerate(WIN):
        if i:
            line(c, fx(p), y, fx(p), y + h, 'faint', .6 * a, 2, dash=[6, 10])
        k = ramp(u * 4 - i, 0, 1) if u < 1 else 1
        if avg * k > 0:
            line(c, fx(p) + 10, fy(v), lerp(fx(p) + 10, fx(q) - 10, k), fy(v), colour, a * avg, 7)


class ColdOpen(Scene):
    dur = 28.5
    fade_in = .9
    cues = [(0.3, 'whoosh_soft'), (2.6, 'pop'), (4.8, 'pop'), (13.4, 'blip'), (21.2, 'whoosh'), (25.0, 'impact_soft')]

    def draw(self, c, t):
        B = (200, 260, 1520, 560); k = ramp(t, .2, .9); daybox(c, B, k)
        y0 = B[1] + B[3]; m = ramp(t, 20.8, 2.4, e_io); pick = ramp(t, 12.2, .9, e_io) * (1 - ramp(t, 19.8, .8, e_io))
        for j, (v, cc, tt, s, hh) in enumerate(((AM, MANY[0], 2.4, 'maybe in the morning', 8), (PM, MANY[2], 4.6, 'maybe in the evening', 18.5))):
            a = k * ramp(t, tt, .8) * (1 - .78 * m) * (1 - (.75 * pick if j else 0)); g = e_back(ramp(t, tt, 1.0, e_lin))
            pts = day(v * g, B); area(c, pts, y0, cc, a); thread(c, pts, cc, a, 5, 1, .7)
            text(c, s, B[0] + B[2] * hh / 24, B[1] - 26, 40, 600, cc, a * (1 - ramp(t, 12.0, .6)), 'center')
            text(c, '50%', B[0] + B[2] * hh / 24, y0 - 60, 48, 700, 'ink', k * ramp(t, 6.8 + .3 * j, .7) * (1 - ramp(t, 11.6, .6)), 'center', kind='mono')
        if pick > 0:
            x1, x2 = (B[0] + B[2] * h / 24 for h in (8, 18.5))
            big(c, 'your guess', x1, B[1] - 26, 44, MANY[0], pick, 'center'); big(c, 'the real one', x2, B[1] - 26, 44, MANY[2], pick * ramp(t, 14.0, .6), 'center')
            thread(c, day(PM, B), MANY[2], pick * ramp(t, 14.0, .7), 5)
            for x, tt, s in ((x1, 15.4, 'wrong: wasn’t there'), (x2, 17.4, 'wrong: missed it')):
                q = pick * ramp(t, tt, .5); r = 34
                line(c, x - r, 560 - r, x + r, 560 + r, 'c', q, 11); line(c, x + r, 560 - r, x - r, 560 + r, 'c', q, 11); rrect(c, x - text_width(s, 34, 600) / 2 - 18, 628, text_width(s, 34, 600) + 36, 54, 14, fill='ground', fa=.85 * q); text(c, s, x, 665, 34, 600, 'c', q, 'center')
        if m > 0:
            v = .5 * (AM + PM) * m; pts = day(v, B); area(c, pts, y0, 'y', m); thread(c, pts, 'y', m, 8, 1, 1)
            big(c, 'the safest guess', 960, 200, 62, 'y', window(t, 21.8, 24.6), 'center'); big(c, 'the one day that didn’t happen', 960, 200, 62, 'y', ramp(t, 25.0, .8), 'center')
        tag(c, ILLUS, MX, 1014, k)


class Title(TitleCard):
    LINE1, LINE2, SIZE = 'The average day', 'that never happened', 92

    def art(self, c, t):
        B = (960, 200, 900, 640); k = ramp(t, .1, .8)
        fade = ramp(t, 4.6, 2.2, e_io)
        for i, q in enumerate(MEM):
            thread(c, thread_pts(pk(lerp(q, AVG, .0)), B, XR, YR), MANY[i % 8], k * (.8 - .6 * fade), 2.6, ramp(t, .2 + .08 * i, 2.8, e_io), .6)
        thread(c, thread_pts(pk(AVG), B, XR, YR), 'y', k * fade, 8, 1, 1)
        tag(c, 'sixteen of the AI’s versions, and their average (from Fig. 3)', 1410, 930, ramp(t, 1.5, .8), 'center', 16)


class Graded(Scene):
    """A guess slides; its penalty is a square on each miss."""
    dur = 21.5
    chapter = 0
    cues = [(0.2, 'whoosh'), (8.2, 'draw'), (15.2, 'impact_soft')]

    def draw(self, c, t):
        header(c, t, '01', 'the trap', 'Graded on *how far off* you are')
        a = 1 - ramp(t, 14.2, .7)
        if a > 0:
            k = a * ramp(t, .6, .8); B_ = (120, 330, 1040, 480); y0 = 810
            m = .5 + .5 * math.cos(1.05 * (t - 1.6)) if t < 8.6 else lerp(.5 + .5 * math.cos(1.05 * 7.0), .5, ramp(t, 8.6, 2.0, e_io))      # share of the guess put in the morning
            daybox(c, B_, k, size=24)
            for v, cc in ((AM, MANY[0]), (PM, MANY[2])):
                pts = day(v, B_); area(c, pts, y0, cc, .3 * k); thread(c, pts, cc, .45 * k, 3)
            pts = day(m * AM + (1 - m) * PM, B_); q = k * ramp(t, 1.2, .7); area(c, pts, y0, 'y', q); thread(c, pts, 'y', q, 8, 1, 1)
            big(c, 'your guess', 660, 640, 46, 'y', q, 'center')
            for r_, (lab, miss, cc, tt) in enumerate((('if it was morning', 1 - m, MANY[0], 2.2), ('if it was evening', m, MANY[2], 2.6))):
                y = 400 + r_ * 130; kk = a * ramp(t, tt, .6)
                text(c, lab, 1240, y, 34, 600, cc, kk); rrect(c, 1240, y + 18, 560, 44, 12, fill='panel', stroke='line', sw=2, a=kk); rrect(c, 1240, y + 18, max(1, 560 * miss ** 2), 44, 12, fill=cc, a=kk)
            tot = m ** 2 + (1 - m) ** 2; kk = a * ramp(t, 3.2, .7)
            text(c, 'average penalty', 1240, 700, 38, 600, 'ink', kk); text(c, f'{100 * tot:3.0f}', 1800, 705, 72, 700, 'f' if tot < .505 else 'c', kk, 'right', kind='mono')
            text(c, 'miss by twice as much, pay four times', 960, 950, 38, 500, 'muted', a * window(t, 3.6, 8.4), 'center'); text(c, 'half at each time wins', 960, 950, 44, 600, 'y', a * ramp(t, 10.6, .7), 'center')
        b = ramp(t, 14.6, .8)
        if b > 0:
            B_ = (240, 330, 1440, 480); daybox(c, B_, b)
            r = np.random.default_rng(3); mem = [bump(r.uniform(3, 21), r.uniform(.9, 1.8), r.uniform(.7, 1.1)) for _ in range(14)]
            for i, v in enumerate(mem):
                thread(c, day(v, B_), MANY[i % 8], b * .38, 2.5, ramp(t, 14.8 + .05 * i, 1.0), .5)
            av = np.mean(mem, 0); pts = day(av, B_); q = b * ramp(t, 16.2, 1.2); area(c, pts, 810, 'y', q); thread(c, pts, 'y', q, 8, 1, 1)
            big(c, 'safe, smooth, and like no day at all', 960, 930, 50, 'y', ramp(t, 16.8, .8), 'center')
        tag(c, ILLUS, MX, 1014, ramp(t, 1, 1))


class Record(Scene):
    dur = 27.5
    chapter = 0
    cues = [(0.2, 'whoosh'), (3.4, 'draw'), (10.2, 'whoosh_soft'), (19.0, 'draw')]
    B = (160, 300, 1600, 620)

    def draw(self, c, t):
        header(c, t, '01', 'the trap', 'Only the *averages* kept')
        B = self.B; tr = 1 - .999 * ramp(t, 11.2, 1.6, e_io); bk = .28 * ramp(t, 22.4, .8)
        windows(c, B, ramp(t, 9.8, .8), 1, u=ramp(t, 10.4, 3.2, e_lin))
        P = thread_pts(pk(TRUE), B, XR, YR)
        thread(c, P, 'ink', max(tr, bk), 6, ramp(t, 2.6, 6.0, e_io), .8)
        S = thread_pts(pk(SMOOTH), B, XR, YR); thread(c, S, 'f', 1, 6, ramp(t, 18.8, 3.0, e_io), .8)
        text(c, 'a toy world’s weather', 1760, 262, 36, 600, 'ink', window(t, 3.0, 10.6), 'right')
        text(c, 'what was kept', 1760, 262, 36, 600, 'y', window(t, 13.4, 18.4), 'right'); text(c, 'a smooth try', 1760, 262, 36, 600, 'f', ramp(t, 19.2, .7), 'right')
        d = np.abs(TRUE - SMOOTH); kk = ramp(t, 23.4, .7)
        for i0 in self.peaks(d):
            x, y = P[i0]; circle(c, float(x), float(y), 40 + 4 * math.sin(4 * t), stroke='c', sw=4, a=kk)
        tag(c, 'redrawn from the paper (Fig. 3a)', MX, 1014, ramp(t, 1.5, 1))

    @staticmethod
    def peaks(d, n=3):
        d = d.copy(); out = []
        for _ in range(n):
            i = int(d.argmax()); out.append(i); d[max(0, i - 60):i + 60] = 0
        return out


SURVIVES = 17.1      # when the words say so


class Calm(Scene):
    """Two lines melt into their middle; then the loss of height is measured."""
    dur = 24.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (11.4, 'draw'), (14.2, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '02', 'too calm', 'This isn’t *bad luck*', out=10.4)
        a = 1 - ramp(t, 10.6, .7)
        if a > 0:
            # possible lines, their average, and the spread between them: that spread is what the average loses
            B = (160, 300, 1600, 600); k = a * ramp(t, .4, .8); fade = ramp(t, 3.2, 1.2, e_io); sd = MEM.std(0); g = ramp(t, 6.0, 1.6, e_io)
            for i_, q in enumerate(MEM):
                thread(c, thread_pts(pk(q), B, XR, YR), MANY[i_ % 8], k * (.85 - .6 * fade), 3, ramp(t, .5 + .05 * i_, 1.6, e_io), .5)
            if g > 0:
                up, lo = thread_pts(pk(AVG + 1.6 * sd * g), B, XR, YR), thread_pts(pk(AVG - 1.6 * sd * g), B, XR, YR)
                c.drawPath(_P(np.concatenate([up, lo[::-1]])), paint('c', .30 * k))
            thread(c, thread_pts(pk(AVG), B, XR, YR), 'y', k * fade, 8, 1, .9)
            big(c, 'their average: too calm', 1760, 262, 46, 'y', a * window(t, 3.6, 6.0), 'right'); big(c, 'what the record left open, and the average lost', 960, 945, 46, 'c', a * ramp(t, 6.4, .8), 'center')
            tag(c, 'the AI’s versions (Fig. 3a); average and spread: our calculation; the result: Eq. 7', MX, 1014, a, size=16)
        b = ramp(t, 11.0, .8)
        if b > 0:
            B = (160, 220, 1600, 660); m = ramp(t, 14.0, 4.0, e_io)
            i, j = self.pair(); mid = (MEM[i] + MEM[j]) / 2
            windows(c, B, b, 0)
            for v, cc in ((MEM[i], MANY[0]), (MEM[j], MANY[2])):
                thread(c, thread_pts(pk(v), B, XR, YR), cc, b * (.3 + .7 * (1 - m)), 5, ramp(t, 11.2, 2.0, e_io), .7)
                if m > 0:
                    thread(c, thread_pts(pk(lerp(v, mid, m)), B, XR, YR), 'y', b * m, 7, 1, .7)
            v, n = max(((MEM[k], int(MEM[k].argmin())) for k in (i, j)), key=lambda z: abs(z[0][z[1]] - mid[z[1]]))      # the deepest dip that the middle misses
            q = ramp(t, 20.6, .8); x, y = map(float, thread_pts(pk(v), B, XR, YR)[n]); circle(c, x, y, 52, stroke='c', sw=5, a=q); big(c, 'washed away', x - 75, y + 16, 48, 'c', q, 'right')
            nb = int(np.argmax(mid - 4 * np.abs(MEM[i] - MEM[j]))); qb = ramp(t, SURVIVES, .8); xb, yb = map(float, thread_pts(pk(mid), B, XR, YR)[nb]); circle(c, xb, yb, 52, stroke='f', sw=5, a=qb); big(c, 'survives', xb, yb - 72, 48, 'f', qb, 'center')
            tag(c, 'two of the AI’s versions (Fig. 3a); their average is our calculation', MX, 1014, b)

    @staticmethod
    @functools.lru_cache(maxsize=1)
    def pair():
        D = [(np.abs(MEM[i] - MEM[j]).mean(), i, j) for i in range(16) for j in range(i)]
        return max(D)[1:]


class Many(Scene):
    dur = 31.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (8.6, 'draw'), (11.4, 'draw'), (14.6, 'whoosh'), (23.4, 'pop')]

    def draw(self, c, t):
        header(c, t, '03', 'many answers', 'Roll the dice. *Roll again.*', out=22.4)
        B = (160, 300, 1600, 620)
        windows(c, B, ramp(t, .6, .8), ramp(t, .6, .8) * lerp(1, .45, ramp(t, 22.8, 1)))
        n1 = [(0, 8.6), (5, 11.4)] + [(i, 14.5 + .16 * j) for j, i in enumerate([1, 2, 3, 4] + list(range(6, 16)))]
        for i, tt in n1:
            k = ramp(t, tt, 2.0, e_io)
            foc = 1 if t > 14.4 else (1 if (i == 0) == (t < 11.4) else .5)
            thread(c, thread_pts(pk(MEM[i]), B, XR, YR), MANY[i % 8], foc * (.95 if t < 14.4 else .8), 5 if t < 14.4 else 3, k, .6)
        thread(c, thread_pts(pk(TRUE), B, XR, YR), 'ink', window(t, 17.0, 22.6), 6, 1, .9); text(c, 'the real thing', 1760, 262, 36, 600, 'ink', window(t, 17.0, 22.4), 'right')
        for tt in (8.0, 10.9):
            q = window(t, tt, tt + 2.6, .3, .5)
            if q > 0:
                with xform(c, 1700, 215, 1, 220 * (1 - ramp(t, tt, 1.1, e_out)), 0, 0):
                    rrect(c, -52, -52, 104, 104, 20, fill='ink', fa=q)
                    for dx, dy in (((-24, -24), (24, 24), (0, 0)) if tt < 9 else ((-24, -24), (24, 24), (24, -24), (-24, 24))):
                        circle(c, dx, dy, 9, fill='#1a1230', a=q)
        for j, s in enumerate(('1  land close to the truth', '2  don’t always say the same thing')):
            q = window(t, 2.4 + 1.7 * j, 8.0, .7, .5)
            rrect(c, 420, 420 + 150 * j, 1080, 112, 24, fill='panel', fa=.95 * q, stroke='y', sw=3, a=q); text(c, s, 470, 494 + 150 * j, 50, 600, 'ink', q)
        sd = nd.gaussian_filter1d(MEM.std(0), 6); P = thread_pts(pk(AVG), B, XR, YR); q = ramp(t, 23.2, .8)
        if q > 0:
            lo, hi = int(sd[30:-30].argmin()) + 30, int(sd[30:-30].argmax()) + 30
            for n, s, cc, tt, dy in ((lo, 'sure', 'f', 23.2, 0), (hi, 'doesn’t know', 'c', 26.2, 0)):
                k = ramp(t, tt, .8); x, y = map(float, P[n]); rr = 40 + float(sd[n]) / (YR[1] - YR[0]) * B[3] * 2.2
                c.drawOval(skia.Rect.MakeXYWH(x - 60, y - rr, 120, 2 * rr), paint(cc, k, stroke=5)); yy = y + rr + 56; ww = text_width(s, 52, 400, 'italic'); rrect(c, x - ww / 2 - 16, yy - 46, ww + 32, 64, 14, fill='ground', fa=.85 * k); big(c, s, x, yy, 52, cc, k, 'center')
        tag(c, 'sixteen versions, redrawn from the paper (Fig. 3a); gold: the averages kept', MX, 1014, ramp(t, 1, 1))


class Ocean(Scene):
    dur = 31.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (7.6, 'draw'), (13.3, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '03', 'many answers', 'Does it just *add drama?*')
        for j, (p, s, tt) in enumerate((('continental', 'inland', 6.4), ('maritime', 'out over the ocean', 13.1))):
            B = (200 + j * 830, 360, 700, 430); k = ramp(t, tt if j else .8, .9)
            rrect(c, B[0] - 40, B[1] - 20, B[2] + 80, B[3] + 40, 22, fill='panel', fa=.6 * k, stroke='line', sw=2, a=k)
            f = lambda q: np.stack([B[0] + B[2] * np.array(q)[:, 0] / 23, B[1] + B[3] * (.5 - np.array(q)[:, 1] / 10.5)], 1)
            y0 = B[1] + B[3] / 2; line(c, B[0], y0, B[0] + B[2], y0, 'faint', k, 2, dash=[8, 8])
            E, M = f(F16[p]['era5']), f(F16[p]['r4'])
            kk = ramp(t, tt + .4, 4.2, e_io)
            area(c, np.array([q for i, q in enumerate(M) if i <= kk * 23] or [M[0]]), y0, 'y', .5 * k * (1 if kk > .04 else 0))
            thread(c, E, 'ink', k, 10, kk if j else ramp(t, 2.0, 3.6, e_io), 0); thread(c, M, 'y', k, 5, kk, .8)
            text(c, s, B[0] + B[2] / 2, 905, 46, 600, 'ink', k, 'center')
            for hh, lab in ((0, 'midnight'), (6, '6 am'), (12, 'noon'), (18, '6 pm')):
                text(c, lab, B[0] + B[2] * hh / 23, B[1] + B[3] + 8, 28, 500, 'muted', k, 'center')
        text(c, 'about 8 degrees', 550, 350 - 12, 0.1, 600, 'ink', 0)
        big(c, 'nearly flat, and so is the truth', 1380, 480, 42, 'y', ramp(t, 22.6, .8), 'center'); text(c, 'both on the same scale', 960, 965, 32, 500, 'ink', .85 * ramp(t, 17.5, .8), 'center')
        x = 1290; kl = ramp(t, 2.0, .8)
        line(c, x, 215, x + 60, 215, 'ink', kl, 10); text(c, 'the record', x + 76, 227, 36, 600, 'ink', kl); line(c, x + 290, 215, x + 350, 215, 'y', kl, 5); text(c, 'this AI', x + 366, 227, 36, 600, 'y', kl)
        tag(c, 'air temperature against the day’s average, mean of the test days, same scale: Fig. 16', MX, 1014, ramp(t, 1, 1))


class Nervous(Scene):
    dur = 27.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (4.8, 'draw'), (12.6, 'whoosh_soft'), (16.2, 'draw')]

    def draw(self, c, t):
        header(c, t, '03', 'many answers', 'Or too *jumpy*', out=99)
        z = ramp(t, 12.0, 2.2, e_io)
        xr = (lerp(64, 136, z), lerp(320, 188, z))
        fm, r1 = F3['int_fm'], F3['int_r1']
        tr = on(fm['truth']); m = (XS > 136) & (XS < 188); hi = max(max(b for a, b in q if 136 < a < 188) for q in fm['members'][:5]); yr = (lerp(YR[0], tr[m].min() - 4, z), lerp(YR[1], max(tr[m].max(), hi) + 2.5, z))
        for j, (d, s, cc, tt) in enumerate(((fm, 'a rival AI', 'c', 4.6), (r1, 'the Paris AI', 'f', 15.8))):
            B = (520, 290 + j * 350, 1260, 300); k = ramp(t, (.8, 15.2)[j], .8)
            rrect(c, B[0] - 16, B[1] - 12, B[2] + 32, B[3] + 24, 18, fill='panel', fa=.5 * k, stroke='line', sw=2, a=k)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(B[0] - 14, B[1] - 10, B[2] + 28, B[3] + 20))
            for i, q in enumerate(d['members'][:5]):
                thread(c, thread_pts(q, B, xr, yr), cc, k * (.85 if i == 0 else .28), lerp(2.2, 4, z), ramp(t, tt + .1 * i, 2.6, e_io) if t < tt + 4 else 1, .5 if i == 0 else 0)
            for xx in (64, 128, 192, 256, 320):
                v = float(np.interp(xx, *np.array(d['truth']).T)); p = thread_pts([(xx, v)], B, xr, yr)[0]
                circle(c, float(p[0]), float(p[1]), 13, fill='y', a=k)
            c.restore()
            text(c, s, 120, B[1] + 140, 46, 600, cc, k); big(c, ('it shivers', 'steady as the truth')[j], 120, B[1] + 198, 40, 'ink', ramp(t, (13.2, 18.6)[j], .7))
        kl = ramp(t, 3.0, .7) * (1 - z); text(c, 'moments that were kept', 1780, 226, 30, 600, 'y', kl, 'right'); circle(c, 1400, 216, 13, fill='y', a=kl); big(c, 'the toy world again', 620, 226, 44, 'ink', window(t, 1.6, 11.8))
        tag(c, 'redrawn from the paper (Fig. 3b); jumpiness score, 1 is ideal: rival 1.74, this AI 1.00 (Table 2)', MX, 1030, ramp(t, 1, 1), size=16)


class Honest(Scene):
    """Two fans against the width their mistakes ask for."""
    dur = 28.5
    chapter = 3
    cues = [(0.2, 'whoosh'), (9.4, 'whoosh_soft'), (14.6, 'draw'), (18.6, 'draw')]

    def fan(self, c, x, y, L, w, colour, a, t, n=15):
        for i in range(n):
            q = (i / (n - 1) - .5) * 2; s = np.linspace(0, 1, 40)
            thread(c, np.stack([x + L * s, y + q * w * s ** 1.3 + 5 * np.sin(6 * s + i + 1.4 * t) * s], 1), colour if isinstance(colour, str) else colour[i % 8], a * .8, 3, 1, .5)

    def draw(self, c, t):
        header(c, t, '04', 'honest?', 'Is the fan *wide enough?*')
        a = 1 - ramp(t, 8.8, .7)
        if a > 0:
            w = 95; self.fan(c, 400, 590, 1050, w * ramp(t, .6, 1.6, e_io), MANY, a * ramp(t, .4, .8), t)
            r = np.random.default_rng(5)
            for i in range(7):
                k = ramp(t, 3.4 + .55 * i, .5, e_back); y = 590 + (-190, 60, 170, -40, -165, 215, 20)[i]; inn = abs(y - 590) < w
                if k > 0:
                    glow(c, 1470 + 12 * (i % 3), y, 44 * clamp(k), LOOK['warm'] if inn else '#ff7f9e', a); circle(c, 1470 + 12 * (i % 3), y, 15 * k, fill='y' if inn else 'c', a=a)
            text(c, 'the truth, day after day', 1530, 595, 1, 600, 'ink', 0); big(c, 'the truth keeps landing outside', 960, 930, 50, 'c', a * ramp(t, 6.2, .8), 'center')
            tag(c, ILLUS, MX, 1014, a)
        b = ramp(t, 9.2, .8)
        if b > 0:
            H_ = 165
            for j, (s, v, lab, cc, tt) in enumerate((('this AI', .79, 'about 80%', MANY, 14.0), ('the rivals', .5, 'about half', 'c', 18.2))):
                y = 465 + j * 345; k = b * ramp(t, tt - 3.4 if j == 0 else tt - .6, .8); g = ramp(t, tt, 1.8, e_io)
                s_ = np.linspace(0, 1, 40); P = [(560 + 760 * q, y - H_ * q ** 1.3) for q in s_] + [(560 + 760 * q, y + H_ * q ** 1.3) for q in s_[::-1]]
                c.drawPath(_P(P), paint('ink', .07 * k)); draw_poly(c, P[:40], 'muted', k, 3, 1, [12, 10]); draw_poly(c, P[40:], 'muted', k, 3, 1, [12, 10])
                self.fan(c, 560, y, 760, H_ * v * g, cc, k, t, 13)
                text(c, s, 120, y + 14, 48, 600, 'y' if j == 0 else 'ink', k); text(c, lab, 1400, y + 18, 60, 700, 'y' if j == 0 else 'c', k * ramp(t, tt + 1.2, .7))
            text(c, 'dashed: as wide as the mistakes say it should be', 1800, 262, 30, 500, 'muted', b, 'right')
            tag(c, 'fans: illustration; spread against error, Table 3 (daily averages kept): 0.79, rivals 0.48 and 0.55', MX, 1030, b, size=16)


def _P(pts):
    b = skia.PathBuilder(); b.moveTo(*map(float, pts[0]))
    for p in pts[1:]:
        b.lineTo(*map(float, p))
    b.close(); return b.detach()


class Loses(Scene):
    dur = 14.0
    chapter = 3
    cues = [(0.2, 'whoosh_soft'), (5.6, 'draw')]

    def draw(self, c, t):
        header(c, t, '04', 'honest?', 'It doesn’t *always win*')
        # the ring of 36 numbers, alive; then six harder tests
        k = ramp(t, .5, .9); cx, cy = 480, 630
        n = 36; ph = t * 1.2
        val = [math.sin(3 * 2 * math.pi * i / n + ph) + .7 * math.sin(5 * 2 * math.pi * i / n - 1.3 * ph + 1) for i in range(n)]
        pts = [(cx + (190 + 48 * v) * math.cos(2 * math.pi * i / n), cy + (190 + 48 * v) * math.sin(2 * math.pi * i / n)) for i, v in enumerate(val)]
        draw_poly(c, pts + [pts[0]], MANY[0], .8 * k, 4)
        for p, v in zip(pts, val):
            glow(c, *p, 24, MANY[0] if v < 0 else MANY[2], k); circle(c, *p, 8, fill=MANY[0] if v < 0 else MANY[2], a=k)
        text(c, 'the toy world', cx, cy + 11, 30, 600, 'ink', k, 'center')
        text(c, 'six harder tests, averages kept', 940, 400, 38, 600, 'ink', ramp(t, 4.0, .7))
        for i in range(6):
            q = ramp(t, 5.4 + .45 * i, .6, e_back); x = 1000 + i * 138
            rrect(c, x - 56, 470, 112, 112, 22, fill='panel', stroke='c', sw=3.5, a=clamp(q), fa=clamp(q))
            draw_poly(c, [(x - 26, 528), (x - 6, 550), (x + 28, 502)], 'c', clamp(q), 9, clamp(q))
        big(c, 'a rival had less error in all six', 940, 690, 52, 'c', ramp(t, 8.4, .8))
        tag(c, 'the ring is our picture; scores (CRPS, flow matching): Tables 2, 14, 15', MX, 1014, k)


class Payoff(Scene):
    dur = 17.5
    chapter = 3
    cues = [(0.2, 'whoosh_soft'), (8.8, 'whoosh')]

    def draw(self, c, t):
        B = (160, 270, 1600, 640); m = ramp(t, 8.4, 2.6, e_io); k = ramp(t, .1, .8)
        for i, q in enumerate(MEM):
            thread(c, thread_pts(pk(lerp(AVG, q, m)), B, XR, YR), MANY[i % 8], k * clamp(m * 3) * .85, 3.2, 1, .7)
        thread(c, thread_pts(pk(AVG), B, XR, YR), 'y', k * (1 - m), 8, ramp(t, .2, 2.0, e_io), 1)
        big(c, 'looks safe. may never have happened.', 960, 200, 62, 'y', window(t, 4.0, 8.2), 'center'); big(c, 'many days, and where they disagree', 960, 200, 62, 'ink', ramp(t, 9.8, .9), 'center')
        tag(c, 'the AI’s versions (Fig. 3a); their average is our calculation', MX, 1014, k)


class End(EndCard):
    QUESTION = 'Where else do we average many stories, and end up with one that’s {y:true of nobody?}'

    def art(self, c, t):
        B = (160, 560, 1600, 420)
        for i, q in enumerate(MEM):
            m = .5 - .5 * math.cos(.55 * t)
            thread(c, thread_pts(pk(lerp(q, AVG, m)), B, XR, YR), MANY[i % 8], .26 * ramp(t, .3, 1) * (1 - .75 * ramp(t, 10.0, 1)), 3, 1, .5)
