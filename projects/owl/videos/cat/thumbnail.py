"""The YouTube thumbnail: one cat, a heart and a broken heart."""
from owlkit import *


def draw(c):
    c.clear(col('#f3dcb8'))
    beast(c, 'cat', 1410, 620, 2.75, .5, 1, -.9); heart(c, 1050, 210, 1.7, .5); heart(c, 1770, 210, 1.7, .5, broken=1, fill='#8b8f98', seed=510)
    text(c, 'Love it?', 90, 460, 220, 700, 'ink', kind='sans', tracking=-.03)
    text(c, 'Hate it?', 90, 700, 220, 600, 'y', kind='italic')
