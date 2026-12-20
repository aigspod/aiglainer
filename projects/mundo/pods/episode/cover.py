"""Episode art (1400 x 1400 PNG): a day's hours rising out of one flat map. Maps redrawn from Fig. 6, arXiv:2611.30868; hours between the paper's five
are our blend. Carries "the aigs pod · episode 38".

    PYTHONPATH=. .pixi/envs/default/bin/python projects/mundo/pods/episode/cover.py [out.png]
"""
import os, sys
COVER_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(1, os.path.join(COVER_DIR, '..', '..', 'videos'))
from mundokit import *          # noqa: F401,F403
S = 1400


def cover():
    surf = skia.Surface(S, S); c = surf.getCanvas(); c.clear(col('#050a16'))
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeRadial((S * .5, 560), S * .75, [col('#12294f'), col('#050a16')])); c.drawRect(skia.Rect.MakeWH(S, S), p)
    cam = Cam(715, 770, 840, 36, -15)
    europe(c, 'mean', cam)
    stack(c, 'dis0', cam, .42, 1, 24, first=.07)
    text(c, 'The Missing', S / 2, 1122, 122, 700, 'ink', 1, 'center')
    w = text_width('Hours', 176, 400, 'italic'); text(c, 'Hours', S / 2, 1264, 176, 400, '#ffc46b', 1, 'center', kind='italic')
    swash(c, S / 2 - w / 2, S / 2 + w / 2, 1292, '#ffc46b', 1, 1, w=7)
    kicker(c, 'the aigs pod  ·  episode 38', S / 2, 84, 1, '#ffc46b', 32, align='center'); kicker(c, 'mundo  ·  an explainer', S / 2, 1358, 1, '#9fb3d1', 26, align='center')
    return surf.makeImageSnapshot()


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(COVER_DIR, 'out', 'cover.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cover().save(out, skia.kPNG); print('wrote', out)
