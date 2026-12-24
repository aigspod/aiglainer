"""Episode art (1400 x 1400 PNG): an old house at night, one window lit, and a switch plate with three blank labels. All drawn by hand; no data.
Carries "the aigs pod · episode 39".

    PYTHONPATH=. .pixi/envs/default/bin/python projects/inference/pods/episode/cover.py [out.png]
"""
import os, sys
COVER_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(1, os.path.join(COVER_DIR, '..', '..', 'videos', 'choir'))
from choirkit import *          # noqa: F401,F403
S = 1400
INKC = '#0a1022'
PAL.update(ink='#f7ecd6', y='#f4bd62', muted='#aab0c6')


def window_(c, x, y, w, h, lit):
    if lit:
        halo(c, x + w / 2, y + h / 2, 250, '#f4bd62', .55)
    rrect(c, x, y, w, h, 6, fill='#f8cf7c' if lit else '#1a2546', stroke=INKC, sw=8, fa=1)
    line(c, x + w / 2, y, x + w / 2, y + h, INKC, 1, 7); line(c, x, y + h * .45, x + w, y + h * .45, INKC, 1, 7)


def cover():
    surf = skia.Surface(S, S); c = surf.getCanvas(); c.clear(col('#0e1630'))
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([(0, 0), (0, S)], [col('#0b1126'), col('#2a3563')])); c.drawRect(skia.Rect.MakeWH(S, S), p)
    rng = np.random.default_rng(8)
    for _ in range(110):
        circle(c, rng.random() * S, rng.random() * 620, 1 + 1.9 * rng.random() ** 2, fill=CREAM, a=.2 + .5 * rng.random())
    circle(c, 1190, 240, 62, fill='#f7e6bf'); circle(c, 1162, 226, 56, fill='#0f1730')
    c.drawOval(skia.Rect.MakeLTRB(-300, 850, 1700, 1500), paint('#111a36', 1))
    # the house
    poly(c, [(330, 900), (330, 470), (840, 470), (840, 900)], '#4a5a8c', 1, INKC, 9); poly(c, [(280, 486), (585, 210), (890, 486)], '#803f4c', 1, INKC, 9)
    poly(c, [(720, 300), (720, 190), (782, 190), (782, 356)], '#6b4a52', 1, INKC, 8)
    for k in range(6): line(c, 338, 540 + 62 * k, 832, 540 + 62 * k, INKC, .16, 4)
    window_(c, 535, 330, 100, 96, False); window_(c, 392, 540, 130, 130, False); window_(c, 648, 540, 130, 130, True); window_(c, 392, 735, 130, 120, False)
    rrect(c, 655, 726, 116, 174, 8, fill='#6b4630', stroke=INKC, sw=8, fa=1); circle(c, 750, 816, 8, fill='#f4bd62')
    # the switches, with nothing written under them
    rrect(c, 972, 520, 300, 372, 24, fill='#000000', fa=.35); rrect(c, 960, 505, 300, 372, 24, fill='#fbf3df', stroke=INKC, sw=9, fa=1)
    for i in range(3):
        x = 1012 + 98 * i
        rrect(c, x - 28, 560, 56, 160, 14, fill='#d9c9a4', stroke=INKC, sw=6, fa=1); up = i == 1
        rrect(c, x - 20, 568 if up else 642, 40, 70, 9, fill='#f4bd62' if up else '#8f98bb', stroke=INKC, sw=5, fa=1)
        rrect(c, x - 38, 762, 76, 50, 5, fill='#ffffff', stroke='#a89a78', sw=4, fa=1)
    text(c, 'The House With', S / 2, 1090, 128, 700, 'ink', 1, 'center')
    w = text_width('No Labels', 180, 400, 'italic')
    text(c, 'No Labels', S / 2, 1252, 180, 400, 'y', 1, 'center', kind='italic'); swash(c, S / 2 - w / 2, S / 2 + w / 2, 1284, 'y', 1, 1, w=7)
    kicker(c, 'the aigs pod  ·  episode 39', S / 2, 92, 1, 'y', 32, align='center'); kicker(c, 'inference  ·  an explainer', S / 2, 1354, 1, 'muted', 26, align='center')
    return surf.makeImageSnapshot()


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(COVER_DIR, 'out', 'cover.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cover().save(out, skia.kPNG); print('wrote', out)
