"""Episode art (1400 x 1400 PNG): a globe wrapped in an icosahedral mesh (computed: an icosahedron split into four
three times), a few coarse-level faces and vertices lit the way the paper's mesh-locked features light up (an
illustration), and a dial. The aigs pod extra look; carries "the aigs pod · episode 31" (owner's rule).

    PYTHONPATH=. .pixi/envs/default/bin/python projects/audit/pods/episode/cover.py [out.png]
"""
import math, os, sys
import numpy as np
import skia
from aiglainer.core import *          # noqa: F401,F403
from aiglainer.notes import swash

COVER_DIR = os.path.dirname(os.path.abspath(__file__))
S = 1400


def icosahedron():
    t = (1 + 5 ** 0.5) / 2
    v = np.array([(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t),
                  (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)], float)
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6),
         (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10),
         (8, 6, 7), (9, 8, 1)]
    return v / np.linalg.norm(v, axis=1)[:, None], f


def refine(v, f):
    v = list(map(tuple, v))
    cache, nf = {}, []
    def mid(a, b):
        k = (min(a, b), max(a, b))
        if k not in cache:
            m = np.add(v[a], v[b]); m = m / np.linalg.norm(m)
            v.append(tuple(m)); cache[k] = len(v) - 1
        return cache[k]
    for a, b, c in f:
        ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
        nf += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
    return np.array(v), nf


def rot(p, yaw, tilt):
    cy, sy, ct, st = math.cos(yaw), math.sin(yaw), math.cos(tilt), math.sin(tilt)
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    x, z = cy * x + sy * z, -sy * x + cy * z
    y, z = ct * y - st * z, st * y + ct * z
    return np.stack([x, y, z], -1)


def cover():
    surf = skia.Surface(S, S)
    c = surf.getCanvas()
    c.clear(col('bg0'))
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeRadial((S / 2, S * 0.42), S * 0.65, [col('bg1'), col('bg0')]))
    c.drawRect(skia.Rect.MakeWH(S, S), p)
    cx, cy, R = S / 2, 585, 430
    v0, f0 = icosahedron()
    v1, f1 = refine(v0, f0)
    v3, f3 = refine(*refine(v1, f1))
    P = lambda v: rot(v, 0.35, 0.42)
    q3, q1, q0 = P(v3), P(v1), P(v0)
    disc = skia.Paint(AntiAlias=True, Color=col('bg1', 1.0))
    c.drawCircle(cx, cy, R, disc)
    # lit coarse faces (level-1 triangles), like Figs. 5-6's triangle features: an illustration
    lit = [3, 9, 22, 30, 41, 47, 58, 66]
    for i in lit:
        tri = q1[list(f1[i])]
        if tri[:, 2].mean() < 0.05:
            continue
        path = skia.Path()
        path.moveTo(cx + R * tri[0, 0], cy - R * tri[0, 1])
        for k in (1, 2):
            path.lineTo(cx + R * tri[k, 0], cy - R * tri[k, 1])
        path.close()
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=col('g', 0.32)))
    # the fine mesh, front half only, fading toward the limb
    for a, b, cc in f3:
        for i, j in ((a, b), (b, cc), (cc, a)):
            if i > j:
                continue
            z = (q3[i, 2] + q3[j, 2]) / 2
            if z <= 0:
                continue
            ln = skia.Paint(AntiAlias=True, Color=col('ink', 0.10 + 0.32 * z), StrokeWidth=1.4, Style=skia.Paint.kStroke_Style)
            c.drawLine(cx + R * q3[i, 0], cy - R * q3[i, 1], cx + R * q3[j, 0], cy - R * q3[j, 1], ln)
    # the 12 original vertices: the long-range hubs (dots, like the dot-shaped features)
    for x, y, z in q0:
        if z > 0:
            c.drawCircle(cx + R * x, cy - R * y, 13, skia.Paint(AntiAlias=True, Color=col('y', 0.95)))
    c.drawCircle(cx, cy, R, skia.Paint(AntiAlias=True, Color=col('ink', 0.35), StrokeWidth=2.5, Style=skia.Paint.kStroke_Style))
    # a dial, lower right of the globe
    dx, dy, dr = cx + 330, cy + 300, 92
    c.drawCircle(dx, dy, dr, skia.Paint(AntiAlias=True, Color=col('bg0')))
    c.drawCircle(dx, dy, dr, skia.Paint(AntiAlias=True, Color=col('y'), StrokeWidth=6, Style=skia.Paint.kStroke_Style))
    for k in range(11):
        a = math.radians(225 - 27 * k)
        c.drawLine(dx + (dr - 22) * math.cos(a), dy - (dr - 22) * math.sin(a), dx + (dr - 8) * math.cos(a),
                   dy - (dr - 8) * math.sin(a), skia.Paint(AntiAlias=True, Color=col('ink', 0.8), StrokeWidth=4))
    a = math.radians(225 - 27 * 7.5)
    c.drawLine(dx, dy, dx + (dr - 30) * math.cos(a), dy - (dr - 30) * math.sin(a),
               skia.Paint(AntiAlias=True, Color=col('y'), StrokeWidth=9, StrokeCap=skia.Paint.kRound_Cap))
    c.drawCircle(dx, dy, 12, skia.Paint(AntiAlias=True, Color=col('y')))
    text(c, 'Dials inside a', S / 2, 1150, 104, 700, 'ink', 1, 'center')
    w2 = text(c, 'weather machine', S / 2, 1265, 96, 400, 'y', 1, 'center', kind='italic')
    swash(c, S / 2 - w2 / 2, S / 2 + w2 / 2, 1293, 'y', 1, 1, w=6)
    kicker(c, 'the aigs pod  ·  episode 31', S / 2, 80, 1, 'y', 30, align='center')
    kicker(c, 'audit  ·  an explainer', S / 2, 1350, 1, 'muted', 26, align='center')
    return surf.makeImageSnapshot()


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(COVER_DIR, 'out', 'cover.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cover().save(out, skia.kPNG)
    print('wrote', out)
