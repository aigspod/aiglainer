"""clinickit: drawing pieces for "Six Fixes Failed. Then They Shuffled the Ocean." (collapse topic). Builds on ../stove/stovekit.py.

cdata()                                  our made-up clinic (make_clinic.py)
clinic_axes / dots / fitline             the scatter: pills today vs improvement by tomorrow
chartpage, capsule, bot, envelope        illustrations
shufring(c, ...)                         the toy planet under a shuffled ocean (our run, make_shuffled.py)
Colours: REC what the record says, TRU the truth, DIC (gold) random / shuffled, WELL..SICK how sick a patient is
"""
import stovekit
from stovekit import *

HERE2 = os.path.dirname(os.path.abspath(__file__))
REC, TRU, WELL, SICK = S1, 'f', '#5fb7a4', '#f2603a'
MADEUP = 'our made-up clinic: simulated, no real patients'


@functools.lru_cache(maxsize=1)
def cdata():
    with open(os.path.join(HERE2, 'data', 'clinic.json')) as f:
        d = json.load(f)
    for k in ('record', 'big', 'trial'):
        for q in ('s', 'd', 'y'):
            if q in d[k]: d[k][q] = np.array(d[k][q])
    n = len(d['record']['s'])
    d['jit'] = np.random.default_rng(1).uniform(-.27, .27, n)
    d['jbig'] = np.random.default_rng(2).uniform(-.33, .33, len(d['big']['d']))
    return d


def sickcol(s): return mix(WELL, SICK, (s + 1.7) / 3.4)


def clinic_axes(x=MX + 90, y=330, w=1000, h=560): return Axes(x, y, w, h, (-.5, 5.5), (-24, 114))


def draw_axes(c, ax, a):
    ax.draw(c, a, [0, 1, 2, 3, 4, 5], [0, 50, 100], fmt='{:.0f}', zero=False, grid=False)
    text(c, 'pills today  →', ax.x + ax.w, ax.y + ax.h + 76, 28, 500, 'muted', a, 'right')
    text(c, '↑  better by tomorrow (points)', ax.x, ax.y - 18, 28, 500, 'muted', a)


def dots(c, ax, a=1.0, sick=0.0, mixto=0.0, prog=1.0, r=6.5, dim=None, only=None):
    """The 400 patients. mixto 0 = the charts, 1 = the same patients after dice decided their pills; sick 0-1 colours them."""
    if a <= 0:
        return
    d = cdata(); R, T = d['record'], d['trial']; n = len(R['s']); j = d['jit']
    for i in range(int(n * clamp(prog))):
        k = e_io(clamp(mixto * 1.6 - .6 * (i / n)))
        X, Y = ax.px(lerp(R['d'][i], T['d'][i], k) + j[i], lerp(R['y'][i], T['y'][i], k))
        aa = a * .8 * (1 if only is None or only[i] else .16)
        circle(c, float(X), float(Y), r, fill=mix('#9db4d8', sickcol(R['s'][i]), sick) if sick > 0 else '#9db4d8', a=aa)


def fitline(c, ax, fit, color, a=1.0, prog=1.0, w=8, dash=None, glow=5, xr=(-.3, 5.3)):
    xs = np.array(xr); draw_poly(c, ax.pts(xs, fit[0] * xs + fit[1]), color, a, w, prog=prog, dash=dash, glow=glow)


def capsule(c, x, y, w=60, rot=-25, a=1.0, color=SICK):
    if a <= 0:
        return
    h = w * .42
    with layer(c, a):
        with xform(c, x, y, 1, rot):
            rrect(c, -w / 2, -h / 2, w, h, h / 2, fill='#efe5d6')
            c.save(); c.clipRect(skia.Rect.MakeXYWH(-w / 2, -h, w / 2, 2 * h)); rrect(c, -w / 2, -h / 2, w, h, h / 2, fill=color); c.restore()
            line(c, -w * .3, -h * .22, w * .28, -h * .22, '#ffffff', .5, max(1.5, h * .12))


def chartpage(c, x, y, s=1.0, a=1.0, pills=3, rot=0.0, curve=0, blood=0.0, mark=0.0):
    """A hospital chart, 300 x 400 at (x, y): wiggly vital signs, a few lines, a row of pills. blood highlights the blood test."""
    if a <= 0:
        return
    with layer(c, a):
        with xform(c, x, y, s, rot, 150, 200):
            rrect(c, 0, 0, 300, 400, 12, fill='#efe5d6'); rrect(c, 0, 0, 300, 400, 12, stroke='#b7a68e', sw=3)
            rrect(c, 105, -14, 90, 30, 8, fill='#7c8296')
            circle(c, 52, 62, 22, fill='#c8bba6'); rrect(c, 88, 46, 150, 10, 5, fill='#a89a86'); rrect(c, 88, 68, 100, 10, 5, fill='#c8bba6')
            rrect(c, 26, 106, 248, 104, 8, fill='#e0d4c1')
            u = np.linspace(0, 1, 40); v = .5 + .28 * np.sin(u * 9 + curve * 1.7) * (1 - .3 * u) + .1 * np.sin(u * 31 + curve)
            draw_poly(c, np.stack([34 + 232 * u, 202 - 88 * v], 1), '#c0563f', 1, 4)
            if blood > 0:
                rrect(c, 22, 222, 256, 62, 10, fill='#f6d9a0', fa=.9 * blood)
            text(c, 'blood test', 34, 248, 22, 600, '#5a5148'); text(c, 'pill found' if blood > .5 else 'ok', 34, 274, 22, 500, '#8a3f2c' if blood > .5 else '#8a7c69')
            if mark > 0:
                rrect(c, 22, 300, 256, 76, 10, fill='#f6d9a0', fa=.9 * mark)
            text(c, 'pills', 34, 344, 22, 600, '#5a5148')
            for i in range(pills):
                capsule(c, 108 + i * 34, 338, 32, -35)


def bot(c, x, y, s=1.0, a=1.0, t=0.0, look=(0, 0), col_=S1):
    if a <= 0:
        return
    with layer(c, a):
        with xform(c, x, y, s):
            rrect(c, -56, 66, 112, 70, 22, fill='#3b4a66')
            line(c, 0, -62, 0, -88, col_, 1, 5); circle(c, 0, -94, 9, fill=col_, glow=8)
            rrect(c, -76, -62, 152, 124, 34, fill='panel2'); rrect(c, -76, -62, 152, 124, 34, stroke=col_, sw=5)
            bl = 1 - .9 * window((t * .31) % 4, 3.7, 3.85, .05, .05)
            for o in (-26, 26):
                rrect(c, o + look[0] - 10, look[1] - 13 * bl, 20, 26 * bl + 2, 9, fill=col_)
            line(c, -24, 36, 24, 36, col_, .9, 5)


def envelope(c, x, y, w, a=1.0, num=None, opened=0.0):
    if a <= 0:
        return
    h = w * .62
    with layer(c, a):
        if opened > 0:
            rrect(c, x + w * .1, y - h * .62 * opened, w * .8, h * .9, 6, fill='#f7f1e6')
            if num is not None:
                text(c, str(num), x + w / 2, y - h * .62 * opened + h * .42, w * .3, 700, '#8a3f2c', clamp(opened * 2 - 1), 'center', kind='mono')
        rrect(c, x, y, w, h, 8, fill='#d9c8a8'); rrect(c, x, y, w, h, 8, stroke='#a08c68', sw=2.5)
        if opened < .5:
            draw_poly(c, [(x + 4, y + 5), (x + w / 2, y + h * .56), (x + w - 4, y + 5)], '#a08c68', 1, 3)
            circle(c, x + w / 2, y + h * .54, w * .07, fill='#b5432f')
        else:
            draw_poly(c, [(x + 4, y + h - 5), (x + w / 2, y + h * .45), (x + w - 4, y + h - 5)], '#a08c68', 1, 3)


@functools.lru_cache(maxsize=1)
def sdata():
    with open(os.path.join(HERE2, 'data', 'ours_shuffled.json')) as f:
        d = json.load(f)
    return np.array(d['X']), np.array(d['y'])


def shufring(c, x, y, R, t, a=1.0, rate=2.5, **kw):
    """The toy planet, each frame of time one emulator step of our shuffled-ocean run, held still for 1/rate s."""
    X, Y = sdata(); i = int(t * rate) % len(X); old = stovekit._state
    stovekit._state = lambda *_a, **_k: (X[i], Y[i])
    try:
        ring(c, x, y, R, t, a, **kw)
    finally:
        stovekit._state = old


def slope_tag(c, x, y, big, small, color, a, size=110):
    text(c, big, x, y, size, 760, color, a); text(c, small, x, y + 44, 30, 500, 'ink', a)
