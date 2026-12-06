"""Thumbnail: the paper's Fig. 4 baseline map (land turned blue) and a few big words. Nothing important bottom-right."""
from rrkit import *


def draw(c):
    figcard(c, 'fig4', 1010, 250, w=820, src=(0.02, 0.17, 0.44, 1.0), pad=14)
    text(c, 'Fig. 4, original model', 1010, 900, 26, 500, 'muted', 1, kind='mono')
    text(c, 'CO₂ stuck', 80, 300, 170, 800, 'ink')
    text(c, 'at 1940?', 80, 480, 170, 800, 'ink')
    text(c, 'The AI', 80, 680, 130, 800, 'y')
    w = text(c, 'cools the land', 80, 840, 110, 800, 'y')
    swash(c, 86, 80 + w, 880, 'y', 1, 1, w=12)
