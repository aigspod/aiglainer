"""Scenes for `note`. Drawings are illustration; the bars in TwoNotes, Erase and Tense are measured numbers from the cited tables (../../AGENTS.md).
Each scene keys on its lines' authored times, read from narration.py. Iterate with `make preview P=inference/videos/note SCENE=X T="2 8 14"`."""
from inkkit import *
import narration

B = {s['scene']: [b[0] for b in s['beats']] for s in narration.SCENES}
END = {s['scene']: s['beats'][-1][0] + len(s['beats'][-1][1].split()) / 2.3 + 3.0 for s in narration.SCENES}
# Elazar et al. 2021, Table 2 (word masked): readable by the probe; always the commonest answer; right words before, erased, random erased
KIND = dict(read=.8440, luck=.3176, before=.5698, erased=.3328, random=.5455)
PHRASE = dict(read=.8553, luck=.5925, before=.5771, erased=.5689, random=.5746)
# Ravichander et al. 2021, Table 2, tense, CBOW: probe accuracy after training on past-tense sentences only / on as many ordinary ones; chance .50
TENSE = dict(past=.822, all=.8236, luck=.5)


def floor(c, t, y=905, a=1.0):
    ink(c, [(60, y), (1860, y)], t, 5, a=a, seed=2, step=60)


class ColdOpen(Scene):
    """The game; the clerk at the desk; the note on the wall; the clerk never looks at it."""
    b = B['ColdOpen']; dur = END['ColdOpen']
    fade_in = .8
    cues = [(b[1] + .2, 'pop'), (b[2], 'whoosh_soft'), (b[2] + 5.2, 'draw'), (b[4] + .2, 'blip')]

    def draw(self, c, t):
        b = self.b
        m = ramp(t, b[2] - .3, 1.2, e_io)
        a = ramp(t, .1, .8)
        g = 1 - m
        # the sentence, big
        if g > 0:
            y = 330
            xs = 250
            w1 = text_width('The dog', 104, 500, 'display') if False else 0
            text(c, 'The dog', xs, y, 104, 600, 'ink', a * g)
            box(c, 690, y - 96, 330, 122, t, r=14, w=6, fill=PAPER, a=a * g, seed=5)
            text(c, 'across the park.', 1065, y, 104, 600, 'ink', a * g)
            q = 1 - ramp(t, b[1], .3)
            scrawl(c, '?', 855, y + 4, 130, RUST, a * g * q, 'center')
            for i, (s, t0) in enumerate((('ran', b[1] + .1), ('walked', b[1] + 1.5))):
                k = window(t, t0, t0 + 1.25 if i == 0 else None, .3, .25)
                scrawl(c, s, 855, y + 2, 118, BLUE, g * k, 'center', 700)
            kp = window(t, b[1] + 2.8, None, .4) * g
            scrawl(c, 'purple', 855, y + 170, 88, 'x', kp, 'center', 700)
            ink(c, [(735, y + 156), (975, y + 134)], t, 8, 'c', kp, 6, prog=ramp(t, b[1] + 3.6, .4))
            run = ramp(t, b[1] + .3, .6)
            floor(c, t, 850, a * g)
            for i in range(9):                                       # the park
                xx = (220 + i * 260 - 230 * max(0, t - b[1]) * run) % 2340 - 160
                line(c, xx, 848, xx, 790, '#8a5a34', a * g * .8, 9); ring(c, xx, 755, 46, t, w=4, fill='#a9c79a', a=a * g * .8, seed=90 + i)
            dog(c, 640, 848, 1.25, t, run, a * g)
        if m > 0:
            clerk(c, 1290, 800, 1.35, t, look=(-.2 - .5 * window(t, b[2] + 9, b[3]), .75), a=m)
            floor(c, t, 1045, 0)
            k = ramp(t, b[2] + 4.6, .7, e_back)
            dust = ramp(t, b[4] + .4, 2.0)
            if k > .02:
                note(c, 250, 330, 'the missing word', 'is a verb', t, 1.35 * max(.02, k), -3, clamp(k), dust=dust)
            u = ramp(t, b[2] + 1.0, .8)
            numbers(c, 330, 330, 420, 460, t, u * (1 - ramp(t, b[2] + 4.2, .5)), cols=3)
            text(c, 'inside', 540, 850, 34, 500, 'muted', u * (1 - ramp(t, b[2] + 4.2, .5)), 'center')
            big(c, 'So that’s how it does it?', 230, 800, 58, 'y', window(t, b[3], b[4] - .1))
            kk = ramp(t, b[4] + .1, .7)
            big(c, 'Only if it reads the note.', 230, 800, 58, 'ink', kk)
        tag(c, 'illustration', a=a)


class Title(Scene):
    dur = END['Title']
    fade_in = .2
    cues = [(0.0, 'impact_soft')]

    def draw(self, c, t):
        a = ramp(t, 0, .9); x0 = MX + 20
        note(c, 880, 130, 'the missing word', 'is a verb', t, 1.15, 3, a, dust=1)
        clerk(c, 1440, 860, 1.15, t, (-.7, .7), a)
        kicker(c, 'an explainer of arxiv:2611.14483', x0, 300, ramp(t, .2, .8), 'muted', 18)
        k = ramp(t, .1, 1.0, e_expo)
        with layer(c, k):
            text(c, 'The note', x0, 430 + (1 - k) * 40, 112, 700, 'ink', 1, tracking=-.01)
            w = text(c, 'nobody read', x0, 556 + (1 - k) * 40, 112, 400, 'y', 1, kind='italic')
            swash(c, x0 - 4, x0 + w + 6, 586, 'y', 1, ramp(t, .8, .9, e_io), w=4)
        ka = ramp(t, 1.6, .8)
        text(c, 'from “Mechanistic Interpretability Needs', x0, 684, 25, 500, 'muted', ka); text(c, 'a Logic of Inference”', x0, 718, 25, 500, 'muted', ka)
        ka = ramp(t, 1.9, .8)
        text(c, 'Z. Hu  ·  C. Jiang  ·  H. Xie', x0, 776, 26, 500, 'ink', ka); text(c, 'N. A. Ratan Murty  ·  S. Varma', x0, 812, 26, 500, 'ink', ka)
        kicker(c, 'workshop paper  ·  november 2026', x0, 864, ramp(t, 2.3, .8), 'muted', 16)


class Numbers(Scene):
    """No writing in there, only numbers; a small program learns to read a word's kind out of them; the note is what it reads."""
    b = B['Numbers']; dur = END['Numbers']; chapter = 0
    cues = [(0.2, 'whoosh'), (b[1], 'pop'), (b[2] + .3, 'draw'), (b[3], 'whoosh_soft')]
    ANS = ('verb', 'noun', 'verb', 'other', 'noun', 'verb', 'verb', 'noun')

    def draw(self, c, t):
        b = self.b
        head(c, t, '01', 'find the note', 'It’s all *numbers*')
        a = ramp(t, .4, .8)
        f = ramp(t, b[3] - .2, 1.0, e_io)                            # last beat: the clerk again
        numbers(c, MX, 330, 520, 560, t, a, cols=4)
        text(c, 'one missing word, from inside', MX + 260, 945, 30, 500, 'muted', a * (1 - f), 'center')
        k = ramp(t, b[1] + .2, .8)
        reader(c, lerp(900, 900, f), 600, 1.7, t, k)
        arrowink(c, 655, 600, 770, 600, t, BLUE, k, 6, ramp(t, b[1] + .6, .6))
        text(c, 'a small program', 900, 800, 32, 600, 'ink', k, 'center'); text(c, 'trained to read the numbers', 900, 840, 27, 500, 'muted', k, 'center')
        kk = ramp(t, b[1] + 3.6, .6) * (1 - f)
        arrowink(c, 1035, 600, 1130, 600, t, BLUE, kk, 6, ramp(t, b[1] + 3.6, .5))
        now = int(max(0, t - b[1] - 3.6) / 1.1)
        for i, s in enumerate(('verb', 'noun', 'other')):
            hot = self.ANS[now % 8] == s
            y = 470 + 130 * i
            box(c, 1170, y - 52, 250, 92, t, r=12, w=5, fill='#cfe0c6' if hot else PAPER, a=kk, seed=6 + i); scrawl(c, s, 1295, y + 16, 66, INK, kk * (1 if hot else .55), 'center', 700)
        kl = ramp(t, b[2] + .2, .7) * (1 - f)
        if kl > 0:                                                   # tally of right answers, as a sketch
            for i in range(int(clamp((t - b[2] - .4) / 3.2) * 12)):
                x, y = 1500 + 88 * (i % 4), 470 + 95 * (i // 4)
                if i in (4, 9):
                    for d in (-1, 1): line(c, x - 18, y - 18 * d, x + 18, y + 18 * d, 'c', kl, 7)
                else:
                    ink(c, [(x - 20, y), (x - 5, y + 18), (x + 24, y - 22)], t, 7, 'f', kl, 100 + i, 1)
            big(c, 'far better than luck', 1640, 790, 44, 'f', kl * ramp(t, b[2] + 2.6, .6), 'center')
        if f > 0:
            clerk(c, 1500, 860, 1.12, t, (.1, .8), f)
            note(c, 1110, 262, 'the missing word', 'is a verb', t, .8, -3, ramp(t, b[2] + 4.6, .7) * f)
            arrowink(c, 1000, 520, 1098, 400, t, GREEN, ramp(t, b[3] + 1.0, .5), 6, ramp(t, b[3] + 1.0, .6), -.15); big(c, 'reads it', 985, 385, 44, 'f', ramp(t, b[3] + 1.2, .6), 'center')
            big(c, 'reads it?', 1700, 425, 52, 'c', ramp(t, b[3] + 3.4, .6), 'center'); ink(c, [(1665, 448), (1625, 520)], t, 5, 'c', ramp(t, b[3] + 3.4, .6), 9)
        tag(c, 'illustration; the digits and the tally are made up', a=a)


class TwoNotes(Scene):
    b = B['TwoNotes']; dur = END['TwoNotes']; chapter = 0
    cues = [(0.2, 'whoosh'), (b[1] + .1, 'pop'), (b[1] + 2.6, 'pop'), (b[2] + 1.2, 'draw')]

    def draw(self, c, t):
        b = self.b
        head(c, t, '01', 'find the note', 'Two notes, *one AI*')
        a = ramp(t, .4, .8)
        up = ramp(t, b[1] - .3, .9, e_io)
        clerk(c, 960, lerp(900, 1330, up), 1.3, t, (.6 * math.sin(.8 * t), -.6), a * (1 - ramp(t, b[1], .5)))
        for i, (x, title, body, d, colr, sticky) in enumerate(((190, 'kind of word', 'a verb', KIND, BLUE, 'sticky'), (1030, 'a new phrase?', 'starts here', PHRASE, RUST, '#cfe3d3'))):
            k = ramp(t, b[1] + (.1 if i == 0 else 2.6), .7, e_back)
            if k > .02:
                note(c, x + 60, 320, title, body, t, 1.3 * k, -2 + 4 * i, clamp(k), colour=sticky, seed=3 + i, w=440)
            kk = ramp(t, b[2] + .8 + .7 * i, .7)
            inkbar(c, x, 770, 560, 62, d['read'] * ramp(t, b[2] + 1.2 + .7 * i, 1.4), colr, kk, t, 'the small program reads it right', f"{100 * d['read']:.0f}%", d['luck'], 'always the commonest answer', 60 + i, 32)
        tag(c, 'measured: Elazar et al. (2021), Table 2  ·  the notes are our picture', a=ramp(t, b[1], .6))


class Erase(Scene):
    """Each note rubbed out, and how many words the AI still gets right."""
    b = B['Erase']; dur = END['Erase']; chapter = 1
    cues = [(0.2, 'whoosh'), (b[0] + 5.2, 'draw'), (b[1] + 6.7, 'impact_soft'), (b[2] + 8.8, 'pop'), (b[3] + 2.2, 'draw'), (b[3] + 6.2, 'pop'), (b[4] + 7.6, 'chime')]

    def side(self, c, t, x, title, body, d, colr, sticky, u, ts, a, seed):
        note(c, x + 20, 318, title, body, t, 1.02, -2, a, erased=u, colour=sticky, seed=seed, w=440, h=220)
        erasing(c, x + 20, 318, 1.02, t, u, a, 440, 220)
        for i, (lab, v, cc, (t0, tv)) in enumerate((('before', d['before'], 'ink', ts[0]), ('note rubbed out', d['erased'], colr, ts[1]), ('as much rubbed out at random', d['random'], '#8a7f6a', ts[2]))):
            k = a * ramp(t, t0, .6)
            inkbar(c, x, 630 + 122 * i, 560, 54, v * ramp(t, tv, .9), cc, k, t, lab, f'{100 * v:.0f}' if t > tv + .2 else None, None, None, 70 + 3 * i + seed, 32)

    def draw(self, c, t):
        b = self.b
        head(c, t, '02', 'rub it out', 'Rub it out, and *play again*')
        a = ramp(t, .3, .8)
        u1, u2 = ramp(t, b[0] + 5.0, 3.0, e_lin), ramp(t, b[3] + 2.0, 2.0, e_lin)
        dim = 1 - .55 * window(t, b[3], b[4] - .2)
        # last pairs: when each label appears, and when its number is said
        self.side(c, t, 150, 'kind of word', 'a verb', KIND, BLUE, 'sticky', u1, ((b[1] + .2, b[1] + 1.5), (b[1] + 4.3, b[1] + 6.4), (b[2] + 4.8, b[2] + 8.5)), a * dim, 3)
        self.side(c, t, 1040, 'a new phrase?', 'starts here', PHRASE, RUST, '#cfe3d3', u2, ((b[3] + 1.6, b[3] + 4.9), (b[3] + 3.6, b[3] + 6.0), (b[4] + 1.0, b[4] + 1.4)), ramp(t, b[3] - .4, .8), 4)
        k0 = window(t, .8, b[3] - .6)
        clerk(c, 1450, 850, 1.2, t, (-.5, .8), k0, mood=-1.0 * ramp(t, b[1] + 6.6, .6) + .8 * window(t, b[2] + 8.7, None))
        k4 = ramp(t, b[4] + 7.4, .7); k5 = ramp(t, b[4] + 9.4, .7)
        for x, (s1, s2), cc, k in ((655, ('leaned on', 'hard'), 'g', k4), (1545, ('barely', 'touched'), 'y', k5)):
            big(c, s1, x, 425, 54, cc, k); big(c, s2, x, 487, 54, cc, k)
        tag(c, 'measured, words right out of 100: Elazar et al. 2021, Table 2', a=a)


class Tense(Scene):
    """Every sentence in the past; the tense can still be read; the washing label."""
    b = B['Tense']; dur = END['Tense']; chapter = 2
    cues = [(0.2, 'whoosh'), (b[1] + .3, 'draw'), (b[2] + 1.2, 'pop'), (b[3] + 6.4, 'whoosh_soft')]
    S = ('She walked home.', 'It rained all day.', 'They ate the soup.', 'He sold his bike.', 'We missed the bus.')
    NEW = (('She walks home.', 'PRESENT'), ('It rained all night.', 'PAST'), ('They eat the soup.', 'PRESENT'), ('He sold his car.', 'PAST'), ('We miss the bus.', 'PRESENT'))

    def draw(self, c, t):
        b = self.b
        head(c, t, '03', 'why keep it?', 'A note with *no use*')
        a = ramp(t, .4, .8); f = ramp(t, b[3] + 6.3, .9, e_io)
        g = a * (1 - f)
        k0 = window(t, .4, b[1] - .2)
        clerk(c, 960, 880, 1.2, t, (.6, -.8), k0, mood=-.4); note(c, 1180, 330, 'tense', 'past', t, .8, 4, k0)
        for i, s in enumerate(self.S):
            old = 1 - ramp(t, b[2] + 1.0 + .22 * i, .25); new = ramp(t, b[2] + 1.25 + .22 * i, .3); s2, st = self.NEW[i]   # then the new sentences, past and present
            k = ramp(t, b[1] + .3 + .75 * i, .6) * (1 - f)
            y = 330 + 112 * i; x = 150 + (18 if i % 2 else 0) + 60 * (1 - k)
            rrect(c, x + 6, y + 8, 640, 88, 4, fill='#6b5a3a', fa=.2 * k, a=k); box(c, x, y, 640, 88, t, w=4.5, fill=PAPER, a=k, seed=110 + i); text(c, s if old > 0 else s2, x + 26, y + 58, 40, 500, 'ink', k * max(old, new))
            ks = ramp(t, b[1] + 1.0 + .75 * i, .3)
            c.save(); c.rotate(-7, x + 545, y + 46); st = 'PAST' if old > 0 else st; cc = 'c' if st == 'PAST' else 'g'; ww = 130 if st == 'PAST' else 184; ks *= max(old, new); box(c, x + 612 - ww, y + 20, ww, 50, t, w=4, a=k * ks, colour=cc, seed=120 + i); text(c, st, x + 612 - ww / 2, y + 57, 32, 700, cc, k * ks, 'center', kind='mono'); c.restore()
        kr = ramp(t, b[2] + 3.0, .8) * (1 - f)
        reader(c, 950, 560, 1.15, t, kr)
        text(c, 'can the tense still be read?', 1120, 380, 34, 600, 'ink', kr)
        for i, (lab, v, cc) in enumerate((('AIs that saw only the past tense', TENSE['past'], RUST), ('AIs that saw every tense', TENSE['all'], BLUE))):
            k = ramp(t, b[2] + 5.4 + 2.2 * i, .7) * (1 - f)
            inkbar(c, 1120, 500 + 190 * i, 540, 60, v * ramp(t, b[2] + 5.6 + 2.2 * i, 1.2), cc, k, t, lab, f'{100 * v:.0f}%', TENSE['luck'], 'luck' if i else None, 130 + i, 32)
        if f > 0:                                                     # the coat
            sw = 6 * math.sin(1.4 * t)
            c.save(); c.rotate(sw * .25, 760, 250)
            ink(c, [(760, 236), (760, 268)], t, 6, a=f, seed=140); ink(c, [(610, 330), (760, 268), (910, 330)], t, 7, a=f, seed=141)
            ink(c, [(620, 330), (520, 420), (450, 780), (530, 806), (590, 560), (580, 930), (940, 930), (930, 560), (990, 806), (1070, 780), (1000, 420), (900, 330), (830, 350), (760, 420), (690, 350)], t, 7, fill='#35507a', a=f, seed=142, closed=True)
            ink(c, [(690, 350), (740, 640), (736, 930)], t, 5, '#f1e6d0', f, 143); ink(c, [(830, 350), (782, 640), (786, 930)], t, 5, '#f1e6d0', f, 144)
            ink(c, [(742, 640), (740, 930), (786, 930), (784, 640), (764, 470)], t, 0, fill='#c9a08a', a=f, seed=145)
            box(c, 740, 700, 46, 78, t, w=3.5, fill=PAPER, a=f, seed=146)
            c.restore()
            z = ramp(t, b[3] + 7.4, .8, e_back)
            if z > .02:
                line(c, 790, 736, 1240, 420, INK, .5 * clamp(z), 3); line(c, 790, 776, 1240, 800, INK, .5 * clamp(z), 3)
                with xform(c, 1240, 380, max(.02, z)):
                    box(c, 0, 0, 440, 470, t, w=6, fill=PAPER, seed=147)
                    text(c, '60% wool', 220, 90, 46, 600, 'ink', 1, 'center'); text(c, '40% polyester', 220, 150, 46, 600, 'ink', 1, 'center')
                    ink(c, [(60, 230), (80, 310), (180, 310), (200, 230)], t, 6, seed=148); text(c, '30°', 130, 290, 38, 600, 'ink', 1, 'center')
                    ring(c, 310, 270, 42, t, w=6, seed=149); ink(c, [(262, 222), (358, 318)], t, 6, seed=150); ink(c, [(358, 222), (262, 318)], t, 6, seed=151)
                    scrawl(c, 'do not iron', 220, 410, 62, INK, 1, 'center')
        tag(c, 'the coat is our picture' if f > .5 else 'measured: Ravichander et al. (2021), Table 2, the simplest model', a=a * (1 if f > .5 else ramp(t, b[2], .6) + 0))


class Brain(Scene):
    """Pictures in, a scan out: many places can tell; only some line up with the quick answers."""
    b = B['Brain']; dur = END['Brain']; chapter = 2
    cues = [(0.2, 'whoosh'), (b[0] + 6.0, 'draw'), (b[1] + 6.4, 'pop')]
    SPOTS = [(-150, -30, 1), (-90, -110, 0), (-20, -40, 1), (-110, 50, 0), (40, -130, 0), (70, -20, 1), (130, -90, 0), (160, 10, 0), (20, 40, 0)]

    def pic(self, c, k, x, y, t, a):
        rrect(c, x + 8, y + 10, 300, 250, 4, fill='#6b5a3a', fa=.2 * a, a=a); box(c, x, y, 300, 250, t, w=6, fill=PAPER, a=a, seed=160 + k)
        with layer(c, a), xform(c, x + 150, y + 200, .8):
            if k == 0:
                dog(c, 0, 0, 1.0, t, 0)
            elif k == 1:                                              # a chair
                ink(c, [(-50, -170), (-50, 0)], t, 9, seed=170); ink(c, [(-50, -80), (50, -80), (50, 0)], t, 9, seed=171); ink(c, [(-50, -165), (-50, -80), (46, -80), (46, -92), (-36, -92), (-36, -165)], t, 5, fill='#b98a5a', seed=172, closed=True)
            elif k == 2:                                              # a fish
                ink(c, [(-90, -80), (-20, -130), (60, -90), (110, -130), (100, -30), (60, -70), (-20, -30)], t, 6, fill='#e8a15f', seed=173, closed=True); circle(c, -50, -88, 7, fill=INK)
            else:                                                     # a teapot
                ring(c, 0, -70, 66, t, ry=56, w=6, fill='#8fb3c7', seed=174); ink(c, [(60, -80), (112, -120)], t, 12, seed=175); ink(c, [(-60, -100), (-112, -90), (-100, -40), (-58, -44)], t, 8, seed=176); circle(c, 0, -134, 10, fill=INK)

    def draw(self, c, t):
        b = self.b
        head(c, t, '03', 'why keep it?', 'It happens in *brains* too')
        a = ramp(t, .4, .8)
        k = int(t / 2.6) % 4; f = (t / 2.6) % 1
        self.pic(c, k, MX + 20, 420, t, a * min(1, f * 6, (1 - f) * 6))
        text(c, ('alive', 'not alive', 'alive', 'not alive')[k], MX + 170, 740, 40, 600, 'f' if k % 2 == 0 else 'muted', a, 'center')
        arrowink(c, 480, 545, 610, 545, t, INK, a, 6, ramp(t, 1.4, .6))
        brain(c, 960, 590, 1.5, t, a)
        m = ramp(t, b[1] + 6.2, .8)
        for i, (x, y, yes) in enumerate(self.SPOTS):
            q = ramp(t, b[0] + 5.2 + .25 * i, .5, e_back); px, py = 960 + 1.5 * x, 590 + 1.5 * y
            if q > .02:
                p = .5 + .5 * math.sin(3 * t + i)
                circle(c, px, py, 34 * q, fill='#f2c14e', a=(.35 + .25 * p) * (1 if yes else 1 - .4 * m)); ring(c, px, py, 24 * q, t, w=5, fill='#f7d774', seed=180 + i, a=1 if yes else 1 - .35 * m)
                if yes and m > 0:
                    ring(c, px, py, 46, t, w=7, colour='f', a=m, seed=190 + i)
        k1 = ramp(t, b[0] + 6.0, .7)
        circle(c, 1420, 420, 22, fill='#f7d774', stroke=INK, sw=4, a=k1); text(c, 'the scan can tell', 1465, 432, 36, 600, 'ink', k1); text(c, 'alive from not alive', 1465, 476, 36, 600, 'ink', k1)
        ring(c, 1420, 610, 34, t, w=7, colour='f', a=m, seed=200); text(c, '…and it lines up with', 1465, 600, 31, 600, 'f', m); text(c, 'how fast others answer', 1465, 640, 31, 600, 'f', m)
        k3 = ramp(t, b[1] + 12.2, .7)
        circle(c, 1420, 770, 22, fill='#f7d774', stroke=INK, sw=4, a=.6 * k3); big(c, 'it’s there. Used? Unknown.', 1465, 782, 35, 'c', k3)
        tag(c, 'illustration, after Grootswagers et al. (2018); not where the places really are', a=a)


class Rule(Scene):
    """Read it: it's there. Change it: is it used? Then: where in the AI you change it matters."""
    b = B['Rule']; dur = END['Rule']; chapter = 3
    cues = [(0.2, 'whoosh'), (b[0] + 5.2, 'pop'), (b[1], 'whoosh_soft'), (b[2] + 1.0, 'draw')]

    def draw(self, c, t):
        b = self.b
        head(c, t, '04', 'change it and watch', 'Change it, and *watch*')
        a = ramp(t, .4, .8); f = ramp(t, b[1] - .3, 1.0, e_io); g = a * (1 - f)
        if g > 0:
            note(c, 170, 360, 'the missing word', 'is a verb', t, .95, -2, g); reader(c, 330, 720, 1.2, t, g)
            big(c, 'you can read it', 560, 690, 54, 'ink', g * ramp(t, b[0] + 1.6, .6)); big(c, 'it’s there', 560, 760, 54, 'f', g * ramp(t, b[0] + 2.6, .6))
            k = g * ramp(t, b[0] + 4.2, .7); ch = ramp(t, b[0] + 6.4, .4)
            line(c, 960, 350, 960, 900, 'faint', k, 4, dash=[14, 14])
            note(c, 1060, 360, 'the missing word', 'is a verb' if ch < .5 else 'is a noun', t, .95, 2, k, colour='sticky' if ch < .5 else '#f2b8a0', seed=8)
            arrowink(c, 1480, 470, 1600, 470, t, RUST, k * ramp(t, b[0] + 7.0, .4), 6, ramp(t, b[0] + 7.0, .5))
            scrawl(c, 'ran' if t < b[0] + 7.6 else 'path', 1700, 492, 96, BLUE if t < b[0] + 7.6 else 'c', k, 'center', 700)
            big(c, 'you change it, and something changes', 1060, 690, 46, 'ink', k * ramp(t, b[0] + 7.2, .6)); big(c, 'it’s used', 1060, 760, 54, 'f', k * ramp(t, b[0] + 8.2, .6))
        if f > 0:                                                     # the AI as twelve rooms in a row (BERT's twelve layers)
            x0, y0, w = 150, 470, 128
            u = ramp(t, b[2] + .8, .9, e_io); spot = lerp(11, 5.5, u)
            for i in range(12):
                near = clamp(1.3 - abs(i - spot)) if t < b[2] + .8 or u >= 1 else 0
                box(c, x0 + i * (w + 8), y0, w, 210, t, r=8, w=5, fill=mix(PAPER, '#f2c14e', .5 * near), a=f, seed=210 + i)
                for q in range(3):
                    circle(c, x0 + i * (w + 8) + w / 2, y0 + 50 + 55 * q, 12, fill=mix(BLUE, '#ffffff', .5 + .3 * math.sin(2 * t + i + q)), stroke=INK, sw=3, a=f)
            arrowink(c, x0, y0 + 262, x0 + 12 * (w + 8) - 10, y0 + 262, t, INK, f, 5, ramp(t, b[1] + .2, 1.2, e_io)); text(c, 'word goes in', x0, y0 + 312, 29, 500, 'muted', f); text(c, 'guess comes out', x0 + 12 * (w + 8) - 10, y0 + 312, 29, 500, 'muted', f, 'right')
            sx = x0 + spot * (w + 8) + w / 2
            rubber(c, sx + 24 * math.sin(6 * t), y0 - 40 + 5 * math.sin(9 * t), t, f, 1.2)
            big(c, 'rubbed out here: hardly any harm', min(sx + 60, 1790), y0 - 118, 48, 'ink', f * (1 - ramp(t, b[2] + .4, .4)) * ramp(t, b[1] + .6, .6), 'right')
            big(c, 'rubbed out here: a little harm', sx, y0 - 118, 48, 'y', ramp(t, b[2] + 4.4, .6), 'center')
            big(c, 'one spot, one job', 960, 900, 56, 'ink', window(t, b[1] + 3.6, b[2] + 1.0), 'center')
        tag(c, 'illustration; the phrase note, after Elazar et al. (2021), Sec. 7.2' if f > .5 else 'illustration', a=a)


class Caution(Scene):
    b = B['Caution']; dur = END['Caution']; chapter = 3
    cues = [(0.2, 'whoosh_soft'), (3.6, 'pop')]

    def draw(self, c, t):
        a = ramp(t, .3, .8)
        kicker(c, 'one caution', MX, 180, a, 'y', 22)
        big(c, 'An argument, not an experiment', MX, 262, 66, 'ink', ramp(t, .5, .8))
        for i, (s, y, x, r) in enumerate((('brain scans', '2018', 240, -7), ('useless tense', '2021', 560, 4), ('two notes', '2021', 880, -3))):
            k = ramp(t, 2.4 + .6 * i, .7, e_back)
            with layer(c, clamp(k)):
                c.save(); c.rotate(r, x + 140, 560); rrect(c, x + 8, 390 + 40 * (1 - k), 280, 370, 4, fill='#6b5a3a', fa=.2); box(c, x, 380 + 40 * (1 - k), 280, 370, t, w=5, fill=PAPER, seed=230 + i)
                text(c, s, x + 140, 450, 33, 600, 'ink', 1, 'center'); text(c, y, x + 140, 492, 26, 500, 'muted', 1, 'center', kind='mono')
                for q in range(7):
                    line(c, x + 34, 540 + 27 * q, x + 246 - 40 * (q % 3), 540 + 27 * q, 'faint', 1, 4)
                c.restore()
        k = ramp(t, 6.6, .8)
        arrowink(c, 1220, 570, 1340, 570, t, INK, k, 6, k)
        for i, (s, cc) in enumerate((('1  find it', BLUE), ('2  show it’s used', RUST))):
            kk = ramp(t, 7.0 + .9 * i, .6); box(c, 1380, 440 + 150 * i, 420, 110, t, r=16, w=6, fill='#fffaf0', a=kk, seed=240 + i, colour=cc); scrawl(c, s, 1406, 514 + 150 * i, 58, cc, kk, w=700)
        tag(c, ILLUS, a=a)


class End(Scene):
    b = B['End']; dur = END['End'] + 1.5
    fade_out = 1.6
    cues = [(0.3, 'whoosh_soft'), (4.0, 'pop'), (b[1] + .1, 'pop')]

    def draw(self, c, t):
        b = self.b
        kicker(c, 'a question to think about', MX, 170, ramp(t, .2, .7), 'y', 22)
        rich(c, 'Your phone knows the time in {y:Tokyo.}', MX, 262, 60, 1600, t, 2.2, .06, .5)
        rich(c, 'Is anything {c:using it} right now?', MX, 347, 60, 1600, t, 5.4, .06, .5)
        a = ramp(t, .5, .9)
        box(c, 240, 440, 270, 440, t, r=36, w=8, fill='#33456b', a=a, seed=250); box(c, 262, 480, 226, 350, t, r=12, w=4, fill=PAPER, a=a, seed=251)
        text(c, 'Tokyo', 375, 575, 40, 500, 'muted', a, 'center'); text(c, '09:24', 375, 655, 74, 700, 'ink', a, 'center')
        for i, s in enumerate(('alarm', 'calendar', 'weather', 'maps')):
            x, y = 1180, 482 + 122 * i; k = ramp(t, 4.6 + .4 * i, .7)
            arrowink(c, 540, 660, x - 130, y, t, 'muted', k * .8, 4, k, (-.05, -.02, .02, .05)[i], 260 + i, 0)
            scrawl(c, '?', lerp(540, x - 130, .55), lerp(660, y, .55) + (-14, -14, 46, 56)[i], 62, RUST, k * (.6 + .4 * math.sin(3 * t + i)), 'center')
            box(c, x - 120, y - 50, 240, 98, t, r=22, w=6, fill=('#f2c14e', '#a9c7b0', '#8fb3c7', '#e8a3a0')[i], a=k, seed=270 + i); text(c, s, x, y + 12, 38, 600, 'ink', k, 'center')
        k = ramp(t, b[1], .8)
        text(c, 'Hu, Jiang, Xie, Ratan Murty & Varma, November 2026', MX, 945, 28, 600, 'ink', k)
        text(c, 'arxiv.org/abs/2611.14483', MX, 985, 28, 500, 'g', k, kind='mono')
        text(c, 'an unofficial explainer, not made by the authors', 1800, 985, 21, 500, 'muted', k, 'right', kind='mono')
        tag(c, ILLUS, 1800, 945, a, 'right')
