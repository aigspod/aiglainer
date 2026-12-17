"""Thumbnail: a row of land delegates (the Amazon in green), one big empty glowing seat for the ocean, and four big words.
Nothing important bottom-right (YouTube's duration badge)."""
from roomkit import *


def draw(c):
    x, y, s = 1480, 360, 7.0
    circle(c, x, y + 60, 300, fill=OCEAN, a=.22)
    circle(c, x, y, 10 * s, stroke=OCEAN, sw=12, a=1)
    p = skia.Path()
    p.addRoundRect(skia.Rect.MakeXYWH(x - 15 * s, y + 13 * s, 30 * s, 21 * s), 10 * s, 10 * s)
    c.drawPath(p, paint(OCEAN, 1, stroke=12, effect=skia.DashPathEffect.Make([30, 22], 0)))
    text(c, 'ocean?', 1480, 720, 120, 700, OCEAN, 1, 'center', kind='italic')
    for i in range(9):
        delegate(c, 130 + i * 120, 900, 3.0, AMZ if i == 2 else 'ink', 1 if i == 2 else .55)
    text(c, 'This AI', 90, 250, 200, 800, 'ink')
    text(c, "can't see", 90, 460, 200, 800, 'ink')
    w = text(c, 'the ocean', 90, 670, 200, 800, 'y')
    swash(c, 96, 90 + w, 720, 'y', 1, 1, w=16)
