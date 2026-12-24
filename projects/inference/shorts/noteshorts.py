"""Native 9:16 scenes for the shorts of the `note` video. Each draws in aiglainer.short.BOX (720 x 700), origin top-left.
  note-erase  EraseFind (illustration), EraseBars (measured: Elazar et al. 2021, Table 2)
  note-tense  TensePast (illustration), TenseLabel (measured: Ravichander et al. 2021, Table 2; the coat is ours)"""
from inkkit import *
import narration
from aiglainer.narrated import scene_ends

B = {s['scene']: [b[0] for b in s['beats']] for s in narration.SCENES}
END = scene_ends(narration)
BW, BH = 720, 700
GREEN2 = '#cfe3d3'


def src(c, s, a=1.0, y=694):
    text(c, s, BW / 2, y, 19, 400, 'muted', a, 'center', kind='mono')


class EraseFind(Scene):
    vertical = True
    b = B.get('EraseFind', [0] * 9); dur = END.get('EraseFind', 9)
    cues = [(b[0] + 5.2, 'pop'), (b[0] + 7.0, 'pop')]

    def draw(self, c, t):
        b = self.b
        clerk(c, 360, 500, .9, t, (.8 * math.sin(.9 * t), -.8 if t > 3 else .6))
        for x, ti, bo, d, cc, r in ((6, 'kind of word', 'a verb', 5.1, 'sticky', -4), (420, 'a new phrase?', 'starts here', 6.9, GREEN2, 4)):
            k = ramp(t, b[0] + d, .5, e_back)
            if k > .02:
                note(c, x, 14, ti, bo, t, .67 * k, r, clamp(k), head_size=38, colour=cc, seed=5 + int(r))
        k = ramp(t, b[0] + 10.9, .5)
        rrect(c, 130, 550, 460, 74, 14, fill='#f8f0df', fa=.95 * k, a=k); big(c, 'does it use them?', 360, 605, 54, 'c', k, 'center')
        src(c, 'the notes and the clerk are our picture')


class EraseBars(Scene):
    vertical = True
    b = B.get('EraseBars', [0] * 9); dur = END.get('EraseBars', 9)
    cues = [(b[0] + .6, 'draw'), (b[0] + 7.8, 'impact_soft'), (b[1] + .7, 'draw'), (b[1] + 3.6, 'pop'), (b[2] + 2.6, 'chime')]

    def row(self, c, t, y, ti, bo, colour, cc, v, u, tv, a, s, lab, tl):
        note(c, 10, y, ti, bo, t, .66, -2, a, erased=u, head_size=38, colour=colour, seed=3 + int(y > 200)); erasing(c, 10, y, .66, t, u, a * clamp((u - .13) / .06))   # fades in once it is clear of the frame's edge
        for i, (l, q, k2) in enumerate((('before', v[0], INK), ('rubbed out', v[1], cc))):
            k = a * ramp(t, tv[i], .5)
            inkbar(c, 330, y + 42 + 104 * i, 290, 48, q * ramp(t, tv[i] + .1, .9), k2, k, t, l, f'{100 * q:.0f}', None, None, 60 + i + int(y), 32)
        big(c, lab, 360, y + 242, 44, cc, ramp(t, tl, .5), 'center')

    def draw(self, c, t):
        b = self.b
        self.row(c, t, 20, 'kind of word', 'a verb', 'sticky', BLUE, (.5698, .3328), ramp(t, b[0] + .5, 2.2, e_lin), (b[0] + 4.0, b[0] + 7.6), 1, 1, 'leaned on hard', b[2] + 2.0)
        self.row(c, t, 340, 'a new phrase?', 'starts here', GREEN2, RUST, (.5771, .5689), ramp(t, b[1] + .6, 1.5, e_lin), (b[1] + 2.4, b[1] + 3.5), .4 * ramp(t, .2, .6) + .6 * ramp(t, b[1] - .4, .6), 1, 'barely touched', b[2] + 4.0)
        text(c, 'words it guesses right, out of 100', 360, 640, 27, 500, 'ink', ramp(t, b[0] + 3.8, .6), 'center')
        src(c, 'measured: Elazar et al. (2021), Table 2')


class TensePast(Scene):
    vertical = True
    b = B.get('TensePast', [0] * 9); dur = END.get('TensePast', 9)
    cues = [(b[0] + 1.4, 'draw')]
    S = ('She walked home.', 'It rained all day.', 'They ate the soup.', 'He sold his bike.', 'We missed the bus.')

    def draw(self, c, t):
        for i, s in enumerate(self.S):
            k = ramp(t, .1 + .55 * i, .4) if i else 1; y = 20 + 112 * i; x = 20 + (16 if i % 2 else 0) + 50 * (1 - k)
            rrect(c, x + 6, y + 8, 650, 90, 4, fill='#6b5a3a', fa=.2 * k, a=k); box(c, x, y, 650, 90, t, w=4.5, fill=PAPER, a=k, seed=110 + i); text(c, s, x + 24, y + 60, 41, 500, 'ink', k)
            ks = k * ramp(t, .8 + .55 * i, .25)
            c.save(); c.rotate(-7, x + 552, y + 47); box(c, x + 486, y + 20, 134, 52, t, w=4, a=ks, colour='c', seed=120 + i); text(c, 'PAST', x + 553, y + 58, 33, 700, 'c', ks, 'center', kind='mono'); c.restore()
        big(c, 'the tense: no help at all', 360, 645, 50, 'c', ramp(t, self.b[0] + 9.2, .5), 'center')
        src(c, 'made-up examples')


class TenseLabel(Scene):
    vertical = True
    b = B.get('TenseLabel', [0] * 9); dur = END.get('TenseLabel', 9)
    cues = [(b[0] + 9.4, 'pop'), (b[1] + 6.4, 'whoosh_soft'), (b[2] + 3.7, 'pop')]

    NEW = (('She walks home.', 'PRESENT'), ('It rained all night.', 'PAST'), ('They eat the soup.', 'PRESENT'))

    def draw(self, c, t):
        b = self.b
        f = ramp(t, b[1] + 6.4, .8, e_io); g = 1 - f; q = ramp(t, b[2] - .2, .7, e_io)
        if g > 0:
            reader(c, 150, 170, 1.4, t, g); ka = g * ramp(t, b[0] + 5.5, .5); big(c, 'can you still', 300, 150, 54, 'ink', ka); big(c, 'tell the tense?', 300, 212, 54, 'ink', ka)
            n = g * (1 - ramp(t, b[0] + 8.2, .5))
            for i, (s, st) in enumerate(self.NEW):                    # the new sentences
                k = n * ramp(t, b[0] + 1.4 + .5 * i, .4); y = 320 + 108 * i; cc = 'c' if st == 'PAST' else 'g'; ww = 130 if st == 'PAST' else 184
                box(c, 30, y, 660, 88, t, w=4.5, fill=PAPER, a=k, seed=110 + i); text(c, s, 54, y + 58, 40, 500, 'ink', k); text(c, st, 666, y + 56, 30, 700, cc, k, 'right', kind='mono')
            for i, (lab, v, cc) in enumerate((('AIs that saw only the past tense', .822, RUST), ('AIs that saw every tense', .8236, BLUE))):
                k = g * ramp(t, b[0] + (8.8, 11.4)[i], .5)
                inkbar(c, 40, 390 + 150 * i, 530, 62, v * ramp(t, b[0] + (9.1, 11.7)[i], 1.0), cc, k, t, lab, f'{100 * v:.0f}%', .5, 'luck' if i else None, 130 + i, 34)
        if f > 0:
            k = f * (1 - q)
            with layer(c, k), xform(c, -262, -190, .82):
                ink(c, [(760, 236), (760, 268)], t, 6, seed=140); ink(c, [(610, 330), (760, 268), (910, 330)], t, 7, seed=141)
                ink(c, [(620, 330), (520, 420), (450, 780), (530, 806), (590, 560), (580, 930), (940, 930), (930, 560), (990, 806), (1070, 780), (1000, 420), (900, 330), (830, 350), (760, 420), (690, 350)], t, 7, fill='#35507a', seed=142, closed=True)
                ink(c, [(742, 930), (740, 640), (764, 470), (784, 640), (786, 930)], t, 0, fill='#c9a08a', seed=145)
                ink(c, [(690, 350), (740, 640), (736, 930)], t, 5, '#f1e6d0', 1, 143); ink(c, [(830, 350), (782, 640), (786, 930)], t, 5, '#f1e6d0', 1, 144); box(c, 740, 700, 46, 78, t, w=3.5, fill=PAPER, seed=146)
            z = ramp(t, b[1] + 7.4, .6, e_back) * (1 - q)
            if z > .02:
                with xform(c, 372, 250, z):
                    rrect(c, 8, 10, 310, 350, 4, fill='#6b5a3a', fa=.25); box(c, 0, 0, 310, 350, t, w=6, fill=PAPER, seed=147); text(c, '60% wool', 155, 72, 38, 600, 'ink', 1, 'center'); text(c, '40% polyester', 155, 120, 38, 600, 'ink', 1, 'center')
                    ink(c, [(40, 178), (56, 238), (130, 238), (146, 178)], t, 6, seed=148); text(c, '30°', 93, 224, 30, 600, 'ink', 1, 'center')
                    ring(c, 224, 208, 32, t, w=6, seed=149); ink(c, [(188, 172), (260, 244)], t, 6, seed=150); ink(c, [(260, 172), (188, 244)], t, 6, seed=151); scrawl(c, 'do not iron', 155, 306, 48, INK, 1, 'center')
        if q > 0:
            clerk(c, 330, 500, .9, t, (.7, -.7), q); note(c, 410, 10, 'tense', 'past', t, .68, 4, q, dust=1)
            k = ramp(t, b[2] + 3.6, .5); rrect(c, 100, 550, 460, 74, 14, fill='#f8f0df', fa=.95 * k, a=k); big(c, 'does the AI use it?', 330, 605, 54, 'c', k, 'center')
        src(c, 'our picture' if f > .5 else 'measured, the simplest model: Ravichander et al. (2021)')
