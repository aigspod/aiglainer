"""rrkit: drawing pieces shared by the reroute videos and shorts (Yao et al., arXiv:2610.02252). Other pieces use it with
SOURCES = ['reroute/videos/earth'] and `from rrkit import *`. Keep signatures stable: two videos and the shorts call them.

Data      pdata(): the topic's data/paper_figs.json (extract_paper.py); fig(name): data/figs/<name>.png crops (gitignored)
Labels    tag(c, s, x, y, a, align) ('our…' in amber), src(c, ref, x, y, a, align), ILLUS
Figures   figcard(c, name, x, y, w=None, h=None, a, src=(x0, y0, x1, y1) in 0..1, label=None)
Pictures  house(c, x, y, s, a, t, outside, attic, indoor, tape, heat, think, cold)   our analogy (illustration)
          emulator(c, x, y, s, a, t, tape, heat, glow_in, labels)                   inputs -> network -> next 6 h
          rising(c, x, y, w, h, a, prog, labels)                                    two lines rising together (illustration)
          globe(c, x, y, r, t, a, warm)
          hbar(...), question_cards(c, t, qs), TitleCard (set LINE1, LINE2, SUB)
Colours   BASE (paper's blue for the original model), RR (paper's gold for ReRoute), ERA (truth / record), CO2C, SSTC
"""
import functools, json, math, os
import numpy as np
import skia
from aiglainer.core import *
from aiglainer.kit import *
from aiglainer.timeline import Scene
from aiglainer.notes import swash, hand_arrow

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.join(HERE, '..', '..')
BASE, RR, RRD, ERA, CO2C, SSTC = '#5aa6ec', '#f0c75e', '#d9a23a', '#efe5d6', '#c3a6d8', '#f07a4f'
CARD = '#f6f1e7'
ILLUS = 'illustration (our analogy)'
ARXIV = 'arXiv:2610.02252'
CITE = ('Yao, Gandhi, Duruisseaux, Bonev, Locatello, Anandkumar.  Counterfactual Predictions in Scientific Emulators '
        'Without Controlled Experiments.  arXiv:2610.02252v1.')


@functools.lru_cache(maxsize=2)
def pdata():
    with open(os.path.join(TOPIC, 'data', 'paper_figs.json')) as f:
        return json.load(f)


@functools.lru_cache(maxsize=16)
def fig(name):
    path = os.path.join(TOPIC, 'data', 'figs', name + '.png')
    if not os.path.exists(path):
        raise SystemExit(f'missing {path}: the figure crops are not in git. Put the paper (arXiv:2610.02252) at '
                         'projects/reroute/paper/paper.pdf and run .pixi/envs/default/bin/python -I projects/reroute/extract_paper.py')
    return skia.Image.open(path)


# ---------------------------------------------------------------- labels
def tag(c, s, x, y, a=1.0, align='left', size=17):
    note(c, s, x, y, a, size, 'y' if s.startswith('our ') or s.startswith('our') else 'muted', align)


def src(c, ref, x, y, a=1.0, align='left', size=17):
    note(c, f'data: {ref}  ·  {ARXIV}', x, y, a * 0.95, size, 'muted', align)


def figcard(c, name, x, y, w=None, h=None, a=1.0, src=None, label=None, pad=10, k=None):
    """A crop of one of the paper's figures on a light card, top-left (x, y), width w (or height h). Returns (w, h)."""
    im = fig(name)
    sx0, sy0, sx1, sy1 = src or (0, 0, 1, 1)
    asp = (im.height() * (sy1 - sy0)) / (im.width() * (sx1 - sx0))
    if w is None:
        w = h / asp
    h = w * asp
    if a <= 0:
        return w, h
    k = a if k is None else k
    with layer(c, a):
        with xform(c, 0, 0, 0.96 + 0.04 * k, 0, x + w / 2, y + h / 2):
            rrect(c, x - pad, y - pad, w + 2 * pad, h + 2 * pad, 10, fill=CARD)
            r = skia.Rect.MakeLTRB(sx0 * im.width(), sy0 * im.height(), sx1 * im.width(), sy1 * im.height())
            c.drawImageRect(im, r, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True))
    if label:
        note(c, f'{label}  ·  {ARXIV}', x - pad, y + h + pad + 24, a, 16, 'muted')
    return w, h


# ---------------------------------------------------------------- the house (our analogy)
def house(c, x, y, s=1.0, a=1.0, t=0.0, outside=0.5, attic=0.5, indoor=0.5, tape=0.0, heat=0.0, think=0.0, cold=0.0,
          snow=1.0):
    """A cutaway house 760 x 600 (roof included) with top-left at (x, y), scaled by s.
    outside 0 = harsh winter, 1 = mild; attic 0-1 = insulation thickness; indoor 0-1 = indoor warmth (wall colour,
    thermometer); tape 0-1 covers the thermostat's insulation reading; heat 0-1 shows heat handed straight in;
    think 0-1 shows the thermostat's thought bubble; cold 0-1 tints its imagined house blue (the wrong what-if)."""
    if a <= 0:
        return
    with layer(c, a):
        with xform(c, x, y, s):
            # sky and snow, harsher when outside is low
            sky = mix('#1a2440', '#2a3550', outside)
            rrect(c, -40, -20, 840, 640, 24, fill=sky, fa=.55)
            n = int(34 * (1 - outside) * snow) + 4
            for i in range(n):
                sx = (i * 173 + 37) % 820 - 30; sy = (i * 97 + t * (38 + i % 5 * 6)) % 600 - 10
                if 70 < sx < 690 and 170 < sy < 600:
                    continue
                circle(c, sx, sy, 2.5 + i % 3, fill='ink', a=.45)
            line(c, -40, 600, 800, 600, 'muted', .6, 3)
            # walls and interior
            wx, wy, ww, wh = 70, 250, 620, 350
            rrect(c, wx, wy, ww, wh, 10, fill='#3a2a26')
            room = mix('#26324a', '#6a3a2a', clamp(indoor))
            rrect(c, wx + 24, wy + 22, ww - 48, wh - 22, 6, fill=room)
            p = skia.Paint(AntiAlias=True)
            p.setShader(skia.GradientShader.MakeRadial((wx + ww * .55, wy + wh * .6), 380, [col(SSTC, .05 + .3 * indoor), col(SSTC, 0)]))
            c.drawRect(skia.Rect.MakeXYWH(wx + 24, wy + 22, ww - 48, wh - 22), p)
            # roof and attic
            roof = skia.Path(); roof.moveTo(wx - 50, wy + 4); roof.lineTo(wx + ww / 2, 20); roof.lineTo(wx + ww + 50, wy + 4); roof.close()
            c.drawPath(roof, paint('#2b3340'))
            att = skia.Path(); att.moveTo(wx + 22, wy - 8); att.lineTo(wx + ww / 2, 64); att.lineTo(wx + ww - 22, wy - 8); att.close()
            c.drawPath(att, paint('#1d222c'))
            nb = int(round(2 + 7 * clamp(attic)))
            bh = 18 + 46 * clamp(attic)
            for k in range(9):
                kk = clamp(attic * 9 - k + 1) if k >= nb else 1.0
                if k >= nb:
                    continue
                bx = wx + 46 + k * 62
                rrect(c, bx, wy - 6 - bh, 56, bh, 16, fill='#e3a75a', fa=.9)
                line(c, bx + 10, wy - 6 - bh / 2, bx + 46, wy - 6 - bh / 2, '#b97d3c', .9, 3)
            # thermostat
            tx, ty = wx + 150, wy + 140
            rrect(c, tx - 82, ty - 66, 164, 132, 24, fill='#efe5d6')
            circle(c, tx, ty - 6, 38, stroke='#5a5148', sw=5)
            text(c, f'{int(12 + 12 * clamp(indoor))}°', tx, ty + 6, 34, 700, '#3a3530', 1, 'center')
            text(c, 'insulation', tx, ty + 48, 17, 600, '#5a5148', 1, 'center', kind='mono')
            if tape > 0:
                with layer(c, tape):
                    with xform(c, tx, ty + 42, 1.0, -8):
                        rrect(c, -92 + 10 * (1 - tape), -18, 184 * tape, 36, 4, fill='#d8c79a', fa=.97)
                        for k in range(int(5 * tape)):
                            line(c, -76 + k * 34, -14, -66 + k * 34, 14, '#b3a173', .8, 2)
            # heat handed in
            if heat > 0:
                for k in range(3):
                    ph = (t * .5 + k / 3) % 1
                    yy = wy + 120 + k * 64
                    line(c, wx + ww - 250 + 40 * ph, yy, wx + ww - 110 + 40 * ph, yy - 8, SSTC, heat * (.4 + .6 * math.sin(math.pi * ph)), 9)
                arrow(c, wx + ww + 180, wy - 70, wx + ww - 120, wy + 140, 'y', heat, 8, head=26, prog=heat, glow=8)
            # thought bubble: the house it imagines
            if think > 0:
                with layer(c, think):
                    bx, by = wx + 300, wy - 150
                    for r_, ox, oy in ((10, -120, 120), (16, -90, 80)):
                        circle(c, bx + ox, by + oy + 40, r_, fill='panel2')
                    rrect(c, bx - 60, by - 120, 300, 200, 60, fill='panel2')
                    hc = mix('#6a3a2a', '#24406e', cold)
                    rrect(c, bx + 10, by - 60, 160, 110, 8, fill=hc)
                    tri = skia.Path(); tri.moveTo(bx - 4, by - 58); tri.lineTo(bx + 90, by - 110); tri.lineTo(bx + 184, by - 58); tri.close()
                    c.drawPath(tri, paint('#2b3340'))
                    text(c, f'{int(round(lerp(20, 9, cold)))}°', bx + 90, by + 10, 42, 700, 'ink', 1, 'center')


# ---------------------------------------------------------------- the emulator
def emulator(c, x, y, s=1.0, a=1.0, t=0.0, tape=0.0, heat=0.0, glow_in=None, labels=1.0, out=1.0):
    """Inputs on the left (the air now; sea temperature, sea ice, CO2), a network box, the air 6 hours later on the right.
    Drawn in a 1100 x 460 box with top-left (x, y), scaled by s. tape covers the CO2 input with a fixed reference;
    heat draws CO2's known heating going around the network into the output (the reroute)."""
    if a <= 0:
        return
    rows = [('the air now', 'ink'), ('sea temperature', SSTC), ('sea ice', '#9cc4f2'), ('CO₂', CO2C)]
    with layer(c, a):
        with xform(c, x, y, s):
            nx, ny, nw, nh = 470, 70, 280, 300
            for i, (lab, cl) in enumerate(rows):
                yy = 40 + i * 100
                g = 1.0 if glow_in is None else (1.0 if i in glow_in else .35)
                rrect(c, 0, yy, 300, 72, 14, fill='panel', fa=.9)
                rrect(c, 0, yy, 300, 72, 14, stroke=cl, sw=2.5, a=g)
                text(c, lab, 150, yy + 46, 28, 600, cl, labels * g, 'center')
                arrow(c, 310, yy + 36, nx - 12, ny + nh / 2 + (i - 1.5) * 50, cl if i < 3 or tape < .5 else 'muted', .8 * g, 3, head=12)
                if i == 3 and tape > 0:
                    with layer(c, tape):
                        with xform(c, 150, yy + 36, 1.0, -5):
                            rrect(c, -150 * tape, -24, 300 * tape, 48, 5, fill='#d8c79a', fa=.97)
                            text(c, 'fixed: 363 ppm', 0, 9, 24, 700, '#3a3530', ramp(tape, .6, .4), 'center', kind='mono')
            # network
            rrect(c, nx, ny, nw, nh, 26, fill='panel2', fa=.95)
            rrect(c, nx, ny, nw, nh, 26, stroke=BASE, sw=3)
            rng = np.random.default_rng(3)
            cols = [[(nx + 50 + j * 90, ny + 60 + i * 60) for i in range(4 + (j % 2))] for j in range(3)]
            for j in range(2):
                for p in cols[j]:
                    for q in cols[j + 1]:
                        line(c, p[0], p[1], q[0], q[1], 'faint', .9, 1.5)
            for j, cl_ in enumerate(cols):
                for (px, py) in cl_:
                    circle(c, px, py, 9, fill=BASE, a=.75 + .25 * math.sin(t * 2 + px * .1 + py * .07))
            text(c, 'the network', nx + nw / 2, ny + nh + 40, 24, 500, 'muted', labels, 'center', kind='mono')
            # output
            if out > 0:
                ox = 960
                arrow(c, nx + nw + 10, ny + nh / 2, ox - 14, ny + nh / 2, 'ink', out, 4, head=16)
                rrect(c, ox, ny + nh / 2 - 46, 200, 92, 16, fill='panel', fa=.9)
                rrect(c, ox, ny + nh / 2 - 46, 200, 92, 16, stroke='ink', sw=2.5, a=out)
                text(c, 'the air', ox + 100, ny + nh / 2 - 6, 27, 600, 'ink', out, 'center')
                text(c, '6 hours later', ox + 100, ny + nh / 2 + 28, 20, 500, 'muted', out, 'center', kind='mono')
            # the reroute: CO2's known heating goes around the network
            if heat > 0:
                yy = 40 + 3 * 100 + 36
                pts = [(310, yy + 26), (nx - 40, yy + 90), (nx + nw / 2, yy + 120), (nx + nw + 70, yy + 90), (900, ny + nh / 2 + 22)]
                draw_poly(c, smooth_curve(pts, 120), RR, heat, 6, prog=heat, glow=8)
                k = ramp(heat, .55, .45)
                circle(c, 908, ny + nh / 2 + 4, 26, fill='bg0', stroke=RR, sw=4, a=k)
                text(c, '+', 908, ny + nh / 2 + 16, 36, 700, RR, k, 'center')
                rrect(c, nx + 20, yy + 104, nw - 40, 64, 14, fill='panel', fa=.95 * k)
                rrect(c, nx + 20, yy + 104, nw - 40, 64, 14, stroke=RR, sw=2.5, a=k)
                text(c, 'known heating', nx + nw / 2, yy + 145, 24, 650, RR, k, 'center')


# ---------------------------------------------------------------- two curves rising together (illustration)
def rising(c, x, y, w, h, a=1.0, prog=1.0, labels=1.0, names=('CO₂', 'ocean warmth'), colors=(CO2C, SSTC), years=True):
    if a <= 0:
        return
    with layer(c, a):
        line(c, x, y + h, x + w, y + h, 'line', 1, 2)
        if years:
            for yr, u in ((1940, 0), (1980, .5), (2020, 1)):
                text(c, str(yr), x + w * u, y + h + 36, 22, 500, 'muted', labels, 'center', kind='mono')
        for k, (nm, cl) in enumerate(zip(names, colors)):
            pts = []
            for i in range(61):
                u = i / 60
                v = (u ** (1.9 if k == 0 else 1.4)) * .82 + .06 + (0 if k == 0 else .025 * math.sin(u * 23) + .018 * math.sin(u * 51))
                pts.append((x + w * u, y + h - h * v - (0 if k == 0 else -18)))
            draw_poly(c, pts, cl, 1, 5, prog=prog, glow=4)
            ex, ey = end_point(pts, prog)
            text(c, nm, ex + 16, ey + (-6 if k == 0 else 30), 26, 600, cl, labels * ramp(prog, .85, .15))


def globe(c, x, y, r, t, a=1.0, warm=0.0):
    """A round planet with drifting cloud bands (illustration)."""
    if a <= 0:
        return
    with layer(c, a):
        c.drawCircle(x, y, r * 1.12, paint('g', .16, blur=r * .12))
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial((x - r * .3, y - r * .35), r * 1.5, [col(mix('#3f77bd', '#b8603c', warm)), col('#142544')]))
        c.drawCircle(x, y, r, p)
        c.save(); cp = skia.Path(); cp.addCircle(x, y, r); c.clipPath(cp, True)
        for (lx, ly, lw, lh, sd) in ((-.75, -.35, .55, .6, 1), (.42, .12, .62, .75, 2), (-.3, .65, .5, .35, 3)):
            rng = np.random.default_rng(sd); n = 14
            pts = [(x + r * (lx + lw * .5 * (1 + .15 * rng.standard_normal()) * math.cos(6.283 * i / n)),
                    y + r * (ly + lh * .5 * (1 + .15 * rng.standard_normal()) * math.sin(6.283 * i / n))) for i in range(n)]
            q = skia.Path(); q.moveTo(*pts[0])
            for i in range(n):
                m = pts[(i + 1) % n]; q.quadTo(pts[i][0], pts[i][1], (pts[i][0] + m[0]) / 2, (pts[i][1] + m[1]) / 2)
            q.close(); c.drawPath(q, paint('#3f6b52', .95))
        for i in range(11):
            yy = y - r * .85 + i * r * .17; ph = (t * (.05 + .02 * (i % 3)) + i * .37) % 1
            for j in range(3):
                cx = x - r * 1.3 + ((ph + j / 3) % 1) * r * 2.6
                line(c, cx, yy, cx + r * (.22 + .1 * ((i + j) % 3)), yy + 6 * math.sin(i), 'ink', .38, r * .045)
        c.restore()
        c.drawCircle(x, y, r, paint('ink', .25, stroke=2))


def hbar(c, x, y, w, h, v, vmax, color, t, t0, label=None, a=1.0, fmt='{:.0f}%', size=34, dur=1.0):
    k = ramp(t, t0, dur, e_out)
    if k <= 0 or a <= 0:
        return
    if label:
        text(c, label, x - 24, y + h * .66, 25, 500, 'ink', a * k, 'right')
    rrect(c, x, y, max(4, w * v / vmax * k), h, 6, fill=color, a=a, fa=a * .9)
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
    """Subclass and set LINE1, LINE2 (amber italic) and PICTURE ('house' or 'globe')."""
    dur = 9.0
    fade_in = 0.2
    cues = [(0.0, 'impact')]
    LINE1, LINE2, PICTURE = 'What if CO₂', 'had stayed at 1940?', 'globe'

    def draw(self, c, t):
        if self.PICTURE == 'house':
            house(c, 1110, 250, .95, ramp(t, 0.0, 1.2), t, outside=.8, attic=.9, indoor=.75, tape=ramp(t, 2.0, .8), heat=ramp(t, 2.8, 1.0))
            tag(c, ILLUS, 1480, 930, ramp(t, 1.5, .8), 'center')
        else:
            globe(c, 1500, 520, 300, t + 3, ramp(t, 0.0, 1.2), .25)
            tag(c, 'illustration', 1500, 900, ramp(t, 1.5, .8), 'center')
        x0 = MX + 20
        kicker(c, 'an explainer of arXiv:2610.02252', x0, 300, ramp(t, 0.2, 0.8), 'muted', 18)
        k = ramp(t, 0.1, 1.0, e_expo)
        with layer(c, k):
            text(c, self.LINE1, x0, 430 + (1 - k) * 40, 100, 700, 'ink', 1, tracking=-0.01)
            w = text(c, self.LINE2, x0, 556 + (1 - k) * 40, 100, 400, 'y', 1, kind='italic')
            swash(c, x0 - 4, x0 + w + 6, 582, 'y', 1, ramp(t, 0.8, 0.9, e_io), w=4)
        text(c, 'from “Counterfactual Predictions in Scientific Emulators Without Controlled Experiments”', x0, 700, 25, 500, 'muted', ramp(t, 1.6, 0.8))
        text(c, 'Dingling Yao  ·  Kahaan Gandhi  ·  Valentin Duruisseaux  ·  Boris Bonev', x0, 752, 26, 500, 'ink', ramp(t, 1.9, 0.8))
        text(c, 'Francesco Locatello  ·  Anima Anandkumar', x0, 792, 26, 500, 'ink', ramp(t, 2.0, 0.8))
        kicker(c, 'ista  ·  caltech  ·  nvidia  ·  preprint, september 2026', x0, 842, ramp(t, 2.3, 0.8), 'muted', 16)
