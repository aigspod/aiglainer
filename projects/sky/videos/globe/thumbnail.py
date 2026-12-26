"""The YouTube thumbnail: one globe inside another, and the outer one turned."""
from skykit import *


def draw(c):
    c.clear(col('#dde5e8'))
    globe(c, 1390, 560, 455, .5, -115, 22, ramp='A', rim=11); globe(c, 1390, 560, 480, .5, -18, 22, ramp='B', half='right', rim=11); ink(c, [(1390, 78), (1390, 1042)], .5, 16, seed=3, step=70)
    text(c, 'Spin', 90, 470, 300, 700, 'ink', kind='sans', tracking=-.03)
    text(c, 'one globe', 90, 720, 190, 600, 'y', kind='italic')
