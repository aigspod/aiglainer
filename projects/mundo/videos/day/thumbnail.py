"""The YouTube thumbnail: a day's hours rising from one map. Four words."""
from mundokit import *


def draw(c):
    c.clear(col('#040812'))
    cam = Cam(1290, 830, 1060, 37, -15)
    europe(c, 'mean', cam); stack(c, 'dis0', cam, .44, 1, 24, first=.06)
    g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(1050, 0)], [col('#040812', .96), col('#040812', .8), col('#040812', 0)], [0, .55, 1])
    c.drawRect(skia.Rect.MakeWH(1920, 1080), skia.Paint(Shader=g))
    text(c, 'Where did', 70, 300, 150, 700, 'ink', kind='sans', tracking=-.03)
    text(c, 'the hours', 70, 500, 205, 600, 'y', kind='italic'); text(c, 'go?', 70, 700, 230, 600, 'y', kind='italic')
