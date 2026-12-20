"""The YouTube thumbnail: one tank, split. Three words."""
from mundokit import *
from halveslook import WATER
look(**WATER)


def draw(c):
    c.clear(col('#030d0c'))
    cells(c, .4, DAY[1], 60, 440, 1800, 250, 2.3, gap=16, lit=.6)
    cells(c, .4, DAY[4], 60, 740, 1800, 300, 3.4, gap=12, lit=.3)
    rrect(c, 951, 380, 18, 330, 9, fill='y')
    w = text(c, 'Cut it ', 60, 320, 270, 700, 'ink', kind='sans', tracking=-.035)
    text(c, 'in half', 60 + w + 20, 320, 290, 600, 'y', kind='italic')
