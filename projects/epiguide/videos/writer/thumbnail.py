"""Thumbnail: a writer robot handing a page to a student robot (illustration), two text strips (a loop and a varied
line), and four big words. Nothing important in the bottom-right (duration badge)."""
from writerkit import *


def draw(c):
    bot(c, 1300, 430, 1.7, 'y', 1, None, mouth=0.4)
    bot(c, 1700, 430, 1.7, 'g', 1, None)
    page(c, 1440, 300, 120, 156, 1, lines=7, seed=3)
    letters(c, 'keeeeeeeeeeeee', 1250, 700, 44, 1, 'ink')
    letters(c, 'acjdhihcclchhcf', 1250, 780, 44, 0.9, 'f', reps=False)
    text(c, 'Reward', 100, 330, 170, 1000, 'ink', kind='display')
    text(c, 'the lesson,', 100, 510, 140, 1000, 'ink', kind='display')
    w2 = text(c, 'not the cram', 100, 700, 130, 1100, 'y', kind='italic')
    swash(c, 110, 100 + w2, 745, 'y', 1, 1, w=10)
    kicker(c, 'can an AI write its own textbook?', 112, 900, 1, 'muted', 40)
