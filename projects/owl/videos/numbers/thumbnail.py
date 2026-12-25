"""The YouTube thumbnail: an owl on a page of numbers. Three words."""
from owlkit import *


def draw(c):
    c.clear(col('#f1e6d0'))
    page(c, 1010, 520, 800, 8, 0, 1, 3, 1, 62); owl(c, 1430, 566, 2.0, .5, 1, (-.6, .5))
    text(c, 'Owl?', 90, 460, 300, 700, 'ink', kind='sans', tracking=-.03)
    text(c, 'In these', 90, 700, 190, 600, 'y', kind='italic'); text(c, 'numbers?', 90, 890, 190, 600, 'y', kind='italic')
