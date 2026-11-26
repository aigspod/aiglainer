"""Cold open, title, the mesh, machinery, features, the rotation test, the footprints (arXiv:2611.25119v1 §2, §3.1,
App. C, Figs. 5-6; GraphCast's mesh from Lam et al. 2023). The mesh is computed exactly; weather blobs, glows, strips
and machinery panels are illustrations and say so."""
from meshkit import *

WEATHER = [(-40, 18, 1.0), (10, -25, 0.8), (60, 35, 0.9), (110, 5, 1.0), (170, -20, 0.8), (-120, -10, 0.9),
           (-80, 40, 0.7), (30, 50, 0.6), (140, 45, 0.6)]

# ======================================================================= COLD OPEN
class ColdOpen(Scene):
    """Slide the weather 90 degrees, then 90 more: storm-following glows move with it, mesh-locked triangles stay."""
    dur = 27.0
    fade_in = 0.8
    cues = [(0.4, 'whoosh_soft'), (2.5, 'draw'), (15.0, 'pop'), (19.0, 'pop'), (23.0, 'riser')]
    STUCK = [3, 8, 13, 17, 26, 30]          # level-1 faces drawn as "stuck" triangles (illustration)

    def __init__(self):
        self.V4 = icosphere(4)[0]
        self.V1, self.F1, _ = icosphere(1)
        self.V3, _, self.E3 = icosphere(3)
        # six level-1 triangles facing the viewer (illustration of 'stuck' features)
        g = Globe(600, 570, 380, -20, 18)
        cen = self.V1[self.F1].mean(1)
        _, _, D = g.xyz(cen / np.linalg.norm(cen, axis=1, keepdims=True))
        order = np.argsort(-D)
        self.stuck = [int(i) for i in order[[0, 3, 6, 9, 12, 15]]]

    def shift(self, t):
        return 90 * ramp(t, 2.5, 5.0, e_io) + 90 * ramp(t, 9.0, 4.5, e_io)

    def draw(self, c, t):
        g = Globe(600, 570, 380, -20, 18)
        ka = ramp(t, 0.2, 1.0)
        sh = self.shift(t)
        with layer(c, ka):
            g.outline(c, 1)
            g.edges(c, self.V3, self.E3, 'faint', 0.5, 1.0)
            # stuck features: fixed triangles
            kt = ramp(t, 1.2, 0.8)
            pulse = 1 + 0.6 * window(t, 15.0, 17.5, 0.3, 0.8)
            g.faces(c, self.V1, self.F1[self.stuck], 'y', 0.22 * kt * pulse)
            Es = np.array([[f[i], f[(i + 1) % 3]] for f in self.F1[self.stuck] for i in range(3)])
            g.edges(c, self.V1, Es, 'y', 0.8 * kt * min(pulse, 1.3), 2.2)
            # weather: smooth blobs that slide east
            f = blob_field(rot_lon(self.V4, -sh), WEATHER, 0.28)
            idx = np.where(f > 0.25)[0]
            g.dots(c, self.V4, idx, 'g', 0.75, 3.0)
            # features that follow the weather: rings at the storm centres
            for lon, lat, amp in WEATHER:
                if amp < 0.85:
                    continue
                lo, la = math.radians(lon + sh), math.radians(lat)
                u = np.array([[math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)]])
                X, Y, D = g.xy(u)
                if D[0] > 0.15:
                    circle(c, X[0], Y[0], 30, stroke='f', sw=3, a=ramp(t, 1.6, 0.8) * min(1, D[0] * 2))
        tag(c, ILLUS, 600, 1000, ka, 'center')
        # legend + lines
        x0 = 1100
        k1 = ramp(t, 0.8, 0.8)
        rich(c, 'Slide the weather {g:90°} around the planet.', x0, 300, 44, 700, t, 0.8, 0.04, 0.5, window(t, 0.8, None))
        legend = [('g', 'the weather (input)', 1.0), ('f', 'features that follow it', 8.0), ('y', 'features stuck to the mesh', 15.0)]
        for i, (colr, lab, ti) in enumerate(legend):
            k = ramp(t, ti, 0.7)
            if k <= 0:
                continue
            y = 470 + i * 62
            if colr == 'f':
                circle(c, x0 + 14, y - 8, 13, stroke='f', sw=3, a=k)
            elif colr == 'y':
                rrect(c, x0, y - 22, 28, 28, 4, fill='y', fa=0.35 * k, a=k)
            else:
                circle(c, x0 + 14, y - 8, 7, fill='g', a=k)
            text(c, lab, x0 + 48, y, 30, 500, 'ink', k)
        stat(c, x0, 760, '6', 'features stay exactly where they were', 'y', ramp(t, 15.0, 0.7, e_expo), 86)
        rich(c, 'Switch one off: the {c:forecast gets worse}.', x0, 860, 34, 760, t, 19.0, 0.04, 0.5)
        rich(c, '{y:So what are they?}', x0, 940, 40, 760, t, 23.0, 0.05, 0.6)

# ======================================================================= TITLE
class Title(TitleCard):
    dur = 9.0

# ======================================================================= THE MESH
class Mesh(Scene):
    """GraphCast steps 6 h at a time (Lam et al. 2023); the icosahedron split six times = 40,962 points (§2);
    the multimesh keeps every level's edges, so coarse points are hubs (computed: 35, 36, 30 ... 6 links)."""
    dur = 42.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (9.0, 'draw'), (19.5, 'pop'), (25.0, 'draw'), (35.0, 'pop')]
    TL = [9.0, 12.0, 14.0, 16.0, 17.6, 18.8, 19.5]          # level k appears

    def draw(self, c, t):
        hdr(self, c, t, '01', 'the machine', 'A forecaster on a *mesh*', sub='GraphCast (Google DeepMind; Lam et al. 2023)')
        g = Globe(560, 670, 320, -30 + 2.5 * t, 22)
        ka = ramp(t, 0.4, 1.0)
        lev = max([k for k, tk in enumerate(self.TL) if t >= tk], default=-1)
        hub = ramp(t, 25.0, 1.0)
        with layer(c, ka):
            g.outline(c, 1)
            if lev >= 0:
                V, F, E = icosphere(min(lev, 4))
                kk = ramp(t, self.TL[lev], 0.8)
                fade_edges = 1 - 0.75 * hub
                if lev <= 4:
                    g.edges(c, V, E, 'ink' if lev == 0 else 'muted', (0.9 if lev == 0 else 0.6) * fade_edges, 1.6 if lev == 0 else 1.0,
                            back=0.08, prog=kk if lev == 0 else 1.0)
                else:
                    Vd = icosphere(lev)[0]
                    g.edges(c, *icosphere(4)[::2], 'muted', 0.25 * fade_edges, 0.8)
                    g.dots(c, Vd, None, 'ink', 0.55 * kk * fade_edges + 0.25 * hub, 0.9 if lev == 6 else 1.3)
            if hub > 0:
                V6, EL, deg = multimesh()
                for k, (colr, w) in enumerate([('y', 2.6), ('y', 1.6), ('c', 1.0)]):
                    g.edges(c, V6, EL[k], colr, hub * (0.95 - 0.25 * k), w)
                g.dots(c, V6[:12], None, 'y', hub, 7)
                # message passing along long links
                if t > 35.0:
                    for i, j in EL[0][::3]:
                        X, Y, D = g.xy(V6[[i, j]])
                        if (D > 0).all():
                            flow_dots(c, [(X[0], Y[0]), (X[1], Y[1])], t, 'y', ramp(t, 35.0, 0.8), n=2, speed=0.4, r=4)
        tag(c, EXACT, 560, 1010, ramp(t, 9.0, 0.8), 'center')
        # right column
        x0 = 1040
        # (a) the loop: state -> GraphCast -> +6 h -> ...
        ka2 = window(t, 0.6, 8.6, 0.7, 0.5)
        if ka2 > 0:
            with layer(c, ka2):
                for i, lab in enumerate(['now', '+6 h', '+12 h', '+18 h']):
                    k = ramp(t, 1.0 + i * 1.4, 0.6, e_expo)
                    y = 360 + i * 150
                    with layer(c, k):
                        panel(c, x0, y, 260, 90)
                        text(c, 'the atmosphere', x0 + 22, y + 40, 22, 500, 'muted', 1, kind='mono')
                        text(c, lab, x0 + 22, y + 74, 30, 600, 'g', 1)
                    if i < 3:
                        ki = ramp(t, 1.6 + i * 1.4, 0.6, e_io)
                        arrow(c, x0 + 130, y + 96, x0 + 130, y + 144, 'y', ki, 2.4, 10, prog=ki)
                        text(c, 'GraphCast', x0 + 150, y + 126, 22, 600, 'y', ki, kind='mono')
                text(c, 'its own forecast goes back in', x0 + 320, 520, 30, 400, 'ink', ramp(t, 5.0, 0.8), kind='italic')
        # (b) the counts, as levels appear
        kb = window(t, 9.0, 24.6, 0.6, 0.5)
        if kb > 0:
            with layer(c, kb):
                text(c, 'points on the mesh', x0, 340, 22, 500, 'muted', 1, kind='mono')
                for k, tk in enumerate(self.TL):
                    kk = ramp(t, tk, 0.5, e_expo)
                    if kk <= 0:
                        continue
                    y = 400 + k * 76
                    lab = 'an icosahedron: 20 triangles' if k == 0 else f'split {k}'
                    text(c, lab, x0, y, 26, 400, 'muted', kk, kind='italic')
                    colr = 'y' if k == 6 else 'ink'
                    text(c, f'{MESH_COUNTS[k]:,}', x0 + 700, y, 40 if k == 6 else 32, 700, colr, kk, 'right')
        # (c) hubs: links per point by level (computed)
        kc = ramp(t, 25.0, 0.8)
        if kc > 0:
            V6, EL, deg = multimesh()
            L = vert_level(6)
            text(c, 'links per point, by the split it first appears at', x0, 360, 22, 500, 'muted', kc, kind='mono')
            ax_x, ax_y, bw = x0, 420, 92
            for k in range(7):
                d = int(deg[L == k][0])
                n = int((L == k).sum())
                h = d * 9.0 * ramp(t, 25.4 + 0.15 * k, 0.8, e_expo)
                x = ax_x + k * bw
                colr = 'y' if k <= 1 else ('c' if k == 2 else 'muted')
                rrect(c, x, ax_y + 340 - h, bw - 18, h, 6, fill=colr, fa=0.75 * kc)
                text(c, str(d), x + (bw - 18) / 2, ax_y + 330 - h, 26, 700, colr, kc, 'center')
                text(c, 'start' if k == 0 else str(k), x + (bw - 18) / 2, ax_y + 376, 22, 500, 'muted', kc, 'center', kind='mono')
                text(c, f'{n:,}', x + (bw - 18) / 2, ax_y + 408, 17, 500, 'muted', kc * 0.8, 'center', kind='mono')
            note(c, 'points at each split →', ax_x - 6, ax_y + 440, kc, 16)
            rich(c, 'GraphCast keeps {y:every level’s} links: the first points become {y:hubs} with long reach.', x0, 925,
                 30, 760, t, 26.0, 0.03, 0.5)
            tag(c, EXACT + ' (multimesh, Lam et al. 2023)', x0, 1010, kc)

# ======================================================================= MACHINERY
class Machinery(Scene):
    """Physics-based models carry numerical machinery that isn't weather (illustration)."""
    dur = 22.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (4.0, 'pop'), (6.5, 'pop'), (9.0, 'pop'), (12.0, 'draw')]

    def __init__(self):
        rng = np.random.default_rng(3)
        self.xs = np.linspace(0, 1, 160)
        self.base = 0.5 + 0.28 * np.sin(2 * np.pi * self.xs * 1.3) + 0.1 * np.sin(2 * np.pi * self.xs * 3.1)
        self.noise = rng.normal(0, 0.11, len(self.xs))

    def draw(self, c, t):
        hdr(self, c, t, '01', 'the machine', 'Machinery that isn’t *weather*', sub='inside every physics-based weather model')
        cw, gap, y0, ch = 500, 50, 330, 440
        cards = [('a grid', 4.0), ('filters', 6.5), ('artificial smoothing', 9.0)]
        for i, (lab, t0) in enumerate(cards):
            k = ramp(t, t0, 0.8, e_expo)
            if k <= 0:
                continue
            x = MX + 40 + i * (cw + gap)
            with layer(c, k):
                with xform(c, 0, (1 - k) * 30):
                    panel(c, x, y0, cw, ch)
                    text(c, lab, x + 32, y0 + 70, 40, 400, 'ink', 1, kind='italic')
                    bx, by, bwid, bh = x + 40, y0 + 120, cw - 80, 270
                    if i == 0:     # lat-lon grid with a cell highlighted
                        for q in range(9):
                            line(c, bx + q * bwid / 8, by, bx + q * bwid / 8, by + bh, 'muted', 0.5, 1.2)
                        for q in range(6):
                            line(c, bx, by + q * bh / 5, bx + bwid, by + q * bh / 5, 'muted', 0.5, 1.2)
                        rrect(c, bx + 3 * bwid / 8, by + 2 * bh / 5, bwid / 8, bh / 5, 2, fill='y', fa=0.5 * ramp(t, t0 + 0.5, 0.6))
                    else:
                        if i == 1:      # a noisy signal filtered smooth
                            kf = ramp(t, t0 + 0.8, 1.6, e_io)
                            ys = self.base + self.noise * (1 - kf)
                        else:           # a sharp step diffused
                            kd = ramp(t, t0 + 0.8, 1.6, e_io)
                            step = (self.xs > 0.5).astype(float)
                            sig = 0.004 + 0.12 * kd
                            ker = np.exp(-0.5 * ((self.xs[:, None] - self.xs[None, :]) / sig) ** 2)
                            ys = 0.15 + 0.7 * (ker @ step) / ker.sum(1)
                        pts = [(bx + x_ * bwid, by + bh - y_ * bh) for x_, y_ in zip(self.xs, ys)]
                        draw_poly(c, pts, 'g', 1, 3)
        tag(c, ILLUS, MX + 40, y0 + ch + 40, ramp(t, 4.0, 0.8))
        rich(c, 'None of it is weather. {y:All of it is needed.}', W / 2, 880, 46, 1500, t, 12.0, 0.05, 0.55, 1, 'center')
        rich(c, 'Should a learned model contain {y:only} weather?', W / 2, 960, 34, 1500, t, 16.0, 0.04, 0.5, 1, 'center', base='muted')

# ======================================================================= FEATURES
class Features(Scene):
    """512 numbers per node (§2); the SAE dictionary (MacMillan & Ouellette 2025); labels are associations (§2, App. A)."""
    dur = 33.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (6.5, 'draw'), (16.5, 'pop'), (24.0, 'stamp')]

    def __init__(self):
        rng = np.random.default_rng(7)
        self.vals = rng.normal(0, 1, 64)
        self.dict_on = rng.choice(48 * 10, 5, replace=False)

    def draw(self, c, t):
        hdr(self, c, t, '02', 'features', 'A *dictionary* for the inside', sub='a sparse autoencoder on GraphCast’s layer 8 (MacMillan & Ouellette 2025)')
        # one mesh point and its 512 numbers
        k0 = ramp(t, 0.6, 0.8)
        x0, y0 = MX + 40, 340
        circle(c, x0 + 40, y0 + 40, 18, fill='y', a=k0)
        text(c, 'one mesh point', x0 + 74, y0 + 50, 26, 500, 'ink', k0)
        for i, v in enumerate(self.vals):
            k = ramp(t, 1.0 + i * 0.02, 0.4)
            colr = mix('g', PAL['c'], clamp(0.5 + v / 3))
            rrect(c, x0 + i * 7.5, y0 + 110, 5.5, 140, 2, fill=colr, fa=k * (0.35 + 0.5 * abs(v) / 2.5))
        text(c, '512 numbers: a jumble', x0, y0 + 300, 24, 500, 'muted', k0, kind='mono')
        # the dictionary
        k1 = ramp(t, 6.5, 0.8)
        if k1 > 0:
            arrow(c, x0 + 500, y0 + 180, x0 + 600, y0 + 180, 'y', k1, 2.6, 12, prog=ramp(t, 6.5, 0.6, e_io))
            dx, dy = x0 + 630, y0 + 70
            for r in range(10):
                for q in range(48):
                    on = (r * 48 + q) in self.dict_on
                    ko = ramp(t, 9.5 + (r * 48 + q in self.dict_on) * 1.0, 0.6) if on else 1
                    rrect(c, dx + q * 19, dy + r * 19, 15, 15, 3, fill='y' if on else 'faint', fa=k1 * (0.95 * ko if on else 0.55))
            text(c, 'thousands of entries; each moment uses only a handful', dx, dy + 232, 24, 500, 'muted', k1, kind='mono')
            text(c, 'sparse autoencoder', dx, dy - 28, 26, 600, 'y', k1)
        # what earlier work found
        k2 = ramp(t, 16.5, 0.8)
        for i, lab in enumerate(['hurricanes', 'the seasons', 'day and night']):
            pill(c, MX + 40 + i * 260, 740, lab, 'f', ramp(t, 16.8 + i * 0.6, 0.6, e_back), size=22)
        text(c, 'features found by the earlier study', MX + 40, 720, 22, 500, 'muted', k2, kind='mono')
        # naming
        k3 = ramp(t, 24.0, 0.8)
        if k3 > 0:
            panel(c, 1000, 690, 800, 210, k3)
            rich(c, 'fires where air rises fast  →  {y:associated with} ascent', 1030, 760, 30, 760, t, 24.0, 0.03, 0.5)
            rich(c, 'associated with ≠ {c:is}', 1030, 850, 40, 760, t, 28.5, 0.05, 0.5)
            src(c, '§2, App. A (127 rotations, FDR q = 0.05)', 1000, 935, k3)

# ======================================================================= THE ROTATION TEST
class RotationTest(Scene):
    """App. C, Eq. 2: rotate the input, correlate with the same nodes (stays) and the rotated nodes (follows); five angles,
    s_f >= 0.5 at all five; six features (§2). Strips are an illustration around one band of the mesh."""
    dur = 32.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (2.0, 'draw'), (7.0, 'pop'), (13.0, 'draw'), (21.5, 'pop'), (29.0, 'stamp')]
    N = 24
    SH = 6

    def __init__(self):
        x = np.arange(self.N)
        self.weather = np.exp(-0.5 * ((x - 5) / 1.6) ** 2) + 0.8 * np.exp(-0.5 * ((x - 15) / 2.0) ** 2)
        self.stuck = (x % 4 == 1).astype(float)

    def strip(self, c, y, vals, colr, x0, cw, a, lab):
        text(c, lab, x0 - 20, y + cw * 0.7, 24, 500, 'muted', a, 'right', kind='mono')
        for i, v in enumerate(vals):
            rrect(c, x0 + i * cw, y, cw - 4, cw - 4, 4, fill=colr, fa=a * (0.08 + 0.85 * clamp(v)))
            rrect(c, x0 + i * cw, y, cw - 4, cw - 4, 4, stroke='line', sw=1, a=a)

    def draw(self, c, t):
        hdr(self, c, t, '03', 'stuck to the grid', 'The *rotation* test', sub='slide the input weather east, and look again')
        x0, cw = 640, 46
        sh = int(round(self.SH * ramp(t, 2.0, 2.4, e_io)))
        ka = ramp(t, 0.6, 0.8)
        w_now = np.roll(self.weather, sh)
        self.strip(c, 330, w_now, 'g', x0, cw, ka, 'input weather')
        note(c, f'rotated by {sh} cells', x0 + self.N * cw - 4, 315, ka * ramp(t, 2.0, 0.5), 18, align='right')
        kf = ramp(t, 3.5, 0.8)
        follows = (np.roll(self.weather, sh) > 0.5).astype(float)
        self.strip(c, 430, follows, 'f', x0, cw, kf, 'a feature that follows')
        self.strip(c, 510, self.stuck, 'y', x0, cw, kf, 'a feature that stays')
        tag(c, ILLUS + ': one band of mesh points', x0, 600, kf)
        # comparisons
        kc = ramp(t, 7.0, 0.8)
        if kc > 0:
            panel(c, MX + 40, 660, 820, 180, kc)
            rich(c, 'vs. the original at the {y:same points}', MX + 70, 720, 30, 780, t, 7.0, 0.03, 0.5)
            rich(c, 'vs. the original at the {g:rotated points}', MX + 70, 790, 30, 780, t, 8.5, 0.03, 0.5)
            ks = ramp(t, 13.0, 0.8)
            panel(c, 1000, 660, 800, 180, ks)
            tex(c, 'sf', 1400, 735, 30, ks)
            rich(c, 'positive: {y:stuck to the mesh}', 1030, 810, 26, 740, t, 15.5, 0.03, 0.5)
        # five angles
        kd = ramp(t, 21.5, 0.6)
        for i, ang in enumerate([45, 90, 135, 180, 270]):
            k = ramp(t, 21.8 + i * 0.4, 0.5, e_back)
            pill(c, MX + 40 + i * 190, 905, f'{ang}°', 'g', k, size=24)
        text(c, 'grid-locked if the score is ≥ 0.5 at all five', MX + 40, 990, 26, 500, 'ink', kd)
        stat(c, 1420, 935, '6', 'features pass', 'y', ramp(t, 29.0, 0.7, e_expo), 86)
        src(c, 'App. C, Eq. 2', 1000, 875, ks if (ks := ramp(t, 13.0, 0.8)) else 0)

# ======================================================================= FOOTPRINTS
class Footprints(Scene):
    """The six grid-locked features' mean activation footprints (Fig. 5 crops): triangles (2075, 2585), dots (407, 2989),
    lattices (2954, 3535). The unfolded icosahedron is an illustration, not GraphCast's orientation."""
    dur = 27.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (4.5, 'pop'), (10.0, 'pop'), (15.0, 'pop'), (21.0, 'draw')]
    COLS = [('triangles', (2075, 2585), 4.5), ('dots', (407, 2989), 10.0), ('lattices', (2954, 3535), 15.0)]

    def draw(self, c, t):
        hdr(self, c, t, '03', 'stuck to the grid', 'Where they *fire*', sub='mean activation footprints of the six grid-locked features')
        cw, gap = 440, 140
        for j, (lab, feats, t0) in enumerate(self.COLS):
            x = 160 + j * (cw + gap)
            k = ramp(t, t0, 0.8, e_expo)
            kicker(c, lab, x, 350, k, 'y', 22)
            for r, fnum in enumerate(feats):
                kr = 0.3 * ramp(t, 0.8, 0.8) + 0.7 * ramp(t, t0 + 0.3 * r, 0.8, e_expo)
                figcard(c, 'fig5', x, 375 + r * 300, cw, kr, None, k=0.9 + 0.1 * kr, src=f5_map(fnum))
        note(c, f'Fig. 5 (crops) · {PAPER}', 150, 990, ramp(t, 4.5, 0.8), 16)
        # the mesh, showing through
        kb = ramp(t, 21.0, 0.8)
        if kb > 0:
            rich(c, 'In our reading: the {y:mesh itself}, showing through.', 1010, 1000, 32, 900, t, 21.0, 0.04, 0.5)
