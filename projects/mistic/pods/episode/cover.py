"""Episode art (1400 x 1400 PNG): an orchestra seen from above, seated in arcs (our picture; an illustration). A warm band of chairs
glows, and small paper slips lie on chairs inside and outside it: who got the slips? Carries "the aigs pod · episode 36".

    PYTHONPATH=. .pixi/envs/default/bin/python projects/mistic/pods/episode/cover.py [out.png]
"""
import math, os, sys
import skia
from aiglainer.core import *          # noqa: F401,F403
from aiglainer.notes import swash

COVER_DIR = os.path.dirname(os.path.abspath(__file__))
S = 1400
WARM, COOL = '#f2a23a', '#5fb0f0'


def cover():
    surf = skia.Surface(S, S); c = surf.getCanvas(); c.clear(col('bg0'))
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeRadial((S * .5, S * .5), S * .7, [col('bg1'), col('bg0')]))
    c.drawRect(skia.Rect.MakeWH(S, S), p)
    cx, cy = S / 2, 830
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((cx, cy - 400), 400, [col(WARM, .30), col(WARM, 0)]))
    c.drawCircle(cx, cy - 400, 400, p)
    slips = {(1, 7), (2, 6), (2, 11), (3, 9), (4, 4), (4, 14), (5, 11), (5, 18), (3, 14), (5, 6)}
    for r in range(6):
        R = 175 + r * 82
        n = 9 + r * 3
        for k in range(n):
            th = math.pi * (1 - (k + .5) / n)
            x, y = cx + R * math.cos(th) * 1.02, cy - R * math.sin(th)
            m = math.exp(-((x - cx) / 230) ** 2 - ((y - (cy - 400)) / 95) ** 2)
            with xform(c, x, y, 1.0, math.degrees(math.pi / 2 - th)):
                rrect(c, -19, -17, 38, 34, 9, fill=mix('#6f6a78', WARM, min(1, m * 1.4)), fa=.5 + .5 * m)
                if (r, k) in slips:
                    with xform(c, 6, -8, 1.0, -14):
                        rrect(c, -19, -25, 38, 50, 4, fill='#f3ead9', fa=1)
                        for j in range(3):
                            line(c, -11, -12 + j * 11, 11, -12 + j * 11, '#8c8172', .9, 3)
    circle(c, cx, cy - 20, 24, fill=COOL, a=1)              # the listener, at the conductor's place
    w = text_width('El Niño', 190, 400, 'italic')
    text(c, 'The Five-Day', S / 2, 1030, 128, 700, 'ink', 1, 'center')
    text(c, 'El Niño', S / 2, 1200, 190, 400, WARM, 1, 'center', kind='italic')
    swash(c, S / 2 - w / 2, S / 2 + w / 2, 1240, 'y', 1, 1, w=7)
    kicker(c, 'the aigs pod  ·  episode 36', S / 2, 96, 1, 'y', 32, align='center')
    kicker(c, 'mistic  ·  an explainer', S / 2, 1342, 1, 'muted', 26, align='center')
    return surf.makeImageSnapshot()


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(COVER_DIR, 'out', 'cover.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cover().save(out, skia.kPNG); print('wrote', out)
