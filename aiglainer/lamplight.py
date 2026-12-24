"""lamplight: a slow piece for piano and string orchestra with harp and celesta, chosen with MUSIC['style'] like the
other scores (scores.py). Original material, played on recorded instruments (samples.py).
D minor, 4/4 at about 72, an eight-bar loop: Dm - Gm/D - C#dim7 - F/C - Gm(add9)/Bb - Fm/Ab - A7sus4 - A. Few notes
change at a time, over a bass that sinks by step from D to A flat; the F minor is the shadow in it. The loop is played
in one of three ways:
  1  strings unfurling over the violas' slow pulse, the piano's plain eighths under single held notes. The first time,
     the strings are alone for four bars
  2  the right hand places three slow notes across the bar (3+3+2) over the left hand's eighths; violins sing; harp and
     celesta far back
  3  the same at full weight, violins an octave up, cellos with their own tune; it lets go in the last two bars
then the piano alone, and a last low D minor. Each line has its own phrase lengths and leans a few hundredths of a second
off the others, home again as each loop begins; one tempo curve breathes under all of them.

The 96-second version the owner approved (Dec 24, 2026) is 1, 2, 3 and the ending; bed(96.15, busy) reproduces it. Other
lengths add loops (3 only while arp_on, always with a 2 between) or half loops, then nudge the tempo to land on time.
Made after reading reviews of Simone Dinnerstein and Baroklyn's *Hourglass* (Philip Glass, 2026), not from the recording or
the scores. Avoid F minor with threes against twos here: a first draft had it, and sat too close to Glass's *Opening*.
"""
import numpy as np
from scipy.signal import fftconvolve
from .audio import SR, mtof, lp, hp
from . import samples

BPM = 72
LEFT = [(38, 45, 53, 57), (38, 46, 55, 58), (37, 46, 52, 55), (36, 45, 53, 57),
        (34, 46, 50, 55), (32, 44, 48, 53), (33, 45, 50, 55), (33, 45, 49, 52)]
FIGURE = (0, 1, 2, 1, 3, 1, 2, 1)                                                     # the left hand's eighths, never varied
RIGHT = [(65, 69, 74), (67, 70, 74), (67, 70, 73), (65, 69, 72), (67, 69, 74), (65, 68, 72), (64, 67, 74), (64, 69, 73)]
VLN2 = [69, 70, 70, 69, 67, 68, 67, 64]
VLA1 = [62, 62, 61, 60, 62, 60, 62, 61]                                               # the pulse
VLA2 = [57, 58, 55, 57, 58, 56, 55, 57]
CEL2 = [50, 50, 49, 48, 46, 44, 45, 45]
# lines of (note, beats); each has eight bars to itself and its own idea of where a phrase ends
CELLO_1 = [(50, 6), (53, 2), (52, 5), (53, 3), (50, 3), (55, 3), (53, 2), (50, 4), (49, 4)]
CELLO_3 = [(57, 2), (53, 1), (50, 1), (55, 3), (57, 1), (58, 4), (57, 2), (60, 2), (62, 3), (58, 1), (60, 2), (56, 2), (57, 2), (55, 2), (57, 4)]
VIOLIN_2 = [(69, 4), (70, 3), (69, 1), (70, 5), (69, 1), (72, 2), (74, 3), (70, 1), (72, 2), (68, 2), (67, 3), (69, 1), (69, 4)]
VIOLIN_3 = [(81, 3), (77, 1), (82, 4), (82, 2), (79, 2), (81, 3), (84, 1), (86, 4), (84, 3), (80, 1), (79, 2), (76, 2), (73, 4)]
BASS = [(38, 4), (38, 3), (43, 1), (37, 4), (36, 3), (41, 1), (34, 4), (32, 3), (36, 1), (33, 6), (40, 2)]
MELODY_3 = [(74, 4), (74, 3), (70, 1), (73, 4), (72, 3), (69, 1), (70, 2), (74, 2), (72, 4), (74, 4), (73, 4)]     # right hand, in octaves
# how full each bar is, 0..1: the arc of the whole piece, and the strings' brightness
ARC = {1: (.32, .38, .44, .42, .46, .50, .48, .40), 2: (.42, .50, .58, .56, .64, .68, .58, .48), 3: (.70, .80, .86, .84, .96, 1.0, .74, .46)}
ARC_END = (.22, .16, .1, .1)
SHORTEST = 40                                        # seconds; under this, no ending
ENDING, TAIL = 2, 6.5                                # bars of piano alone and last chord, then seconds to ring

def celesta(m, dur, vel):
    """A felt hammer on a small steel bar over a wooden box: nearly a sine, one short-lived high partial."""
    t = np.arange(int(dur * SR)) / SR
    f = mtof(m); k = (f / 1000) ** 0.5
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 1.5 * k) + 0.16 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3 * k) \
        + 0.10 * vel * np.sin(2 * np.pi * 4.02 * f * t) * np.exp(-t * 11 * k)
    return np.repeat((x * np.minimum(1, t / 0.002))[:, None], 2, 1) * 0.8

def plan(total, arp_on):
    """The loops to play, as (mode, bars of the loop), and the tempo's stretch. A cue too short for the piece (a podcast's
    theme) is a stretch of loop 2, for the caller to fade."""
    def length(blocks):
        at, bars = clock(blocks)
        return at(4 * (bars + ENDING)) + TAIL
    if total < SHORTEST:
        return [(2, range(8)), (3, range(8))], 1.0
    full, half = range(8), range(4, 8)
    shapes, n = [], 0
    while not shapes or length([(2, b) for b in shapes[-1]]) < total * 1.1:
        shapes += [[full] + [full] * n, [full, half] + [full] * n]
        n += 1
    shape = min(shapes, key=lambda s: abs(np.log(length([(2, b) for b in s]) / total)))
    stretch = (total - TAIL - 0.4) / (length([(2, b) for b in shape]) - TAIL - 0.4)
    at, _ = clock([(2, b) for b in shape], stretch)
    blocks, bar = [], 0
    for i, ks in enumerate(shape):
        busy = arp_on(at(4 * bar + 2 * len(ks))) > 0.5
        last = blocks[-1][0] if blocks else None
        blocks.append((1 if i == 0 else 2 if last != 2 else 3 if busy else 1, ks))
        bar += len(ks)
    return blocks, stretch

def clock(blocks, stretch=1.0):
    """Beats to seconds: a pulse that leans forward into the middle of each four bars and settles at its end."""
    ends = np.cumsum([len(ks) for _, ks in blocks])
    b = np.arange(0, 4 * (ends[-1] + 6) + 1, 0.25)
    bar = b / 4
    slow = 1 + 0.035 * np.cos(2 * np.pi * bar / 4)                                    # breathing
    for i, end in enumerate(ends):                                                    # and easing into each new loop
        much = .24 if i == len(ends) - 1 else .10 if i == 0 else .13
        slow += much * np.clip(1 - np.abs(bar - end + 0.25) / 0.9, 0, 1)
    slow += 0.18 * (bar > ends[-1])
    t = np.concatenate([[0], np.cumsum(slow[:-1] * 0.25 * 60 / BPM * stretch)])
    return (lambda x: float(np.interp(x, b, t)) + 0.4), int(ends[-1])

def part(line, ks):
    """A line of (note, beats) for a whole loop, or its second half (every line has a note starting there)."""
    out, b = [], 0
    for m, d in line:
        if b >= 4 * ks[0]:
            out.append((m, d))
        b += d
    return out

def bed(total, arp_on, room):
    """`total` seconds of it; `room` is scores.py's generator, for the hall."""
    rng = np.random.default_rng(11)
    blocks, stretch = plan(total, arp_on)
    at, bars = clock(blocks, stretch)
    ended = total >= SHORTEST
    asked, total = total, at(4 * (bars + ENDING)) + TAIL
    arcs = [ARC[mode][k] for mode, ks in blocks for k in ks] + list(ARC_END)
    arc = lambda beat: float(np.interp(beat / 4 - 0.5, range(len(arcs)), arcs))
    N = int((total + 1) * SR)
    bus = {k: np.zeros((N, 2)) for k in ('piano', 'strings', 'colour')}
    def place(out, x, t):
        a = max(0, int(t * SR)); m = min(len(x), len(out) - a)
        if m > 0:
            out[a:a + m] += x[:m]
    pan2 = lambda x, p: x * [np.cos((p + 1) * np.pi / 4) * 1.414, np.sin((p + 1) * np.pi / 4) * 1.414]

    def key(m, b, until, v, late=0.0):
        """A piano note at beat b, pedalled until beat `until`; v 0..1."""
        t = at(b) + late + rng.normal(0, 0.007); stop = at(until) + 0.12 - t
        layer = 3 if v < .38 else 6 if v < .75 else 9
        g = {3: 1.45, 6: 1.0, 9: .8}[layer] * (0.30 + 0.70 * v)                       # layers matched, then our own dynamics
        x = samples.grand(m, stop + 0.7, layer)
        x = x * np.interp(np.arange(len(x)) / SR, [0, stop, stop + 0.7], [1, 1, 0])[:, None] ** 1.5
        place(bus['piano'], lp(x, 4000 + 6000 * v) * g, t)

    def bow(inst, m, b, beats, g, pan, late=0.0, pulse=0, att=0.35, over=0.45, let=None):
        """A section on one note: two players' worth of samples a few ms apart, soft and loud bowing crossfaded along
        the arc, overlapping the next note. `pulse`: strokes to the beat, taken in one bow (never quite stopping)."""
        t0 = max(0, at(b) + late); L = at(b + beats) + late - t0; rel = let or 0.8
        n = int((L + over + rel) * SR); s = np.arange(n) / SR
        lv = np.interp(s, np.linspace(0, n / SR, 9), [arc(b + beats * k / 8) for k in range(9)])
        a = min(att, L * .45)
        env = np.sin(np.pi / 2 * np.interp(s, [0, a, L + over * .4, L + over + rel], [0, 1, 1, 0])) ** 1.3
        env *= 1 + (0.10 * np.sin(np.pi * np.clip(s / (L + .01), 0, 1)) if beats >= 2 else 0)
        if pulse:
            p = np.zeros(n)
            for k in range(int(beats * pulse) + 1):
                d = s - (at(b + k / pulse) + late - t0 + rng.normal(0, .008))
                p = np.maximum(p, np.where(d < 0, 0, np.minimum(1, d / 0.09) * np.exp(-np.maximum(0, d - .09) * 2.4)) * (1.0 if k % 2 == 0 else .82))
            env *= 0.34 + 0.66 * p
        for r, (d, w) in enumerate(((0, 1), (0.018, .8))):
            soft_ = samples.note(inst, m, (n + 1) / SR, rank=r)[:n]
            loud = samples.note(inst, m, (n + 1) / SR, rank=r, loud=True)[:n]
            hard = np.clip((lv - .35) / .65, 0, 1)[:, None] ** 1.2
            x = lp(soft_, 2600) * (1 - hard) + lp(loud, 4800) * hard
            place(bus['strings'], pan2(x * (env * (0.14 + 0.86 * lv ** 1.25))[:, None] * g * w, pan + (r - .5) * .22), t0 + d)

    def sing(inst, line, block, g, pan, late, up=0):
        bar0, ks = block
        b = bar0 * 4
        for m, d in part(line, ks):
            bow(inst, m + up, b, d, g, pan, late=late + rng.normal(0, .012), att=.28 if d < 3 else .5)
            b += d

    bar, spans = -1, []
    for loop, (mode, ks) in enumerate(blocks):
        spans.append((mode, (bar + 1, ks)))
        for k in ks:
            bar += 1; b = bar * 4; v = arc(b + 2)
            # ---- strings: each section a little early or late, and together again on the loop's first bar
            home = 0 if k == 0 else 1
            bow('violas', VLA1[k], b, 4, .34, .22, late=.02 * home, pulse=2 if bar >= 2 else 1)
            bow('violas', VLA2[k], b, 4, .26, .32, late=.05 * home)
            bow('cellos', CEL2[k], b, 4, .30, -.12, late=-.02 * home)
            if bar >= 4:
                bow('violins', VLN2[k], b, 4, .30, -.30, late=.06 * home, pulse=2 if mode == 3 else 0)
            # ---- piano
            if loop or k >= 4:
                for i in range(8):
                    if bar == bars - 1 and i > 5:
                        continue
                    m = LEFT[k][FIGURE[i]]
                    key(m, b + i / 2, b + 4, v * (.92 if i == 0 else .62 if i % 4 else .74), late=.010 * np.sin(i + bar))
                    if i == 0 and mode == 3 and m - 12 >= 24:
                        key(m - 12, b, b + 4, v * .7)
            if mode == 1 and (loop or k >= 4):
                key((74, 72, 74, 73)[k % 4] if k >= 4 else (69, 70, 73, 72)[k], b, b + 4, .46)
                if k == 5: key(68, b + 2, b + 4, .38)
                if k == 7: key(69, b + 2, b + 4, .34)
            if mode >= 2:                                                             # three to the bar, unevenly
                for i, j in enumerate((2, 0, 1) if (k + loop) % 2 else (2, 1, 0)):
                    key(RIGHT[k][j], b + 1.5 * i, b + 4, v * (.80, .62, .66)[i], late=.012)
            # ---- harp and celesta, far back
            if mode >= 2:
                up = [m + 12 for m in LEFT[k]]
                for i, m in enumerate(up if mode == 3 else up[:1] + up[2:3]):
                    t = at(b + (i if mode == 3 else 2 * i)) + rng.normal(.01, .01)
                    x = samples.harp(m, 4.0); place(bus['colour'], pan2(x, -.5) * .16 * (.4 + .6 * v), t)
            if mode == 3 and k < 7 or mode == 2 and k % 2 == 0:
                x = celesta(RIGHT[k][2] + 12, 3.0, .4); place(bus['colour'], pan2(x, .5) * .035, at(b + (2 if mode == 2 else 1)))
    for mode, block in spans:
        if mode == 1:
            sing('cellos', CELLO_1, block, .34, -.35, .03)
        elif mode == 2:
            sing('violins', VIOLIN_2, block, .36, -.42, .05)
            sing('cellos', CELLO_1, block, .28, -.35, .03)
        else:
            sing('violins', VIOLIN_3, block, .44, -.45, .05)
            sing('violins', VIOLIN_3, block, .20, -.25, .08, up=-12)
            sing('cellos', CELLO_3, block, .46, -.32, -.04)
    for mode, block in spans:
        sing('bass', BASS, block, .34 if mode > 1 else .26, .12, 0.0)
    for mode, (bar0, ks) in spans:
        if mode == 3:
            b = bar0 * 4
            for m, d in part(MELODY_3, ks):
                key(m, b, b + max(d, 2), arc(b) * .82); key(m - 12, b, b + max(d, 2), arc(b) * .55, late=-.012)
                b += d
    # ---- the piano left alone, slower, then a low D minor the strings only shade in
    b = 4 * bars
    for i, m in enumerate(LEFT[0][j] for j in FIGURE):
        key(m, b + i / 2, b + 4, .34 - .012 * i)
    key(74, b, b + 4, .40); key(69, b + 3, b + 4, .30)
    for i, m in enumerate((26, 38, 45, 53, 57)):
        key(m, b + 4, b + 14, .30, late=i * .07)
    for inst, m, g, p in (('cellos', 38, .5, -.2), ('violas', 57, .5, .25), ('violas', 53, .4, .3), ('violins', 65, .45, -.3)):
        bow(inst, m, b + 4.2, 3.5, g * 1.3, p, att=1.6, let=3.0)

    # ---- one hall for all: strings deeper in it than the piano, 25 ms before it answers, about 2.8 s to die
    bus['piano'] = bus['piano'] - 0.35 * lp(bus['piano'], 130)                       # close microphones make the low strings boom
    mix = dict(piano=(1.75, .30), strings=(.60, .62), colour=(1.0, .9))      # level, how much goes to the hall
    dry = sum(bus[k] * g for k, (g, w) in mix.items()); send = sum(bus[k] * g * w for k, (g, w) in mix.items())
    d = int(.025 * SR); send = np.pad(send, ((d, 0), (0, 0)))[:N]
    n = int(3.6 * SR); s = np.arange(n) / SR
    ir = lp(room.normal(0, 1, (n, 2)) * np.exp(-2.45 * s)[:, None], 6000)
    ir[:int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))[:, None]
    ir = lp(ir / np.sqrt((ir ** 2).sum(0)), 4200); send = lp(send, 5200)
    wet = np.stack([fftconvolve(send[:, i], ir[:, i])[:N] for i in range(2)], 1)
    out = hp(dry + hp(wet, 110), 30)
    if not ended:
        return out[:int(asked * SR)]
    out = out[:int(total * SR)]
    k = int(2.5 * SR); out[-k:] *= np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 2
    return out
