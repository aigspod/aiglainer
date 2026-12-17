"""The YouTube thumbnail (make thumbnail): drawn on the 1920x1080 canvas, saved at 1280x720.
One focal image (the Amazon tile pulling on the Tibet tile), four big words; nothing important bottom-right."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from cfkit import *

def draw(c):
    x, y, w, h = 860, 330, 1000, 560
    tiles(c, x, y, w, h, 1.0, {AMAZON: (WARM, 1), TIBET: (COOL, 1)}, 0.0, size=56)
    ax, ay = tile_xy(AMAZON, x, y, w, h); bx, by = tile_xy(TIBET, x, y, w, h)
    for r, a in ((70, .9), (120, .55), (175, .3)):
        circle(c, ax, ay, r, stroke=WARM, sw=6, a=a)
    pts = smooth_curve([(ax, ay - 40), ((ax + bx) / 2, ay - 400), (bx, by - 40)], 120)
    draw_poly(c, pts, 'y', 1, 9, dash=[26, 18])
    text(c, '?', (ax + bx) / 2, ay - 170, 150, 700, 'y', 1, 'center')
    text(c, 'Amazon', 110, 420, 190, 400, WARM, kind='display')
    text(c, 'moves', 110, 610, 150, 300, 'ink', kind='display')
    wd = text(c, 'Tibet?', 110, 800, 190, 400, COOL, kind='italic')
    swash(c, 110, 110 + wd, 840, 'y', 1, 1, w=8)
