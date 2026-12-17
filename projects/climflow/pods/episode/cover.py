"""Episode art (1400 x 1400 PNG): the briefing room as a long curved row of forty-six seats (our picture; an illustration).
One seat on the left (the Amazon) is poked and rings; a seat far along the row (the Tibetan Plateau) answers with fainter
rings; a notebook travels down the row. Carries "the aigs pod · episode 35".

    PYTHONPATH=. .pixi/envs/default/bin/python projects/climflow/pods/episode/cover.py [out.png]
"""
import math, os, sys
import skia
from aiglainer.core import *          # noqa: F401,F403
from aiglainer.notes import swash

COVER_DIR = os.path.dirname(os.path.abspath(__file__))
S = 1400
WARM, COOL = '#f2a23a', '#5fb0f0'


def glow(c, x, y, r, color, a):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((x, y), r, [col(color, a), col(color, 0)]))
    c.drawCircle(x, y, r, p)


def seat(k):
    """Seat k of 46 along a gentle arc across the upper canvas."""
    u = k / 45
    x = 130 + u * 1140
    y = 640 - math.sin(u * math.pi) * 300
    return x, y


def cover():
    surf = skia.Surface(S, S); c = surf.getCanvas(); c.clear(col('bg0'))
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeRadial((S * .5, S * .42), S * .7, [col('bg1'), col('bg0')]))
    c.drawRect(skia.Rect.MakeWH(S, S), p)
    src, dst = 6, 37                                   # the Amazon (poked) and the Tibetan Plateau (answers)
    # the notebook's path down the row
    for k in range(45):
        (x0, y0), (x1, y1) = seat(k), seat(k + 1)
        line(c, x0, y0, x1, y1, 'muted', .35, 3)
    # ripples: strong at the source, faint and smeared at the far seat
    sx, sy = seat(src); dx, dy = seat(dst)
    glow(c, sx, sy, 190, WARM, .30)
    glow(c, dx, dy, 150, COOL, .22)
    for r, a in ((44, .9), (74, .6), (106, .35), (140, .18)):
        circle(c, sx, sy, r, stroke=WARM, sw=4, a=a)
    for r, a in ((40, .55), (66, .35), (94, .2)):
        circle(c, dx, dy, r, stroke=COOL, sw=3, a=a)
    # the seats: hubs first, so the first seats are a little larger
    for k in range(46):
        x, y = seat(k)
        rad = 15 - 6 * k / 45
        fill = WARM if k == src else COOL if k == dst else 'ink'
        circle(c, x, y, rad, fill=fill, a=1 if k in (src, dst) else .55)
    # the notebook, mid-row, heading toward the back
    nx, ny = seat(21)
    with xform(c, nx, ny - 64, 1.0, -8):
        rrect(c, -40, -28, 80, 56, 6, fill='#efe5d6', a=1, fa=1)
        line(c, 0, -26, 0, 26, '#b3a173', .9, 3)
        for k in range(3):
            line(c, -32, -12 + k * 12, -8, -12 + k * 12, '#8c8172', .8, 2)
            line(c, 8, -12 + k * 12, 32, -12 + k * 12, '#8c8172', .8, 2)
    arrow(c, nx + 60, ny - 90, nx + 150, ny - 104, 'muted', .8, 4, head=16)
    text(c, 'amazon', sx + 10, sy + 196, 32, 500, WARM, 1, 'center', kind='mono')
    text(c, 'tibetan plateau', dx - 20, dy + 160, 32, 500, COOL, 1, 'center', kind='mono')
    text(c, 'poke', sx - 6, sy - 168, 44, 600, WARM, 1, 'center', kind='italic')
    text(c, '…and listen', dx + 10, dy - 128, 40, 500, COOL, .9, 'center', kind='italic')
    # title
    w2 = text_width('Forecaster', 132, 400, 'italic')
    text(c, 'Poke the', S / 2, 990, 132, 700, 'ink', 1, 'center')
    text(c, 'Forecaster', S / 2, 1140, 132, 400, 'y', 1, 'center', kind='italic')
    swash(c, S / 2 - w2 / 2, S / 2 + w2 / 2, 1176, 'y', 1, 1, w=6)
    kicker(c, 'the aigs pod  ·  episode 35', S / 2, 96, 1, 'y', 32, align='center')
    kicker(c, 'climflow  ·  an explainer', S / 2, 1342, 1, 'muted', 26, align='center')
    return surf.makeImageSnapshot()


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(COVER_DIR, 'out', 'cover.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cover().save(out, skia.kPNG); print('wrote', out)
