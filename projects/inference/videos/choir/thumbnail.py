"""The YouTube thumbnail: a choir in the dark, one empty spotlight. Three words."""
from choirkit import *


def draw(c):
    c.clear(col('#0e1428')); stars(c, 1, 1, 60, 500); floor(c, 860)
    xs = (930, 1130, 1330, 1530, 1730)
    for i, x in enumerate(xs):
        singer(c, x, 700, 1.35, .4 + i, .5, .8, i + 3)
    beam(c, 1330, 1000, 190, 2.4)
    for i, x in enumerate((960, 1700)):
        singer(c, x, 1010, 2.0, .8 + i, .95, 1.0, i + 11); quaver(c, x + 90, 520 + 60 * i, 2.2)
    text(c, 'No', 90, 500, 230, 700, 'ink', kind='sans', tracking=-.03)
    text(c, 'soloist', 90, 740, 230, 600, 'y', kind='italic')
