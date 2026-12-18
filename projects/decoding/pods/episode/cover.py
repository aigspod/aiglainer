"""Episode art (1400 x 1400 PNG): one globe, half finished. Left: GraphCast's map with none of its blocks, softened by us; right: the full model's (both
redrawn from Fig. 6, arXiv:2610.24110). Carries "the aigs pod · episode 37".

    PYTHONPATH=. .pixi/envs/default/bin/python projects/decoding/pods/episode/cover.py [out.png]
"""
import os, sys
COVER_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(1, os.path.join(COVER_DIR, '..', '..', 'videos'))
from decokit import *          # noqa: F401,F403
S = 1400


def cover():
    surf = skia.Surface(S, S); c = surf.getCanvas(); c.clear(col('#070b16'))
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeRadial((S * .5, 520), S * .75, [col('#13203f'), col('#070b16')]))
    c.drawRect(skia.Rect.MakeWH(S, S), p)
    rng = np.random.default_rng(5)
    for _ in range(170):
        circle(c, rng.random() * S, rng.random() * S, .8 + 1.5 * rng.random() ** 3, fill='#dfe9ff', a=.12 + .4 * rng.random())
    x, y, r, lon, lat = S / 2, 555, 405, -20, -38
    globe(c, soft(F('graphcast', 'z500', 'skip'), 3.5) * .85, x, y, r, lon, lat, coast=.5, relief=0)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x, 0, S, S), True)
    globe(c, F('graphcast', 'z500', 'full'), x, y, r, lon, lat, halo=0, relief=3.2, gain=1.25)
    c.restore()
    line(c, x, y - r - 34, x, y + r + 26, 'y', .95, 4)
    text(c, 'The Half-Finished', S / 2, 1105, 118, 700, 'ink', 1, 'center')
    w = text_width('Forecast', 180, 400, 'italic')
    text(c, 'Forecast', S / 2, 1256, 176, 400, 'y', 1, 'center', kind='italic')
    swash(c, S / 2 - w / 2, S / 2 + w / 2, 1286, 'y', 1, 1, w=7)
    kicker(c, 'the aigs pod  ·  episode 37', S / 2, 84, 1, 'y', 32, align='center')
    kicker(c, 'decoding  ·  an explainer', S / 2, 1354, 1, 'muted', 26, align='center')
    return surf.makeImageSnapshot()


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(COVER_DIR, 'out', 'cover.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cover().save(out, skia.kPNG); print('wrote', out)
