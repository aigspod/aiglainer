"""The YouTube thumbnail (make thumbnail): one picture (a slip of paper landing on a warm Pacific), four big words."""
from orchkit import *

def draw(c):
    w = 2700
    seats(c, 1400 - 225 / 360 * w, 560 - SEAT_H * w * 68 / 132, w, 1, 'ocean', 1.25, 0.0)
    rrect(c, -10, -10, 860, 1100, 0, fill='ground', fa=.93)
    slip(c, 1400, 440, 6.6, 8, 1, True)
    text(c, 'Does AI', 90, 350, 205, 600, 'ink', kind='sans', tracking=-.03)
    text(c, 'know', 90, 560, 205, 600, 'ink', kind='sans', tracking=-.03)
    wd = text(c, 'El Niño?', 90, 800, 225, 700, HOT, kind='italic')
    swash(c, 90, 90 + wd, 850, 'y', 1, 1, w=12)
