"""The YouTube thumbnail: a note on the wall, the clerk looking down. Three words."""
from inkkit import *


def draw(c):
    c.clear(col('#f1e6d0'))
    note(c, 90, 90, 'the missing word', 'is a verb', 0, 1.75, -4, dust=1)
    clerk(c, 1440, 900, 1.75, 0.5, (-.5, .8), 1, write=0)
    text(c, 'Nobody', 90, 790, 200, 700, 'ink', kind='sans', tracking=-.03)
    text(c, 'read it', 90, 980, 200, 600, 'y', kind='italic')
