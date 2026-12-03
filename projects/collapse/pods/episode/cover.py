"""Episode art (1400 x 1400 PNG): a guesser watching the thermometer with its back to a glowing iron stove, whose door
opens on a small blue sea (the stove is the ocean; our analogy, an illustration). Carries "the aigs pod · episode 33".

    PYTHONPATH=. .pixi/envs/default/bin/python projects/collapse/pods/episode/cover.py [out.png]
"""
import math, os, sys
import numpy as np
import skia
from aiglainer.core import *          # noqa: F401,F403
from aiglainer.notes import swash

COVER_DIR = os.path.dirname(os.path.abspath(__file__))
S = 1400


def glow(c, x, y, r, color, a):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((x, y), r, [col(color, a), col(color, 0)]))
    c.drawCircle(x, y, r, p)


def cover():
    surf = skia.Surface(S, S); c = surf.getCanvas(); c.clear(col('bg0'))
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeRadial((S*.62, S*.42), S*.7, [col('bg1'), col('bg0')]))
    c.drawRect(skia.Rect.MakeWH(S, S), p)
    fy = 900                                                      # floor
    line(c, 110, fy, 1290, fy, 'muted', .5, 3)
    # stove
    sx, sy, sw, sh = 830, 470, 330, 380
    glow(c, sx + sw/2, sy + sh*.55, 520, 'y', .34)
    rrect(c, sx + sw/2 - 34, 170, 68, sy - 170, 6, fill='#2b3340', a=1, fa=1)          # pipe
    rrect(c, sx + sw/2 - 46, 330, 92, 22, 6, fill='#3a4454', a=1, fa=1)
    rrect(c, sx - 26, sy - 24, sw + 52, 40, 12, fill='#3a4454', a=1, fa=1)             # top
    rrect(c, sx, sy, sw, sh, 26, fill='#2b3340', a=1, fa=1)
    for lx in (sx + 34, sx + sw - 64):
        rrect(c, lx, sy + sh - 4, 30, fy - sy - sh + 4, 6, fill='#2b3340', a=1, fa=1)
    dx, dy, dw, dh = sx + 48, sy + 66, sw - 96, 220                                     # door: a glowing sea
    door = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(dx, dy, dw, dh), 22, 22)
    c.save(); c.clipRRect(door, True)
    q = skia.Paint(); q.setShader(skia.GradientShader.MakeLinear([(0, dy), (0, dy + dh)], [hexrgb_('#ffb454'), hexrgb_('#d9532c')]))
    c.drawRect(skia.Rect.MakeXYWH(dx, dy, dw, dh), q)
    for i, (clr, off) in enumerate([('#2a78d6', 96), ('#1f5fae', 132), ('#174a8a', 170)]):
        path = skia.Path(); path.moveTo(dx, dy + dh + 4)
        for u in np.linspace(0, dw, 80):
            path.lineTo(dx + u, dy + off + 13*math.sin(u/27 + i*1.7))
        path.lineTo(dx + dw, dy + dh + 4); path.close()
        w = skia.Paint(AntiAlias=True); w.setColor4f(skia.Color4f.FromColor(hexrgb_(clr))); c.drawPath(path, w)
    c.restore()
    rrect(c, dx, dy, dw, dh, 22, stroke='#556074', sw=8, a=1)
    circle(c, sx + sw/2, sy + 330, 22, fill='#556074', a=1)                             # the dial
    line(c, sx + sw/2, sy + 330, sx + sw/2 + 13, sy + 317, 'y', 1, 6)
    # thermometer
    tx = 250
    rrect(c, tx - 27, 330, 54, 400, 27, stroke='ink', sw=6, a=.9)
    circle(c, tx, 752, 48, fill='#d9532c', stroke='ink', sw=6, a=1)
    rrect(c, tx - 12, 470, 24, 260, 12, fill='#d9532c', a=1, fa=1)
    for k in range(7): line(c, tx + 40, 380 + k*48, tx + (68 if k % 2 == 0 else 56), 380 + k*48, 'muted', .9, 4)
    # guesser, looking left at the thermometer, back to the stove
    gx, gy = 545, 640
    rrect(c, gx - 72, gy + 84, 150, 130, 30, fill='g', a=1, fa=.95)
    rrect(c, gx - 46, gy + 206, 34, 54, 10, fill='g', a=1, fa=.75); rrect(c, gx + 18, gy + 206, 34, 54, 10, fill='g', a=1, fa=.75)
    rrect(c, gx - 98, gy - 70, 190, 146, 42, fill='g', a=1, fa=1)
    rrect(c, gx - 90, gy - 46, 124, 92, 28, fill='bg0', a=1, fa=.92)
    for ex in (gx - 64, gx - 18): circle(c, ex, gy - 2, 13, fill='ink', a=1)
    line(c, gx, gy - 70, gx, gy - 108, 'g', 1, 7); circle(c, gx, gy - 118, 13, fill='y', a=1)
    line(c, gx - 122, gy - 4, tx + 96, gy - 40, 'ink', .5, 4, dash=[6, 14])
    # title
    w2 = text_width('Does the AI notice?', 112, 400, 'italic')
    text(c, 'Warm the ocean.', S/2, 1085, 104, 700, 'ink', 1, 'center')
    text(c, 'Does the AI notice?', S/2, 1212, 112, 400, 'y', 1, 'center', kind='italic')
    swash(c, S/2 - w2/2, S/2 + w2/2, 1244, 'y', 1, 1, w=6)
    kicker(c, 'the aigs pod  ·  episode 33', S/2, 96, 1, 'y', 32, align='center')
    kicker(c, 'causal collapse  ·  an explainer', S/2, 1342, 1, 'muted', 26, align='center')
    return surf.makeImageSnapshot()


def hexrgb_(h): return skia.Color(int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16))


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(COVER_DIR, 'out', 'cover.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cover().save(out, skia.kPNG); print('wrote', out)
