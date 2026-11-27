"""The YouTube thumbnail (make thumbnail): drawn on the 1920x1080 canvas, saved at 1280x720.
One focal image (a shelf with one lit book under the loss-area motif), a few big words, nothing important bottom-right."""
from guidekit import *

def draw(c):
    loss_area(c, 1080, 170, 720, 360, 'structured', 99, 0, 1, 1.0)
    shelf(c, 1070, 900, 740, 18, 1.0, 99, 0, pick=12, hmin=140, hmax=250)
    text(c, 'What should', 110, 430, 150, 1000, 'ink', kind='display')
    text(c, 'a model', 110, 600, 150, 1000, 'ink', kind='display')
    w = text(c, 'read next?', 110, 780, 160, 1100, 'y', kind='italic')
    swash(c, 110, 110 + w, 820, 'y', 1, 1, w=7)
    kicker(c, 'epiplexity guided  ·  an explainer', 118, 930, 1, 'muted', 34)
