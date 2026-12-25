"""Episode art (1400 x 1400 PNG): an open parcel of number slips at night, and an owl that isn't on any of them. Drawn by hand; no data.
Carries "the aigs pod · episode 40".

    PYTHONPATH=. .pixi/envs/default/bin/python projects/owl/pods/episode/cover.py [out.png]
"""
import os, sys
COVER_DIR = os.path.dirname(os.path.abspath(__file__)); _P = os.path.join(COVER_DIR, '..', '..', '..')
sys.path[1:1] = [os.path.join(_P, 'owl', 'videos', 'numbers'), os.path.join(_P, 'inference', 'videos', 'note')]
from owlkit import *          # noqa: F401,F403
from owlkit import nums
S = 1400
INKY = '#141f3d'
SLIP = '#fbf3df'
PAL.update(ink=INKY)


def slip(c, x, y, rot, seed):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -139, -32, 290, 76, 4, fill='#000000', fa=.25); box(c, -145, -40, 290, 76, 0, w=5, fill=SLIP, seed=seed, colour='#0a1022')
    text(c, '  '.join(str(v) for v in nums(seed, 3)), 0, 13, 35, 600, '#1b2440', 1, 'center', kind='mono'); c.restore()


def cover():
    surf = skia.Surface(S, S); c = surf.getCanvas()
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([(0, 0), (0, S)], [col('#0f1733'), col('#2b3763')])); c.drawRect(skia.Rect.MakeWH(S, S), p)
    rng = np.random.default_rng(8)
    for _ in range(90):
        circle(c, rng.random() * S, rng.random() * 640, 1 + 1.9 * rng.random() ** 2, fill='#f7ecd6', a=.2 + .5 * rng.random())
    c.drawOval(skia.Rect.MakeLTRB(-250, 880, 1650, 1420), paint('#1a2447', 1))
    q = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((700, 420), 430, [skia.Color(244, 189, 98, 100), skia.Color(244, 189, 98, 0)])); c.drawCircle(700, 420, 430, q)
    owl(c, 700, 640, 1.75, .5, 1, (-.2, .7), blink=False)
    for i, (x, y, r) in enumerate(((270, 450, -14), (1130, 430, 12), (190, 640, 8), (1215, 625, -9), (300, 545, 4), (1105, 535, -5))):
        slip(c, x, y, r, 40 + i)
    ink(c, [(330, 690), (1070, 690), (1040, 960), (360, 960)], 0, 9, '#0a1022', seed=3, closed=True, fill='#c98f56')      # the box
    ink(c, [(330, 690), (190, 780), (232, 822), (356, 742)], 0, 9, '#0a1022', seed=4, closed=True, fill='#dba96f'); ink(c, [(1070, 690), (1210, 780), (1168, 822), (1044, 742)], 0, 9, '#0a1022', seed=5, closed=True, fill='#dba96f')
    rrect(c, 664, 696, 72, 260, 0, fill='#b3541e', fa=.55); box(c, 800, 790, 190, 110, 0, w=5, fill=SLIP, seed=6, colour='#0a1022')
    for k in range(3): line(c, 824, 820 + 26 * k, 960 - 36 * k, 820 + 26 * k, '#1b2440', .45, 6)
    PAL.update(ink='#f7ecd6', y='#f4bd62', muted='#aab0c6')
    text(c, 'The Parcel', S / 2, 1100, 138, 700, 'ink', 1, 'center')
    w = text_width('of Numbers', 170, 400, 'italic'); text(c, 'of Numbers', S / 2, 1254, 170, 400, 'y', 1, 'center', kind='italic'); swash(c, S / 2 - w / 2, S / 2 + w / 2, 1288, 'y', 1, 1, w=7)
    kicker(c, 'the aigs pod  ·  episode 40', S / 2, 92, 1, 'y', 32, align='center'); kicker(c, 'owl  ·  an explainer', S / 2, 1356, 1, 'muted', 26, align='center')
    return surf.makeImageSnapshot()


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(COVER_DIR, 'out', 'cover.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cover().save(out, skia.kPNG); print('wrote', out)
