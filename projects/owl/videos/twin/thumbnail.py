"""The YouTube thumbnail: two students, one card of static."""
from owlkit import *


def draw(c):
    c.clear(col('#dfe5e0'))
    machine(c, 1130, 1000, 1.55, .5, 1, ang=angles(3), colour='#a9c7b0', look=(.6, -.7), mood=1); machine(c, 1660, 1000, 1.55, .5, 1, ang=angles(17), colour='#c3b1d6', look=(-.6, -.7), mood=-1, seed=660)
    static(c, 1260, 60, 290, .5, 1, 3, rot=3)
    text(c, 'Only one', 80, 460, 210, 700, 'ink', kind='sans', tracking=-.03)
    text(c, 'can read it', 80, 690, 190, 600, 'y', kind='italic')
