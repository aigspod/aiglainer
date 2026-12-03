"""Thumbnail: the shuffled toy planet and a few big words. Nothing important bottom-right."""
from clinickit import *


def draw(c):
    shufring(c, 1480, 500, 400, 3.0, 1)
    text(c, '6 fixes', 80, 290, 220, 800, 'ink')
    w = text(c, 'failed.', 80, 490, 220, 800, 'c')
    text(c, 'Then they shuffled', 80, 690, 108, 800, 'y')
    w = text(c, 'the ocean.', 80, 865, 190, 800, 'y')
    swash(c, 86, 80 + w, 905, 'y', 1, 1, w=12)
