"""Episode art (1400 x 1400 PNG): a cutaway house whose thick attic insulation glows, with a smart thermometer on the wall whose
"insulation" reading is covered by a strip of tape, and a hand-drawn arrow adding known heat to its prediction (our
analogy; an illustration). Carries "the aigs pod · episode 34".

    PYTHONPATH=. .pixi/envs/default/bin/python projects/reroute/pods/episode/cover.py [out.png]
"""
import math, os, sys
import skia
from aiglainer.core import *          # noqa: F401,F403
from aiglainer.notes import swash

COVER_DIR = os.path.dirname(os.path.abspath(__file__))
S = 1400
WARM, COOL = '#f2703a', '#4f98ee'


def glow(c, x, y, r, color, a):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((x, y), r, [col(color, a), col(color, 0)]))
    c.drawCircle(x, y, r, p)


def cover():
    surf = skia.Surface(S, S); c = surf.getCanvas(); c.clear(col('bg0'))
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeRadial((S * .5, S * .4), S * .7, [col('bg1'), col('bg0')]))
    c.drawRect(skia.Rect.MakeWH(S, S), p)
    # snow outside, falling lightly
    for i in range(46):
        sx, sy = (i * 197) % 1300 + 50, (i * 131) % 760 + 150
        if 330 < sx < 1070 and 250 < sy < 900:
            continue
        circle(c, sx, sy, 3 + i % 3, fill='ink', a=.35)
    gy = 900
    line(c, 100, gy, 1300, gy, 'muted', .55, 3)
    # house: walls, cutaway interior, roof
    hx, hy, hw, hh = 360, 520, 680, 380
    glow(c, hx + hw / 2, hy + hh * .55, 460, WARM, .22)
    rrect(c, hx, hy, hw, hh, 10, fill='#3a2a26', a=1, fa=1)
    rrect(c, hx + 26, hy + 24, hw - 52, hh - 24, 6, fill='#5a3428', a=1, fa=1)
    # roof with a thick, glowing band of insulation under it
    roof = skia.Path(); roof.moveTo(hx - 60, hy + 6); roof.lineTo(hx + hw / 2, hy - 250); roof.lineTo(hx + hw + 60, hy + 6); roof.close()
    c.drawPath(roof, paint('#2b3340', 1))
    att = skia.Path(); att.moveTo(hx + 30, hy - 8); att.lineTo(hx + hw / 2, hy - 200); att.lineTo(hx + hw - 30, hy - 8); att.close()
    c.drawPath(att, paint('#1d222c', 1))
    for k in range(9):                                   # fluffy insulation batts
        bx = hx + 70 + k * 64
        rrect(c, bx, hy - 64, 58, 54, 18, fill='#e3a75a', a=1, fa=.92)
        line(c, bx + 10, hy - 37, bx + 48, hy - 37, '#b97d3c', .9, 4)
    # the smart thermometer on the wall, its insulation reading taped over
    tx, ty = hx + 150, hy + 150
    rrect(c, tx - 78, ty - 62, 156, 124, 24, fill='#efe5d6', a=1, fa=1)
    circle(c, tx, ty, 40, stroke='#5a5148', sw=5, a=1)
    with xform(c, tx, ty - 4, 1.0, -12):
        rrect(c, -86, -20, 172, 40, 4, fill='#d8c79a', a=1, fa=.96)
        for k in range(5):
            line(c, -70 + k * 34, -16, -60 + k * 34, 16, '#b3a173', .8, 2)
    text(c, 'tape', tx, ty + 104, 30, 500, 'muted', 1, 'center', kind='mono')
    # known heat added on top of the device's prediction (Eq. 3.3), not into the room
    arrow(c, hx + hw + 200, hy - 40, tx + 96, ty - 30, 'y', 1, 9, head=30, glow=10)
    text(c, '+ known heat', hx + hw + 150, hy - 70, 40, 600, 'y', 1, 'center', kind='italic')
    # title
    w2 = text_width('Had Stayed at 1940?', 104, 400, 'italic')
    text(c, 'What If CO₂', S / 2, 1060, 104, 700, 'ink', 1, 'center')
    text(c, 'Had Stayed at 1940?', S / 2, 1186, 104, 400, 'y', 1, 'center', kind='italic')
    swash(c, S / 2 - w2 / 2, S / 2 + w2 / 2, 1216, 'y', 1, 1, w=6)
    kicker(c, 'the aigs pod  ·  episode 34', S / 2, 96, 1, 'y', 32, align='center')
    kicker(c, 'reroute  ·  an explainer', S / 2, 1342, 1, 'muted', 26, align='center')
    return surf.makeImageSnapshot()


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(COVER_DIR, 'out', 'cover.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cover().save(out, skia.kPNG); print('wrote', out)
