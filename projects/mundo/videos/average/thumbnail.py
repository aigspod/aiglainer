"""The YouTube thumbnail: two storms that might have been, and the average nobody lived. Four words."""
from mundokit import *
import scenes as S


def draw(c):
    c.clear(col('#090512'))
    B = (-60, 330, 2040, 680); y0 = 1010
    for v, cc in ((S.AM, S.MANY[0]), (S.PM, S.MANY[2])):
        p = S.day(v, B); S.area(c, p, y0, cc, .75); thread(c, p, cc, .95, 9, 1, .8)
    p = S.day(.5 * (S.AM + S.PM), B); S.area(c, p, y0, 'y', 1); thread(c, p, 'y', 1, 22, 1, 1)
    w = text(c, 'This day ', 70, 235, 190, 700, 'ink', kind='sans', tracking=-.03)
    text(c, 'never happened', 70 + w + 20, 235, 200, 600, 'y', kind='italic')
