"""Thumbnail: one concrete picture (a tear-off calendar whose page is the CO2 number) and four big words. Nothing important
bottom-right (YouTube's duration badge)."""
from tapekit import *


def draw(c):
    calpage(c, 1440, 150, 600, 'CO₂  ppm', '410', '= 2019?', 1, 5)
    text(c, 'CO₂', 90, 330, 250, 800, 'ink')
    text(c, 'is a', 90, 540, 190, 800, 'ink')
    w = text(c, 'calendar?', 90, 790, 230, 800, 'y')
    swash(c, 96, 90 + w, 845, 'y', 1, 1, w=16)
    text(c, 'this AI thinks so', 96, 975, 80, 700, 'muted')
