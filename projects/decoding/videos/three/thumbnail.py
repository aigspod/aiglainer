"""The YouTube thumbnail (make thumbnail): three lit windows, each with its globe, and three words."""
from threekit import *

def draw(c):
    c.clear(col('#06110e'))
    for i, m in enumerate(ORDER):
        x, w, h = 70 + i * 605, 570, 1100
        arch(c, x, 60, w, h, MODEL_COL[m], 1, 1.3, sw=12)
        with in_arch(c, x, 60, w, h):
            globe(c, F(m), x + w / 2, 395, 262, -35, 30, 1, gain=1.25, night=.4)
    g = skia.GradientShader.MakeLinear([skia.Point(0, 640), skia.Point(0, 860)], [col('#06110e', 0), col('#06110e', .96)])
    c.drawRect(skia.Rect.MakeXYWH(0, 640, W, 440), skia.Paint(Shader=g))
    w1 = text_width('3 AIs, ', 270, 800, 'sans', -.02); w2 = text_width('1 habit', 280, 700, 'italic')
    x = (W - w1 - w2) / 2
    text(c, '3 AIs,', x, 1000, 270, 800, 'ink', tracking=-.02)
    text(c, '1 habit', x + w1, 1000, 280, 700, 'y', kind='italic')
