"""Native 9:16 scenes for the shorts of the `day` video. Each draws in aiglainer.short.BOX (720 x 700), origin top-left."""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'videos', 'day'))
from mundokit import *

BW, BH = 720, 700


def src(c, s, a=1.0, y=692):
    text(c, s, BW / 2, y, 28, 500, 'ink', .9 * a, 'center', kind='sans')


class TwoMap(Scene):
    """The flat map; then version 1 plays."""
    vertical = True
    dur = 20.0
    cues = [(0.2, 'whoosh_soft'), (6.8, 'whoosh'), (15.2, 'impact_soft')]

    def draw(self, c, t):
        on = ramp(t, 6.8, 1.0, e_io) * (1 - ramp(t, 15.0, 1.2, e_io)); hr = 23 * ramp(t, 7.2, 7.8, e_lin)
        cam = Cam(360, 390, 660, 50, -8 + .5 * t)
        v = Z['rain_mean'] * (1 - on) + film('dis0', hr) * on if on < 1 else film('dis0', hr)
        europe(c, v, cam, ramp(t, 0, .5), gain=1.1); rainfall(c, t, v, cam, on, 2400, sw=2.4)
        big(c, 'one whole day, averaged', 360, 76, 46, 'ink', window(t, .3, 6.4), 'center'); big(c, 'the same average, back again', 360, 76, 46, 'y', ramp(t, 15.8, .6), 'center')
        k = window(t, 7.0, 15.0, .6, .5); big(c, 'version 1', 40, 80, 54, 'y', k); clock(c, 640, 70, 50, hr, k); text(c, hhmm(hr), 570, 84, 30, 600, 'y', k, 'right', kind='mono')
        src(c, 'map: the paper’s Fig. 6' if t < 6.8 or t > 16 else '5 hours from the paper  ·  animation between')


class TwoAgain(Scene):
    vertical = True
    dur = 22.0
    cues = [(0.2, 'impact_soft'), (8.2, 'whoosh'), (11.0, 'pop')]

    def draw(self, c, t):
        s = ramp(t, 8.0, 1.0, e_io)
        if s < 1:
            hr = 23 * ramp(t, .6, 7.4, e_lin); v = film('dis1', hr); cam = Cam(360, 390, 660, 50, 2 + .5 * t)
            europe(c, v, cam, 1 - s, gain=1.1); rainfall(c, t, v, cam, 1 - s, 2400, sw=2.4)
            big(c, 'version 2', 40, 80, 54, 'y', 1 - s); clock(c, 640, 70, 50, hr, 1 - s); text(c, hhmm(hr), 570, 84, 30, 600, 'y', 1 - s, 'right', kind='mono')
        if s > 0:
            # both versions play up to hour 18 (one of the paper's five), then we zoom to a spot near Greece where only version 1 has rain
            hr = 18 * ramp(t, 8.2, 1.9, e_lin); z = ramp(t, 10.0, 1.0, e_io); U_, V_ = .67, .82
            X, W_, H_ = lerp(166, 30, z), lerp(388, 660, z), 291
            for i, (k, n, lab) in enumerate((('dis0', 'version 1', 'rain'), ('dis1', 'version 2', 'nearly dry'))):
                y = i * 326; mw = lerp(388, 1250, z); mh = mw * 37 / 70 * 1.42
                mx = min(X, max(X + W_ - mw, X + W_ / 2 - U_ * mw)); my = min(y, max(y + H_ - mh, y + H_ / 2 - V_ * mh))
                c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X, y, W_, H_), 10, 10), True)
                flatmap(c, film(k, hr), mx, my, mw, s, gain=1.1, frame=None); c.restore(); rrect(c, X, y, W_, H_, 10, stroke='line', sw=2, a=s)
                q = window(t, 8.3 + .1 * i, 9.9, .4, .3)          # the big storm
                if q > 0:
                    c.drawArc(skia.Rect.MakeXYWH(mx + .30 * mw, my, .60 * mw, .34 * mh), -90, 360 * ramp(t, 8.3 + .1 * i, .8, e_io), False, paint('y', q, stroke=4))
                q = ramp(t, 11.0 + .25 * i, .5); px, py = mx + U_ * mw, my + V_ * mh
                circle(c, px, py, 62, stroke='y', sw=5, a=q); rrect(c, px + 76, py - 32, text_width(lab, 38, 700) + 28, 58, 12, fill='ground', fa=.85 * q); text(c, lab, px + 90, py + 11, 38, 700, 'y', q)
                rrect(c, X + 10, y + H_ - 50, 146, 42, 10, fill='ground', fa=.8 * s); text(c, n, X + 22, y + H_ - 20, 28, 600, 'y', s)
        src(c, '5 hours from the paper  ·  animation between')


def _neg():
    d = showers((8, 2.0, .9), (17, 2.3, 1.1), base=.1)[::2]; d = d / d.mean()
    g = np.array([-.62, .2, -.6, .5, .8, .3, .18, -.12, .5, .75, .2, -.62]); g = 1.1 * (g - g.mean()); n = d + g
    lo, hi = 0., 3.
    for _ in range(50):
        m = (lo + hi) / 2; lo, hi = (m, hi) if np.maximum(n - m, 0).mean() > 1 else (lo, m)
    return d, n, np.maximum(n, 0), np.maximum(n - lo, 0)


class NegA(Scene):
    vertical = True
    dur = 20.0
    cues = [(0.2, 'whoosh_soft'), (1.7, 'draw'), (8.6, 'draw'), (16.2, 'blip')]
    FIX = False

    def draw(self, c, t):
        d, n, cut, fix = _neg(); U, Z0 = 115, 520
        if self.FIX:
            v = lerp(lerp(n, cut, ramp(t, 7.8, 1.2, e_io)), fix, ramp(t, 12.1, 2.4, e_io))
        else:
            v = lerp(np.ones(12), lerp(d, n, ramp(t, 13.2, 3.2, e_io)), ramp(t, 8.6, 2.0, e_io)); v = lerp(v, n, window(t, 1.7, 4.4, .6, .5))      # the hook: show the problem first
        for i in range(12):
            x = 12 + i * 58.5
            water(c, t, x, Z0 - 400, 50, 400, max(v[i], 0) * U / 400, 1, r=8)
            if v[i] < -.01:
                rrect(c, x, Z0 + 5, 50, -v[i] * U, 8, fill='c', a=1)
        line(c, 0, Z0 + 2, 720, Z0 + 2, 'ink', 1, 4); line(c, 0, Z0 - U, 720, Z0 - U, 'y', 1, 3, dash=[12, 10])
        text(c, 'the average to keep', 712, Z0 - U - 14, 28, 600, 'y', window(t, 4.8, 8.6) if not self.FIX else 0, 'right')
        big(c, 'less than no rain' if not self.FIX else ('about one in four, at first' if t < 7.4 else 'below zero becomes zero' if t < 11.9 else 'wet hours give a little back'), 360, 640, 46, 'c' if not self.FIX or t < 7.4 else 'ink' if t < 11.9 else 'f', max(window(t, 2.2, 4.2, .4, .3), ramp(t, 16.4, .6)) if not self.FIX else window(t, .8, 7.3, .5, .4) if t < 7.4 else window(t, 7.5, 11.8, .4, .3) if t < 11.9 else ramp(t, 12.0, .5), 'center')
        if self.FIX:
            av = v.mean(); text(c, f'average {av:.2f}', 360, 62, 46, 600, 'f' if abs(av - 1) < .004 else 'c', 1, 'center', kind='mono'); text(c, 'too high: it has to be 1.00' if av > 1.004 else 'has to stay 1.00', 360, 106, 32, 600, 'y', 1, 'center')
        src(c, 'illustration: 12 example hours')


class NegB(NegA):
    dur = 20.0
    cues = [(0.2, 'whoosh_soft'), (7.8, 'pop'), (12.1, 'draw')]
    FIX = True
