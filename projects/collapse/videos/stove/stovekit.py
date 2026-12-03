"""stovekit: drawing pieces for "Warm the Ocean. Does the AI Notice?" (collapse topic; Barnes et al., arXiv:2612.03601).

Data      pdata(): the topic's paper_figs.json; ldata(): the topic's ours_lab.json (our re-run); rdata(): data/ours_ring.json (make_ring.py); fig19(): data/fig19.json
Labels    tag(c, s, x, y, a, align) ('our…' is amber), src(c, ref, x, y, a, align), hdr(scene, c, t, num, kick, title, sub)
Pictures  ring(c, x, y, R, t, a, blur, air, ocean, poke)  the toy planet: 8 X inside, 256 y outside (our Lorenz-96 run)
          room(c, x, y, s, a, t, heat, temp, draft, look, window_a, dice)   stove, thermometer, guesser (illustration)
          globe(c, x, y, r, t, a, warm)                    the cold open's planet (illustration)
          hbar(...)                                        a horizontal bar against a 100 % line
Scenes    TitleCard, EndCard, question_cards
Colours   S1 one snapshot (paper's blue), S2 two snapshots (paper's pink), DIC dice-trained (paper's gold), lightened for the dark ground
"""
import functools, json, math, os
import numpy as np
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.timeline import Scene
from aiglainer.notes import swash, hand_arrow

HERE = os.path.dirname(os.path.abspath(__file__))
S1, S2, DIC, COLD, HOT = '#4f98ee', '#e6569f', '#e0a52a', '#3f6fc0', '#f2703a'
ILLUS = 'illustration (our analogy)'
CITE = ('Barnes, Howard, McKinnon.  Causal collapse in autoregressive AI emulators of the coupled Earth system.  '
        'arXiv:2612.03601v1.')
ARXIV = 'arxiv.org/abs/2612.03601'


@functools.lru_cache(maxsize=4)
def _json(path):
    with open(path) as f:
        return json.load(f)


def pdata(): return _json(os.path.join(HERE, '..', '..', 'data', 'paper_figs.json'))
def ldata(): return _json(os.path.join(HERE, '..', '..', 'data', 'ours_lab.json'))
def fig19(): return _json(os.path.join(HERE, 'data', 'fig19.json'))


@functools.lru_cache(maxsize=1)
def rdata():
    d = dict(_json(os.path.join(HERE, 'data', 'ours_ring.json')))
    d['X'], d['y'] = np.array(d['ring_X']), np.array(d['ring_y'])
    return d


# ---------------------------------------------------------------- labels
def tag(c, s, x, y, a=1.0, align='left', size=17):
    note(c, s, x, y, a, size, 'y' if 'our ' in s[:12] else 'muted', align)


def src(c, ref, x, y, a=1.0, align='left', size=17):
    note(c, f'data: {ref}  ·  arXiv:2612.03601', x, y, a * 0.95, size, 'muted', align)


def hdr(scene, c, t, num, kick, title, sub=None, **kw):
    header(c, t, num, kick, title, sub=sub, **kw)


# ---------------------------------------------------------------- the toy planet
def _state(t, rate=9.0):
    d = rdata(); n = len(d['X']); u = t * rate % (2 * (n - 1)); u = u if u < n - 1 else 2 * (n - 1) - u
    i = int(u); f = u - i; j = min(i + 1, n - 1)
    return d['X'][i] * (1 - f) + d['X'][j] * f, d['y'][i] * (1 - f) + d['y'][j] * f


def xcol(v): return mix(COLD, HOT, (v + 7) / 21)


def ring(c, x, y, R, t, a=1.0, blur=0.0, air=1.0, ocean=1.0, poke=0.0, ghost=0.0, pushes=0.0, rate=9.0, labels=False):
    """The toy planet centred at (x, y), outer radius about R. blur 0 = all 256 air values, 1 = averages of 4.
    poke > 0 highlights region 0 (top); ghost dims the ocean to an empty outline (a model that never sees it)."""
    if a <= 0:
        return
    X, Yf = _state(t, rate)
    Yc = np.repeat(Yf.reshape(-1, 4).mean(1), 4)
    Yv = Yf * (1 - blur) + Yc * blur
    th = lambda i, n, off=0.0: -math.pi / 2 - math.pi / 8 + 2 * math.pi * (i + off) / n    # region 0 at the top
    with layer(c, a):
        # ocean: eight wedges, colour = value
        if ocean > 0:
            for k in range(8):
                kk = clamp(ocean * 8 - k) if ocean < 1 else 1
                if kk <= 0:
                    continue
                a0, a1 = th(k, 8), th(k + 1, 8)
                pth = skia.Path(); r0, r1 = R * 0.20, R * 0.56
                deg = lambda v: v * 180 / math.pi
                pth.addArc(skia.Rect.MakeXYWH(x - r1, y - r1, 2 * r1, 2 * r1), deg(a0) + 1.6, deg(a1 - a0) - 3.2)
                e = a1 - 0.028 * 1.8
                pth.lineTo(x + r0 * math.cos(e), y + r0 * math.sin(e))
                pth.arcTo(skia.Rect.MakeXYWH(x - r0, y - r0, 2 * r0, 2 * r0), deg(a1) - 4, -(deg(a1 - a0) - 8), False)
                pth.close()
                v = X[k] + (7 * poke if k == 0 else 0)
                c.drawPath(pth, paint(xcol(v), kk * (0.9 * (1 - ghost) + 0.04)))
                if ghost > 0:
                    c.drawPath(pth, paint('muted', 0.6 * ghost, stroke=1.5))
                if k == 0 and poke > 0:
                    c.drawPath(pth, paint('ink', poke, stroke=4))
        # air: a jittery line around the planet
        if air > 0:
            r0 = R * 0.80; n = int(256 * air)
            circle(c, x, y, r0, stroke='line', sw=1.5)
            rr = r0 + R * 0.30 * np.clip(Yv, -0.75, 1.1)
            pts = []
            if blur > 0.5:
                for g in range(0, n - n % 4, 4):
                    for o in (0.0, 4.0):
                        an = th(g + o, 256); pts.append((x + rr[g] * math.cos(an), y + rr[g] * math.sin(an)))
            else:
                for i in range(n):
                    an = th(i, 256, .5); pts.append((x + rr[i] * math.cos(an), y + rr[i] * math.sin(an)))
            if air >= 1:
                pts.append(pts[0])
            if len(pts) > 2:
                draw_poly(c, pts, 'ink', 0.95, 3.2 if blur > .5 else 2.2, glow=3)
        if pushes > 0:
            for k in range(8):
                an = th(k, 8, .5); u = (t * 0.6 + k * .37) % 1
                for sg, cl in ((1, 'y'), (-1, 'g')):
                    uu = u if sg > 0 else 1 - u; r = R * (0.57 + 0.18 * uu); aa = an + sg * .09
                    circle(c, x + r * math.cos(aa), y + r * math.sin(aa), 4.5, fill=cl, a=pushes * math.sin(math.pi * u))


# ---------------------------------------------------------------- the room
def room(c, x, y, s=1.0, a=1.0, t=0.0, heat=0.5, temp=0.5, draft=0.0, look=1.0, window_a=0.0, dice=0.0, hand=0.0, body=1.0):
    """A cutaway room 1000 x 560 at (x, y), scaled by s. heat: stove 0-1; temp: thermometer 0-1; window_a shows the
    window behind the guesser and draft (0-1) blows through it; look 1 = at the thermometer, -1 = turned to the stove."""
    if a <= 0:
        return
    with layer(c, a):
        with xform(c, x, y, s):
            warm = mix('#191b2b', '#4a2c22', 0.15 + 0.75 * temp)
            rrect(c, 0, 0, 1000, 560, 22, fill=warm)
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(1000, 560), 22, 22), True)
            p = skia.Paint(AntiAlias=True)
            p.setShader(skia.GradientShader.MakeRadial((190, 380), 420, [col(HOT, 0.10 + 0.45 * heat), col(HOT, 0)]))
            c.drawRect(skia.Rect.MakeWH(1000, 560), p)
            c.drawRect(skia.Rect.MakeXYWH(0, 486, 1000, 80), paint('#2b2320', 1))
            for i in range(9):
                line(c, i * 125 + 40, 486, i * 125 - 20, 560, '#17120f', .7, 2)
            c.restore()
            rrect(c, 0, 0, 1000, 560, 22, stroke='line', sw=2.5)
            # stove
            iron = mix('#2a2b36', '#5c3630', heat * 0.8)
            c.drawRect(skia.Rect.MakeXYWH(172, 0, 36, 250), paint(mix('#23242e', iron, .5)))
            line(c, 172, 200, 208, 200, '#11121c', .8, 3)
            for lx in (112, 250):
                line(c, lx, 440, lx - (12 if lx < 190 else -12), 490, iron, 1, 13)
            rrect(c, 80, 250, 220, 200, 26, fill=iron); rrect(c, 80, 250, 220, 200, 26, stroke='#11121c', sw=3)
            rrect(c, 66, 238, 248, 24, 10, fill=mix(iron, '#8a7a70', .25))
            rrect(c, 120, 300, 140, 110, 16, fill='#120d0c')
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(120, 300, 140, 110), 16, 16), True)
            for i in range(6):
                fh = (26 + 84 * heat) * (0.75 + 0.25 * math.sin(t * (5 + i) + i * 1.7)); fx = 132 + i * 22
                q = skia.Path(); q.moveTo(fx - 15, 412); q.quadTo(fx - 12, 412 - fh * .6, fx + 2, 412 - fh)
                q.quadTo(fx + 16, 412 - fh * .5, fx + 17, 412); q.close()
                c.drawPath(q, paint(['#f2703a', '#e3a75a', '#f6c66a'][i % 3], 0.25 + 0.7 * heat))
            c.restore()
            for i in range(4):
                line(c, 135 + i * 37, 300, 135 + i * 37, 410, iron, .95, 5)
            for i in range(3):                       # heat wisps
                ph = (t * .35 + i / 3) % 1; wx = 330 + i * 26
                pts = [(wx + 9 * math.sin(u * 7 + t * 2 + i) + 50 * ph, 400 - 60 * u - 120 * ph) for u in np.linspace(0, 1, 12)]
                draw_poly(c, pts, HOT, heat * .55 * math.sin(math.pi * ph), 4)
            circle(c, 278, 428, 15, fill='#c9b9a0'); an = math.pi * (0.8 + 1.4 * heat)
            line(c, 278, 428, 278 + 12 * math.cos(an), 428 + 12 * math.sin(an), '#11121c', 1, 4)
            # thermometer
            tx, ty, th_ = 500, 70, 230
            rrect(c, tx - 40, ty - 26, 80, th_ + 92, 18, fill='#efe5d6')
            rrect(c, tx - 10, ty, 20, th_, 10, fill='#cfc3b2')
            circle(c, tx, ty + th_ + 18, 24, fill='#d8453b')
            hh = th_ * (0.10 + 0.82 * clamp(temp)); rrect(c, tx - 7, ty + th_ - hh, 14, hh + 10, 7, fill='#d8453b')
            for i in range(6):
                line(c, tx + 16, ty + 18 + i * 38, tx + 30, ty + 18 + i * 38, '#5a5148', .8, 3)
            # window behind the guesser
            if window_a > 0:
                with layer(c, window_a):
                    rrect(c, 832, 110, 130, 190, 6, fill='#1c2c4c'); rrect(c, 832, 110, 130, 190, 6, stroke='#b89a72', sw=9)
                    for i in range(9):
                        sx, sy = 842 + (i * 37) % 112, 118 + ((i * 53 + t * 40) % 172); circle(c, sx, sy, 2.6, fill='ink', a=.8)
                    g = 26 * draft
                    line(c, 837, 205 - g, 957, 205 - g, '#b89a72', 1, 8)
                    for i in range(4):
                        ph = (t * .55 + i / 4) % 1; yy = 225 + i * 26
                        pts = [(826 - 210 * ph - 80 * u, yy + 70 * ph + 9 * math.sin(u * 6 + t * 3 + i)) for u in np.linspace(0, 1, 12)]
                        draw_poly(c, pts, '#9cc4f2', draft * math.sin(math.pi * ph), 5)
            # guesser
            if body > 0:
                with layer(c, body):
                    gx, gy = 710, 372
                    rrect(c, gx - 56, gy + 66, 112, 60, 22, fill='#3b4a66')
                    line(c, gx - 46, gy + 126, gx - 46, 492, '#8a6a48', 1, 10); line(c, gx + 46, gy + 126, gx + 46, 492, '#8a6a48', 1, 10)
                    rrect(c, gx - 66, gy + 116, 132, 16, 6, fill='#a07c54')
                    line(c, gx, gy - 62, gx, gy - 88, S1, 1, 5); circle(c, gx, gy - 94, 9, fill=S1, glow=8)
                    rrect(c, gx - 76, gy - 62, 152, 124, 34, fill='panel2'); rrect(c, gx - 76, gy - 62, 152, 124, 34, stroke=S1, sw=5)
                    ex = -22; ey = -14 if look > 0 else 8
                    ey = lerp(8, -16, clamp((look + 1) / 2)); ex = lerp(-34, -20, clamp((look + 1) / 2))
                    bl = 1 - .9 * window((t * .31) % 4, 3.7, 3.85, .05, .05)
                    for o in (-26, 26):
                        rrect(c, gx + o + ex - 10, gy + ey - 13 * bl, 20, 26 * bl + 2, 9, fill=S1)
                    line(c, gx - 40, gy + 36, gx + 8, gy + 36, S1, .9, 5)
            if dice > 0:
                for i, (dx, dy) in enumerate(((380, 430), (440, 448))):
                    die(c, dx, dy, 46, int(t * 2 + i * 3) % 6 + 1, dice, (t * 2 % 1) * 40 * (1 - min(1, (t * 2 % 1) * 3)) + i * 12)
            if hand > 0:
                arrow(c, 278 + 120 * (1 - hand) + 60, 520, 296, 446, 'y', hand, 7, head=20, glow=6)


def die(c, x, y, w, n, a=1.0, rot=0.0):
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)],
         5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}[n]
    with xform(c, x, y, 1.0, rot):
        rrect(c, -w / 2, -w / 2, w, w, w * .2, fill='#efe5d6', a=a)
        for px, py in P:
            circle(c, px * w * .26, py * w * .26, w * .085, fill='#1b1c2b', a=a)


def globe(c, x, y, r, t, a=1.0, warm=0.0):
    """A round planet with moving cloud bands and a patch of ocean that can be warmed (illustration)."""
    if a <= 0:
        return
    with layer(c, a):
        c.drawCircle(x, y, r * 1.12, paint('g', .16, blur=r * .12))
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial((x - r * .3, y - r * .35), r * 1.5, [col('#3f77bd'), col('#142544')]))
        c.drawCircle(x, y, r, p)
        c.save(); cp = skia.Path(); cp.addCircle(x, y, r); c.clipPath(cp, True)
        for (lx, ly, lw, lh, sd) in ((-.75, -.35, .55, .6, 1), (.42, .12, .62, .75, 2), (-.3, .65, .5, .35, 3)):
            rng = np.random.default_rng(sd); n = 14
            pts = [(x + r * (lx + lw * .5 * (1 + .25 * rng.standard_normal() * .6) * math.cos(6.283 * i / n)),
                    y + r * (ly + lh * .5 * (1 + .25 * rng.standard_normal() * .6) * math.sin(6.283 * i / n))) for i in range(n)]
            q = skia.Path(); q.moveTo(*pts[0])
            for i in range(n):
                m = pts[(i + 1) % n]; q.quadTo(pts[i][0], pts[i][1], (pts[i][0] + m[0]) / 2, (pts[i][1] + m[1]) / 2)
            q.close(); c.drawPath(q, paint('#3f6b52', .95))
        if warm > 0:
            c.drawOval(skia.Rect.MakeXYWH(x - r * .48, y - r * .12, r * .8, r * .34), paint(HOT, warm * .9, blur=r * .06))
        for i in range(11):
            yy = y - r * .85 + i * r * .17; ph = (t * (.05 + .02 * (i % 3)) + i * .37) % 1
            for j in range(3):
                cx = x - r * 1.3 + ((ph + j / 3) % 1) * r * 2.6
                line(c, cx, yy, cx + r * (.22 + .1 * ((i + j) % 3)), yy + 6 * math.sin(i), 'ink', .38, r * .045)
        c.restore()
        c.drawCircle(x, y, r, paint('ink', .25, stroke=2))


def hbar(c, x, y, w, h, v, vmax, color, t, t0, label=None, a=1.0, fmt='{:.0f}%', size=34, dur=1.0, inside=False):
    k = ramp(t, t0, dur, e_out)
    if k <= 0 or a <= 0:
        return
    if label:
        text(c, label, x - 24, y + h * .66, 25, 500, 'ink', a * k, 'right')
    rrect(c, x, y, max(4, w * v / vmax * k), h, 6, fill=color, a=a, fa=a * .9)
    if inside:
        text(c, fmt.format(v), x + w * v / vmax * k - 16, y + h * .5 + size * .36, size, 700, 'bg0', k * a, 'right')
        return
    text(c, fmt.format(v), x + w * v / vmax * k + 16, y + h * .72, size, 700, color, a * k)


def question_cards(c, t, qs, y0=340, dy=240, h=200, size=38):
    for i, (q, ti) in enumerate(qs):
        k = ramp(t, ti, 0.9, e_expo)
        if k <= 0:
            continue
        yy = y0 + i * dy
        with layer(c, k):
            with xform(c, 0, (1 - k) * 30):
                panel(c, MX, yy, W - 2 * MX, h)
                line(c, MX + 36, yy + 1, MX + 156, yy + 1, 'y', 1, 4, cap='butt')
                text(c, f'{i + 1}', MX + 50, yy + h * 0.63, 72, 300, 'y', 1, kind='italic')
                rich(c, q, MX + 150, yy + h * 0.45, size, W - 2 * MX - 220, t, ti + 0.3, 0.03, 0.45)


class TitleCard(Scene):
    dur = 9.0
    fade_in = 0.2
    cues = [(0.0, 'impact')]

    def draw(self, c, t):
        ring(c, 1500, 500, 330, t + 3, ramp(t, 0.0, 1.2))
        tag(c, 'our run of the paper’s toy planet', 1500, 900, ramp(t, 1.5, .8), 'center')
        x0 = MX + 20
        kicker(c, 'an explainer of arXiv:2612.03601', x0, 300, ramp(t, 0.2, 0.8), 'muted', 18)
        k = ramp(t, 0.1, 1.0, e_expo)
        with layer(c, k):
            text(c, 'Warm the ocean.', x0, 430 + (1 - k) * 40, 104, 700, 'ink', 1, tracking=-0.01)
            w = text(c, 'Does the AI notice?', x0, 560 + (1 - k) * 40, 104, 400, 'y', 1, kind='italic')
            swash(c, x0 - 4, x0 + w + 6, 586, 'y', 1, ramp(t, 0.8, 0.9, e_io), w=4)
        text(c, 'from “Causal collapse in autoregressive AI emulators of the coupled Earth system”', x0, 700, 25, 500, 'muted', ramp(t, 1.6, 0.8))
        text(c, 'Elizabeth A. Barnes  ·  Lucas Howard  ·  Karen A. McKinnon', x0, 752, 28, 500, 'ink', ramp(t, 1.9, 0.8))
        kicker(c, 'boston university  ·  johns hopkins  ·  preprint, december 2026', x0, 802, ramp(t, 2.3, 0.8), 'muted', 16)
