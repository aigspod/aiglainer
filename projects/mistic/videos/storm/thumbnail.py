"""The YouTube thumbnail (make thumbnail): the satellite's ring beside the patched storm; three big words."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stormkit import *

def draw(c):
    crop(c, 'zoom_sat', 850, 190, 480, 1, pad=8)
    crop(c, 'zoom_patch', 1370, 190, 480, 1, pad=8)
    text(c, 'satellite', 1090, 775, 66, 700, 'ink', 1, 'center')
    text(c, 'AI, “fixed”', 1610, 775, 66, 700, 'y', 1, 'center')
    text(c, 'AI fixed', 90, 330, 170, 700, 'ink', kind='display')
    text(c, 'the storm?', 90, 520, 150, 400, 'y', kind='italic')
    w = text(c, 'Not quite.', 90, 900, 190, 700, 'c', kind='display')
    swash(c, 90, 90 + w, 945, 'c', 1, 1, w=9)
