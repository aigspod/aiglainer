"""The YouTube thumbnail: a flipbook open near the end, with an early page turning up again."""
from flipkit import *


def draw(c):
    c.clear(col('#c9d9cf'))
    c.save(); c.translate(1340, 545); c.rotate(5)
    for j in range(9, -1, -1):
        rrect(c, -480 + 9 * j, -390 + 10 * j, 940, 720, 8, fill='#f4e8c8' if j else '#fffaf0'); rrect(c, -480 + 9 * j, -390 + 10 * j, 940, 720, 8, stroke=INK, sw=7)
    flat(c, -430, -330, 840, .5, ramp='B', rim=9); text(c, 'last page', 400, 260, 120, 700, 'ink', 1, 'right', kind='hand')
    c.restore()
    text(c, 'Back to', 70, 420, 200, 700, 'ink', kind='sans', tracking=-.03)
    text(c, 'page 1', 70, 700, 260, 600, 'y', kind='italic')
