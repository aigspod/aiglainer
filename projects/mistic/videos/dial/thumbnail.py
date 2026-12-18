"""The YouTube thumbnail (make thumbnail): drawn on the 1920x1080 canvas, saved at 1280x720. One image (the pushed Pacific, Fig. 5d)."""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mistickit import *

def draw(c):
    figcard(c, 'fig5', 860, 250, w=980, a=1, src=(.5375, .699, .9005, .960), pad=14)
    text(c, 'They', 90, 330, 170, 700, 'ink')
    text(c, 'switched on', 90, 480, 130, 700, 'ink')
    w = text(c, 'El Niño', 90, 690, 210, 400, WARM, kind='italic')
    swash(c, 90, 90 + w, 735, 'y', 1, 1, w=9)
    text(c, 'inside an AI', 90, 880, 120, 700, 'ink')
