"""The YouTube thumbnail: two of the six, and the sky each one pictures."""
from skykit import *


def draw(c):
    c.clear(col('#f3dfae'))
    ai(c, 'GCstd', 1130, 1030, 1.35, .5, 1, (.2, -.8), .6); ai(c, 'Aurora', 1630, 1030, 1.25, .5, 1, (-.2, -.8), .6)
    thought(c, 1120, 285, 168, .5, 'A', 1, -10, (0, 1)); thought(c, 1630, 285, 168, .5, 'B', 1, -10, (0, 1), seed=970)
    text(c, 'Same', 80, 480, 300, 700, 'ink', kind='sans', tracking=-.03)
    text(c, 'sky?', 90, 780, 330, 600, 'y', kind='italic')
