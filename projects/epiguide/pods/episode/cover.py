"""Episode art (1400 x 1400 PNG): a shelf of thirty book spines (Common Pile's thirty sources, an illustration), one
pulled forward and lit, under the epiplexity picture from episode 29: a training-loss curve falling to its floor, the
area between them shaded. Carries "the aigs pod · episode 32" (owner's rule).

    PYTHONPATH=. .pixi/envs/default/bin/python projects/epiguide/pods/episode/cover.py [out.png]
"""
import math, os, sys
import numpy as np
import skia
from aiglainer.core import *          # noqa: F401,F403
from aiglainer.notes import swash

COVER_DIR = os.path.dirname(os.path.abspath(__file__))
S = 1400


def cover():
    surf = skia.Surface(S, S)
    c = surf.getCanvas()
    c.clear(col('bg0'))
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeRadial((S / 2, S * 0.45), S * 0.66, [col('bg1'), col('bg0')]))
    c.drawRect(skia.Rect.MakeWH(S, S), p)

    # the loss curve and the area above its floor (an illustration of Eq. 1)
    x0, x1, ytop, yfloor = 170, 1230, 250, 640
    xs = np.linspace(0, 1, 240)
    ys = yfloor - (yfloor - ytop) * (0.06 + 0.94 * (1 + 18 * xs) ** -0.85)
    floor_y = ys[-1]
    area = skia.Path()
    area.moveTo(x0, floor_y)
    for u, v in zip(xs, ys):
        area.lineTo(x0 + u * (x1 - x0), v)
    area.lineTo(x1, floor_y)
    area.close()
    fill = skia.Paint(AntiAlias=True)
    fill.setShader(skia.GradientShader.MakeLinear([(0, ytop), (0, floor_y)], [col('y', 0.42), col('y', 0.10)]))
    c.drawPath(area, fill)
    # hatching inside the area, like the videos' structure bars
    c.save(); c.clipPath(area, skia.ClipOp.kIntersect, True)
    for k in range(-40, 80):
        line(c, x0 + k * 22, floor_y + 10, x0 + k * 22 + 420, floor_y - 410, 'y', 0.10, 2)
    c.restore()
    line(c, x0, floor_y, x1 + 30, floor_y, 'muted', 0.7, 3, dash=[12, 10])
    draw_poly(c, [(x0 + u * (x1 - x0), v) for u, v in zip(xs, ys)], 'ink', 0.95, 6, glow=6)
    line(c, x0 - 20, ytop - 40, x0 - 20, floor_y + 20, 'muted', 0.5, 2.5)
    text(c, 'loss', x0 - 34, ytop - 10, 28, 500, 'muted', 0.9, 'right', kind='mono')
    text(c, 'floor', x1 + 34, floor_y - 14, 26, 500, 'muted', 0.9, 'left', kind='mono')

    # the shelf: thirty spines, heights and hues varied; one pulled forward and lit
    rng = np.random.default_rng(7)
    sx, sy, sw = 150, 960, 1100
    n = 30
    w = sw / n
    hues = ['g', 'f', 'v', 'c', 'x', 'g', 'r']
    pick = 21
    for i in range(n):
        h = 150 + 120 * rng.random()
        x = sx + i * w
        if i == pick:
            continue
        rrect(c, x + 2, sy - h, w - 5, h, 4, fill=hues[i % len(hues)], a=1, fa=0.30 + 0.25 * rng.random())
        line(c, x + 7, sy - h + 18, x + w - 10, sy - h + 18, 'ink', 0.18, 2)
    hx = sx + pick * w
    hp = 250
    rrect(c, hx - 6, sy - hp - 46, w + 8, hp, 5, fill='y', a=1, fa=0.95, glow=14)
    line(c, hx + 2, sy - hp - 20, hx + w - 6, sy - hp - 20, 'bg0', 0.6, 3)
    arrow(c, hx + w / 2, sy - hp - 70, hx + w / 2, floor_y + 34, 'y', 0.7, 3, head=14, dash=[8, 8])
    rrect(c, sx - 20, sy, sw + 40, 18, 4, fill='#6b4a26', a=1, fa=1)

    w2 = text_width('read next?', 108, 400, 'italic')
    text(c, 'What should a model', S / 2, 1130, 92, 700, 'ink', 1, 'center')
    text(c, 'read next?', S / 2, 1238, 108, 400, 'y', 1, 'center', kind='italic')
    swash(c, S / 2 - w2 / 2, S / 2 + w2 / 2, 1266, 'y', 1, 1, w=6)
    kicker(c, 'the aigs pod  ·  episode 32', S / 2, 90, 1, 'y', 30, align='center')
    kicker(c, 'epiplexity guided  ·  an explainer', S / 2, 1350, 1, 'muted', 26, align='center')
    return surf.makeImageSnapshot()


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(COVER_DIR, 'out', 'cover.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cover().save(out, skia.kPNG)
    print('wrote', out)
