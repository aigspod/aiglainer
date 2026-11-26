"""Scenes 1: cold open, the machine, the mesh shows through (Gu & Last, arXiv:2611.25119v1). Facts and accuracy rules:
projects/audit/AGENTS.md. Every drawing carries a label: data source, 'illustration', 'computed exactly' or ours."""
import math
import numpy as np
from auditkit import *

# ======================================================================= COLD OPEN
class ColdOpen(Scene):
    """Three numbers for Hurricane Patricia on one pressure scale: observed (NHC), ERA5 and GraphCast (our Fig. 4 read)."""
    dur = 27.0
    chapter = 0
    cues = [(0.4, 'whoosh'), (8.0, 'pop'), (14.0, 'pop'), (19.5, 'chime')]
    MARKS = [(0.6, 872, 'on record', 'National Hurricane Center best track', 'y'),
             (8.0, 988, 'ERA5', 'the record AI forecasters learn from', ERA5),
             (14.0, 1002, 'GraphCast', 'an AI forecast trained on that record', GC)]

    def draw(self, c, t):
        kicker(c, 'hurricane patricia  ·  october 2015', MX + 40, 190, ramp(t, 0.2, 0.8), 'muted', 20)
        text(c, 'How deep did it get?', MX + 40, 268, 62, 700, 'ink', ramp(t, 0.3, 0.9))
        x = 760
        f = pressure_axis(c, x, 360, 900, 860, 1015, ramp(t, 0.4, 0.8), ticks=(875, 900, 925, 950, 975, 1000))
        note(c, 'lower = stronger storm', x - 14, 930, ramp(t, 0.8, 0.8) * 0.9, 16, 'muted', 'right')
        for (ti, p, name, sub, colr) in self.MARKS:
            k = ramp(t, ti, 0.9, e_expo)
            if k <= 0:
                continue
            yy = f(p)
            dy = {872: 0, 988: 42, 1002: -44}[p]
            with layer(c, k):
                draw_poly(c, np.array([[x, yy], [x + 110, yy], [x + 150, yy + dy]]), colr, 1, 3)
                circle(c, x, yy, 9, fill=colr)
                text(c, f'{p:,}', x + 170, yy + dy + 18, 54, 700, colr, 1, kind='mono')
                text(c, name, x + 380, yy + dy - 2, 34, 600, 'ink')
                text(c, sub, x + 380, yy + dy + 32, 24, 400, 'muted', 1, kind='italic')
        k = ramp(t, 19.5, 1.0, e_expo)
        if k > 0:
            g = Globe(1680, 640, 150, -60 + 4 * (t - 19.5), 18)
            with layer(c, k):
                g.draw(c, 1)
                g.mesh(c, 3, 'pencil', 0.5, 1.0)
                text(c, '?', 1680, 680, 110, 300, 'y', 1, 'center', kind='italic')
        note(c, 'observed: NHC EP202015  ·  ERA5 and GraphCast: our reading of Fig. 4, arXiv:2611.25119',
             MX + 40, 1000, ramp(t, 14.5, 0.8) * 0.9, 16)

class Title(TitleCard):
    dur = 13.0
    QUESTIONS = [(5.0, 'Does a part of the model have to {y:mean} something to matter?'),
                 (8.5, 'Can parts that do mean something {y:fix} a known failure?')]

    def draw(self, c, t):
        k = 1 - ramp(t, 4.6, 0.6)
        if k > 0:
            with layer(c, k):
                super().draw(c, t)
        for i, (ti, q) in enumerate(self.QUESTIONS):
            kk = ramp(t, ti, 0.9, e_expo)
            if kk > 0:
                with layer(c, kk):
                    kicker(c, f'question {i + 1}', MX + 40, 380 + i * 220, 1, 'y', 20)
                    rich(c, q, MX + 40, 450 + i * 220, 48, 1300, t, ti + 0.2, 0.03, 0.5)

# ======================================================================= THE MACHINE
class GraphCast(Scene):
    """The 6 h loop (diagram) and the icosahedral mesh refined level by level (computed exactly); long multimesh edges;
    512 numbers per node (illustration bars)."""
    dur = 30.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (8.5, 'draw'), (17.0, 'pop'), (22.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '01', 'the machine', 'Inside *GraphCast*')
        # the loop
        k = ramp(t, 0.6, 0.9, e_expo)
        bx = [(MX + 20, 'the atmosphere', 'at time t'), (MX + 330, 'GraphCast', 'one step'), (MX + 640, 'the atmosphere', 'six hours later')]
        with layer(c, k):
            for i, (x, a_, b_) in enumerate(bx):
                colr = 'y' if i == 1 else 'line'
                panel(c, x, 330, 270, 120, stroke=colr)
                text(c, a_, x + 135, 384, 27, 600, 'ink', 1, 'center')
                text(c, b_, x + 135, 420, 21, 400, 'muted', 1, 'center', kind='italic')
            arrow(c, MX + 295, 390, MX + 325, 390, 'muted', 1, 2.5, 10)
            arrow(c, MX + 605, 390, MX + 635, 390, 'muted', 1, 2.5, 10)
        p = ramp(t, 3.0, 2.0, e_io)
        if p > 0:
            pts = np.array([[MX + 775, 455], [MX + 775, 500], [MX + 155, 500], [MX + 155, 455]])
            draw_poly(c, pts, 'y', 1, 2.6, prog=p, dash=[8, 6])
            if p > 0.95:
                arrow(c, MX + 155, 470, MX + 155, 456, 'y', 1, 2.6, 12)
            text(c, 'its own forecast goes back in, step after step', MX + 465, 540, 24, 400, 'y', p, 'center', kind='italic')
        # the mesh
        g = Globe(1420, 600, 330, -50 + 2.5 * t, 22)
        kg = ramp(t, 8.0, 0.8)
        g.draw(c, kg)
        lvl_f = clamp((t - 8.5) / 1.6, 0, 4.0)
        L = int(lvl_f)
        if kg > 0:
            g.mesh(c, L, 'pencil', 0.8 * kg, 1.4 if L < 3 else 0.9)
            nodes = NODES[6] if t > 15.0 else NODES[L]
            lab = 'level 6 (drawn up to 4)' if t > 15.0 else f'level {L}'
            text(c, f'{nodes:,}', 1420, 1010 - 30, 44, 700, 'ink', kg, 'center', kind='mono')
            note(c, f'mesh points  ·  {lab}', 1420, 1005, kg * 0.9, 17, 'muted', 'center')
            tag(c, EXACT + ': icosahedron, each triangle split in four', 1420, 238, kg, 'center')
        # long edges: the multimesh keeps every level's links
        kl = ramp(t, 17.0, 1.0)
        if kl > 0:
            g.mesh(c, 0, 'y', kl, 3.2)
            g.mesh(c, 1, 'y', kl * 0.5, 2.0)
            text(c, 'links from every level: some points reach far', MX + 20, 640, 28, 500, 'y', kl)
        # 512 numbers at a point (illustration)
        kn = ramp(t, 22.5, 0.9, e_expo)
        if kn > 0:
            v, _ = icosphere(2)
            X, Y, Z = g.proj(v)
            i = int(np.argmax(Z))
            circle(c, X[i], Y[i], 10, fill='c', a=kn, glow=8)
            rng = np.random.default_rng(3)
            vals = rng.normal(0, 1, 64)
            x0, y0 = MX + 20, 720
            with layer(c, kn):
                panel(c, x0, y0, 800, 190)
                for j, vv in enumerate(vals):
                    hh = 42 * abs(vv) / 2.5
                    rrect(c, x0 + 24 + j * 11.8, y0 + 75 - (hh if vv > 0 else 0), 8, max(2, hh), 2, fill='c', fa=0.8)
                text(c, '512 numbers at every point (after layer 8)', x0 + 24, y0 + 165, 24, 500, 'ink')
                tag(c, ILLUS, x0 + 776, y0 + 165, 1, 'right')
                line(c, x0 + 800, y0 + 60, X[i] - 12, Y[i], 'c', kn * 0.6, 1.6, dash=[5, 5])

class SAE(Scene):
    """A jumble of numbers rewritten as a few active entries of a big dictionary (illustration)."""
    dur = 22.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (3.0, 'draw'), (9.0, 'pop'), (14.5, 'pop')]
    FOUND = [('tropical cyclones', 'c'), ('the seasons', 'f'), ('day and night', 'y')]

    def draw(self, c, t):
        hdr(self, c, t, '02', 'a dictionary', 'A *sparse* rewrite')
        rng = np.random.default_rng(11)
        vals = rng.normal(0, 1, 48)
        k = ramp(t, 0.6, 0.8)
        x0, y0 = MX + 20, 360
        with layer(c, k):
            panel(c, x0, y0, 520, 400)
            for j, vv in enumerate(vals):
                hh = 140 * abs(vv) / 2.5
                rrect(c, x0 + 30 + j * 9.6, y0 + 200 - (hh if vv > 0 else 0), 6, max(2, hh), 2, fill='c', fa=0.75)
            text(c, '512 numbers: a jumble', x0 + 260, y0 + 360, 26, 500, 'ink', 1, 'center')
        p = ramp(t, 3.0, 1.2, e_io)
        arrow(c, x0 + 550, y0 + 200, x0 + 700, y0 + 200, 'y', p, 3, 14, prog=p)
        text(c, 'sparse autoencoder', x0 + 625, y0 + 170, 20, 500, 'y', p, 'center', kind='mono')
        # the dictionary: a grid of entries, a handful lit
        kd = ramp(t, 3.6, 1.0)
        gx, gy, n_c, n_r, s = x0 + 730, y0, 22, 12, 30
        lit = {(3, 2): 'c', (15, 7): 'f', (9, 10): 'y', (19, 4): 'x'}
        if kd > 0:
            for r_ in range(n_r):
                for q in range(n_c):
                    colr = lit.get((q, r_))
                    on = colr is not None and t > 5.0
                    rrect(c, gx + q * s, gy + r_ * s, s - 6, s - 6, 4, fill=colr if on else 'faint',
                          fa=kd * (0.95 if on else 0.35))
            text(c, 'thousands of features; at any point, only a few are active', gx, gy + n_r * s + 40, 26, 500, 'ink', kd)
            tag(c, ILLUS, gx + n_c * s, gy + n_r * s + 76, kd, 'right')
        for i, (lab, colr) in enumerate(self.FOUND):
            kk = ramp(t, 9.0 + i * 0.7, 0.7, e_expo)
            if kk > 0:
                pill(c, gx + i * 330, y0 + 470, lab, colr, kk, size=22)
        note(c, 'found by an earlier study (MacMillan & Ouellette 2025), reused here', gx, y0 + 535, ramp(t, 9.5, 0.8), 17)
        kq = ramp(t, 14.5, 0.9, e_expo)
        if kq > 0:
            rich(c, 'This paper asks {y:harder questions} of that dictionary.', MX + 20, 975, 40, 1500, t, 14.6, 0.03, 0.5)

class Labels(Scene):
    """How a label is earned: association with four ERA5 fields; 127 rotations as a null (illustration histogram);
    represent / influence / explain."""
    dur = 26.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (8.5, 'draw'), (18.0, 'pop')]
    FIELDS = [('rising air', 'c'), ('moisture', 'g'), ('spin', 'f'), ('wind shear', 'x')]

    def draw(self, c, t):
        hdr(self, c, t, '03', 'naming', 'What a *label* is worth')
        k = ramp(t, 0.6, 0.8)
        text(c, 'where the feature fires, what is unusual about the weather?', MX + 20, 330, 32, 500, 'ink', k)
        for i, (lab, colr) in enumerate(self.FIELDS):
            kk = ramp(t, 2.0 + 0.6 * i, 0.6, e_expo)
            if kk > 0:
                pill(c, MX + 20 + i * 230, 400, lab, colr, kk, size=24)
        note(c, 'the four fields behind the labels used for the storms (App. A)', MX + 20, 470, k * 0.9, 17)
        # null from 127 slides (illustration)
        kh = ramp(t, 8.5, 0.9)
        if kh > 0:
            ax = Axes(MX + 60, 540, 760, 300, (-3.5, 5.0), (0, 30))
            ax.draw(c, kh, [], [], grid=False, prog=kh)
            rng = np.random.default_rng(4)
            null = rng.normal(0, 1, 127)
            hist, edges = np.histogram(null, bins=14, range=(-3.5, 3.5))
            for h_, e0, e1 in zip(hist, edges[:-1], edges[1:]):
                X0, Yb = ax.px(e0, 0)
                X1, Yt = ax.px(e1, h_ * ramp(t, 8.8, 1.2, e_io))
                rrect(c, X0 + 2, Yt, X1 - X0 - 4, Yb - Yt, 3, fill='v', fa=0.7 * kh)
            Xr, _ = ax.px(4.2, 0)
            kr = ramp(t, 10.5, 0.7, e_expo)
            line(c, Xr, ax.y + ax.h, Xr, ax.y + 40, 'y', kr, 4)
            text(c, 'the real', Xr, ax.y + 20, 22, 600, 'y', kr, 'center')
            text(c, '127 slides of the weather', ax.x + 230, ax.y + ax.h + 40, 22, 500, 'v', kh, 'center')
            tag(c, ILLUS + '  ·  method: 127 rotations, false-discovery control (App. A)', ax.x, ax.y + ax.h + 80, kh)
        # represent / influence / explain
        for i, (lab, sub) in enumerate([('represents', 'tends to fire with it'), ('influences', 'changes the forecast'),
                                        ('explains', 'is how it works')]):
            kk = ramp(t, 18.0 + i * 0.6, 0.8, e_expo)
            if kk <= 0:
                continue
            x, y = 1080, 560 + i * 130
            with layer(c, kk):
                panel(c, x, y, 640, 110, stroke='y' if i == 0 else 'line')
                text(c, lab, x + 30, y + 52, 34, 400, 'y' if i == 0 else 'ink', 1, kind='italic')
                text(c, sub, x + 30, y + 88, 22, 400, 'muted', 1)
        note(c, 'a label is an association, not an identity', 1080, 980, ramp(t, 19.5, 0.8), 18, 'y')

# ======================================================================= THE MESH SHOWS THROUGH
class Rotate(Scene):
    """Rotate the weather: a weather-following feature moves, a mesh-locked one (a level-1 face) stays (illustration)."""
    dur = 18.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (2.0, 'draw'), (7.0, 'pop')]
    BLOBS = [(-60, 20, 9, 'c'), (-20, 35, 7, 'c'), (-90, 5, 6, 'c'), (-40, -10, 7, 'c')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'question one', 'Rotate the *weather*')
        g = Globe(960, 600, 330, -50, 18)
        k = ramp(t, 0.4, 0.8)
        g.draw(c, k)
        g.mesh(c, 2, 'pencil', 0.35 * k, 1.0)
        rot = 70 * ramp(t, 2.0, 3.5, e_io)
        for lon, lat, rd, colr in self.BLOBS:
            g.blob(c, lon, lat, rd, colr, k * 0.9, rot)
        # a weather-following feature: a ring that moves with the first blob
        X, Y, Z = g.proj(g.lonlat(self.BLOBS[0][0] + rot, self.BLOBS[0][1]))
        if Z > 0:
            circle(c, float(X), float(Y), 46, stroke='c', sw=3, a=k)
        # a mesh-locked feature: a fixed level-1 face
        v, f = icosphere(1)
        X1, Y1, Z1 = g.proj(v)
        front = [i for i, (a_, b_, cc) in enumerate(f) if min(Z1[a_], Z1[b_], Z1[cc]) > 0.2][:2]
        g.tri(c, 1, front, 'y', k * ramp(t, 1.0, 0.8))
        kp = ramp(t, 2.5, 0.8)
        pill(c, MX + 20, 420, 'follows the weather', 'c', kp, size=24)
        pill(c, MX + 20, 490, 'stays on the mesh', 'y', kp, size=24)
        k7 = ramp(t, 7.0, 0.9, e_expo)
        if k7 > 0:
            stat(c, 1340, 560, '6', 'features stay put: "grid-locked"', 'y', k7, 96)
            note(c, 'rotated 45° to 270°: stays at all five (App. C)', 1340, 650, k7 * 0.9, 17)
        tag(c, ILLUS, 960, 990, k, 'center')

class MeshShows(Scene):
    """Footprints of grid-locked features (Fig. 5 crops): triangles (2075, 2585), dots (407), the lattice (2954)."""
    dur = 16.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (0.8, 'pop'), (2.4, 'pop'), (4.0, 'pop'), (5.6, 'pop')]
    CROPS = [('2075', 0.8, 'triangles'), ('2585', 2.4, 'triangles'), ('407', 4.0, 'dots'), ('2954', 5.6, 'a lattice')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'footprints', 'The mesh shows *through*')
        for i, (key, ti, lab) in enumerate(self.CROPS):
            k = ramp(t, ti, 0.8, e_expo)
            r, q = divmod(i, 2)
            x, y = MX + 40 + q * 840, 290 + r * 350
            w, h = figcard(c, 'fig5', x, y, w=520, a=k, src=FIG5[key], k=k)
            if k > 0:
                kicker(c, lab, x + w + 34, y + h / 2 + 8, k, 'y', 22)
        note(c, 'mean activation footprints, Fig. 5  ·  arXiv:2611.25119', MX + 40, 1000, ramp(t, 1.0, 0.8), 16)

class SwitchedOff(Scene):
    """Fig. 1 ablations (+1.50 / +0.00 / +0.01 m z500 at +48 h), then Fig. 6's global means for all six, the 1.50 vs
    1.98 discrepancy, and why zero is not neutral (illustration)."""
    dur = 36.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (1.5, 'draw'), (11.5, 'pop'), (17.0, 'chime'), (22.0, 'draw')]
    FIG1 = [('mesh-locked (2954)', 1.50, 'y', 1.5), ('land-locked (3404)', 0.00, 'v', 11.5), ('vorticity (3316)', 0.01, VORT, 12.2)]
    FIG6 = [('2954', 1.98), ('2585', 0.36), ('407', 0.26), ('2989', 0.17), ('2075', 0.07), ('3535', -0.09)]

    def draw(self, c, t):
        hdr(self, c, t, '06', 'switched off', 'Set to *zero*')
        k = ramp(t, 0.6, 0.8)
        text(c, 'added error in 500 hPa height, two days ahead (m)', MX + 20, 320, 26, 500, 'ink', k)
        for i, (lab, v, colr, ti) in enumerate(self.FIG1):
            kk = ramp(t, ti, 0.8, e_expo)
            hbar(c, MX + 20, 360 + i * 70, 420, 2.0, v, lab, colr, kk, ramp(t, ti, 1.4, e_io), fmt='+{:.2f}', lab_w=300)
        src(c, 'Fig. 1 (six starts in 2020, global RMSE at +48 h)', MX + 20, 590, k)
        k19 = ramp(t, 4.0, 0.8, e_expo)
        if k19 > 0:
            stat(c, 960, 430, '19%', 'of the baseline error', 'y', k19, 84)
        kq = ramp(t, 17.0, 0.9, e_expo)
        if kq > 0:
            rich(c, 'It matters, without meaning anything {y:to a meteorologist}.', MX + 20, 680, 38, 900, t, 17.1, 0.03, 0.5)
        # Fig. 6: all six, global means
        k6 = ramp(t, 22.0, 0.9)
        if k6 > 0:
            x0, y0 = 1180, 300
            with layer(c, k6):
                text(c, 'all six mesh-locked features (m)', x0, y0 + 20, 24, 500, 'ink')
                for i, (lab, v) in enumerate(self.FIG6):
                    yy = y0 + 50 + i * 52
                    text(c, lab, x0 + 70, yy + 26, 22, 500, 'muted', 1, 'right', kind='mono')
                    zx = x0 + 160
                    ww = 260 * v / 2.0 * ramp(t, 22.0 + 0.2 * i, 1.0, e_io)
                    rrect(c, zx + min(0, ww), yy + 6, max(2, abs(ww)), 30, 5, fill='y' if i == 0 else 'v', fa=0.85)
                    text(c, f'{v:+.2f}', zx + max(ww, 0) + 12, yy + 30, 20, 600, 'ink', 1, kind='mono')
                line(c, x0 + 160, y0 + 44, x0 + 160, y0 + 370, 'muted', 1, 1.4)
                src(c, 'Fig. 6 global means', x0, y0 + 400, 1)
                note(c, 'Fig. 1 says +1.50 m for the same ablation; Fig. 6 says +1.98 m', x0, y0 + 428, 1, 16, 'c')
                note(c, 'only one matters (§3.1); 3535, a denser lattice, does nothing', x0, y0 + 454, 1, 16, 'muted')
        # zero vs usual value (illustration)
        kz = ramp(t, 26.0, 0.9)
        if kz > 0:
            ax = Axes(MX + 60, 780, 800, 150, (0, 10), (-0.2, 1.2))
            with layer(c, kz):
                xs = np.linspace(0, 10, 200)
                ys = 0.75 + 0.12 * np.sin(xs * 2.1) + 0.06 * np.sin(xs * 5.3)
                draw_poly(c, ax.pts(xs, ys), 'y', 1, 3)
                draw_poly(c, ax.pts([0, 10], [0.75, 0.75]), 'f', 1, 2.4, dash=[8, 6])
                draw_poly(c, ax.pts([0, 10], [0, 0]), 'r', 1, 2.4, dash=[8, 6])
                text(c, 'usual value: the missing test', ax.x + ax.w + 20, ax.px(0, 0.75)[1] + 8, 22, 500, 'f')
                text(c, 'zero: what was done', ax.x + ax.w + 20, ax.px(0, 0)[1] + 8, 22, 500, 'r')
                tag(c, ILLUS + ': a feature that is rarely zero', ax.x, ax.y - 12, 1)

class OurGuess(Scene):
    """Our guess (labelled): the coarse mesh's vertices are long-distance hubs; physics models carry machinery too."""
    dur = 20.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (0.8, 'draw'), (9.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '07', 'our guess', 'Bookkeeping for the *mesh*?')
        g = Globe(640, 600, 290, -40 + 3 * t, 25)
        k = ramp(t, 0.6, 0.8)
        g.draw(c, k)
        g.mesh(c, 3, 'pencil', 0.3 * k, 0.8)
        kh = ramp(t, 1.5, 1.2)
        g.mesh(c, 0, 'y', kh, 3.0)
        v0, _ = icosphere(0)
        g.dots(c, v0, 'y', 12, kh, glow=10)
        tag(c, GUESS + ' (untested; not the paper’s claim)', 640, 940, k, 'center')
        tag(c, EXACT + ': the 12 original points keep links at every level', 640, 968, k, 'center')
        for i, (ti, title, body, colr) in enumerate([
                (2.0, 'hubs', 'Points from the coarse levels carry {y:long links}. Triangles and dots could mark where a point sits.', 'y'),
                (9.0, 'physics models do it too', 'Grids, filters, {y:smoothing}: not weather, but needed. Maybe learned models grow their own.', 'v')]):
            card(c, 1080, 330 + i * 290, 680, 250, title, body, colr, t, ti, size=29)
