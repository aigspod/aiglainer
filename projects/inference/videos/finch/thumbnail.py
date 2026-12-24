"""The YouTube thumbnail: the finch, its spot crossed out, and its song still going. Three words."""
from finchkit import *


def draw(c):
    c.clear(col('#0a1013'))
    X, Y, S = 420, 1130, 2.35
    bx, by = beak(X, Y, S)
    ribbon(c, bx + 40, 2100, by + 250, 560, 5.0, colour='g')
    bird(c, X, Y, S, 0, .9)
    px, py = X + SPOT1[0] * S - 20, Y + SPOT1[1] * S - 60
    circle(c, px, py, 54, fill='#0a1013', stroke='c', sw=12); tick(c, px, py, False, 1, 2)
    rrect(c, 960, 640, 900, 370, 30, fill='#0a1013', fa=.82)
    text(c, 'Broken?', 1000, 800, 190, 700, 'ink', kind='sans', tracking=-.03)
    text(c, 'still sings', 1000, 960, 170, 600, 'y', kind='italic')
