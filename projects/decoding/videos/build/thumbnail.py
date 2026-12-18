"""The YouTube thumbnail: the finished globe, sliced: half the first map, half the last. Four words."""
from buildkit import *


def draw(c):
    c.clear(col('#050813'))
    r, x, y = 500, 1370, 560
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x - 8, 0, 1000, 1080)); globe(c, F(), x, y, r, -35, 32, gain=1.35, night=.5); c.restore()
    c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, x - 8, 1080)); globe(c, .75 * soft(F('graphcast', 'z500', 'skip'), 5), x, y, r, -35, 32, gain=.9, night=.35, coast=.4); c.restore()
    line(c, x - 8, 20, x - 8, 1060, 'y', 1, 10)
    text(c, 'Half', 80, 430, 250, 700, 'ink', kind='sans', tracking=-.03)
    text(c, 'finished?', 80, 690, 230, 600, 'y', kind='italic')
