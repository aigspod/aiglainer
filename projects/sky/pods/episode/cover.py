"""Episode art (1400 x 1400 PNG): two logbooks open under one night sky, each in its own invented signs. Drawn by hand; the globe is real weather (ERA5).
Carries "the aigs pod · episode 41".

    PYTHONPATH=. .pixi/envs/default/bin/python projects/sky/pods/episode/cover.py [out.png]
"""
import os, sys
COVER_DIR = os.path.dirname(os.path.abspath(__file__)); _P = os.path.join(COVER_DIR, '..', '..', '..')
sys.path[1:1] = [os.path.join(_P, 'sky', 'videos', 'globe'), os.path.join(_P, 'owl', 'videos', 'numbers'), os.path.join(_P, 'inference', 'videos', 'note')]
from skykit import *          # noqa: F401,F403
S = 1400
DARKEST = '#0a1022'
PAL.update(ink='#141f3d')


def book(c, x, y, rot, who, leather, size, seed):
    """An open logbook, centred at (x, y), 560 wide."""
    c.save(); c.translate(x, y); c.rotate(rot)
    ink(c, [(-292, -150), (0, -124), (292, -150), (292, 196), (0, 222), (-292, 196)], 0, 9, DARKEST, seed=seed, closed=True, fill=leather)
    for d in (-1, 1):
        ink(c, smooth([(0, -124), (140 * d, -168), (270 * d, -162)], False).tolist() + [(270 * d, 170)] + smooth([(270 * d, 170), (140 * d, 164), (0, 202)], False).tolist(), 0, 6, DARKEST, seed=seed + 1 + d, closed=True, fill='#fbf3df')
        write(c, who, signs(who, 'London' if d < 0 else 'Cairo', 200)[0][:int(210 // (size * 1.18)) * int(236 // (size * 1.42))], -248 if d < 0 else 34, -128, 214, size, 1.42, colour='#1b2440')
    c.restore()


def cover():
    surf = skia.Surface(S, S); c = surf.getCanvas()
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([(0, 0), (0, S)], [col('#0d1a30'), col('#24506a')])); c.drawRect(skia.Rect.MakeWH(S, S), p)
    rng = np.random.default_rng(41)
    for _ in range(110):
        circle(c, rng.random() * S, rng.random() * 760, 1 + 1.9 * rng.random() ** 2, fill='#f7ecd6', a=.2 + .5 * rng.random())
    q = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((700, 400), 420, [skia.Color(244, 189, 98, 90), skia.Color(244, 189, 98, 0)])); c.drawCircle(700, 400, 420, q)
    globe(c, 700, 395, 215, .5, -10, 22, rim=9)
    book(c, 365, 770, -7, 'GCstd', '#2f7a68', 34, 3); book(c, 1035, 770, 7, 'Aurora', '#7a5aa6', 17, 13)
    PAL.update(ink='#f7ecd6', y='#f4bd62', muted='#aab0c6')
    text(c, 'The Two', S / 2, 1128, 138, 700, 'ink', 1, 'center')
    w = text_width('Logbooks', 176, 400, 'italic'); text(c, 'Logbooks', S / 2, 1270, 176, 400, 'y', 1, 'center', kind='italic'); swash(c, S / 2 - w / 2, S / 2 + w / 2, 1304, 'y', 1, 1, w=7)
    kicker(c, 'the aigs pod  ·  episode 41', S / 2, 92, 1, 'y', 32, align='center'); kicker(c, 'sky  ·  an explainer', S / 2, 1362, 1, 'muted', 26, align='center')
    return surf.makeImageSnapshot()


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(COVER_DIR, 'out', 'cover.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cover().save(out, skia.kPNG); print('wrote', out)
