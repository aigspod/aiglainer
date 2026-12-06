"""Cold open, title, how these models learn, the house (our analogy), two ways out, the trick (Fig. 1), why it can work."""
from tapekit import *


def hdr(scene, c, t, num, kick, title, sub=None):
    header(c, t, num, kick, title, sub=sub)


class ColdOpen(Scene):
    """Fig. 4 left crop: ACE2-ERA5 baseline, 1940-2020 mean 2 m temperature, CO2 held at 1940 minus historical (Sec. 4.2.2).
    The calendar is our picture; ppm values are rounded historical values (≈310 in 1940, ≈410 around 2019)."""
    dur = 36.0
    fade_in = 0.8
    cues = [(0.4, 'whoosh_soft'), (10.0, 'draw'), (20.0, 'pop'), (31.0, 'riser')]

    def draw(self, c, t):
        k1 = window(t, .2, 19.6, 1.2, .6)
        if k1 > 0:
            globe(c, 470, 560, 250, t, k1, .3 * ramp(t, 2, 6))
            text(c, 'one Earth, one history', 470, 885, 36, 400, 'muted', k1, 'center', kind='italic')
            rising(c, 820, 380, 470, 300, k1, ramp(t, 2.0, 6.0, e_io), ramp(t, 5.0, .8))
            tag(c, 'illustration: both rose over the same decades', 820, 780, k1 * ramp(t, 4, .8))
            # the calendar: CO2 read as a date
            kc = k1 * ramp(t, 10.2, .8, e_back)
            if kc > 0:
                flip = clamp((t - 13.5) / 2.5)
                ppm = int(round(lerp(310, 410, e_io(flip)))); yr = int(round(lerp(1940, 2019, e_io(flip))))
                calpage(c, 1660, 330, 250, 'CO₂', f'{ppm}', f'≈ {yr}', kc, -4)
                text(c, 'big number = late = warmer', 1660, 720, 30, 600, 'y', kc * ramp(t, 15.5, .6), 'center', kind='italic')
                tag(c, 'our picture: the CO₂ number as a calendar', 1660, 765, kc, 'center')
        k2 = ramp(t, 20.0, .9)
        if k2 > 0:
            text(c, 'CO₂ held at 1940  ·  oceans exactly as they were', W / 2, 260, 40, 600, 'ink', k2, 'center')
            fw, fh = figcard(c, 'fig4', 560, 330, w=800, a=k2, src=(0, 0, .44, 1), label='Fig. 4 (left): one AI model, 1940-2020 average')
            kb = ramp(t, 24.5, .7)
            text(c, 'blue: colder', 560 + fw + 50, 330 + fh * .45, 40, 700, '#5b8fd0', kb)
            text(c, 'than with the real CO₂', 560 + fw + 50, 330 + fh * .45 + 48, 28, 500, 'muted', kb)
            rich(c, 'A trick to fix that. {y:Does it work?}', W / 2, 960, 46, 1600, t, 31.2, .04, .5, ramp(t, 31.0, .5), 'center')


class Title(Scene):
    """Title card: the taped dial on the house (our analogy); no heat drawn into the house (it is added to the prediction)."""
    dur = 9.0
    fade_in = 0.2
    cues = [(0.0, 'impact')]

    def draw(self, c, t):
        house(c, 1110, 250, .95, ramp(t, 0.0, 1.2), t, outside=.8, attic=.9, indoor=.75, tape=ramp(t, 2.0, .8))
        calpage(c, 1690, 560, 170, 'CO\u2082', '410', '= late', ramp(t, 3.0, .7, e_back), 6)
        tag(c, ILLUS, 1480, 930, ramp(t, 1.5, .8), 'center')
        x0 = MX + 20
        kicker(c, 'an explainer of arXiv:2610.02252', x0, 300, ramp(t, 0.2, 0.8), 'muted', 18)
        k = ramp(t, 0.1, 1.0, e_expo)
        with layer(c, k):
            text(c, 'Why does this AI think', x0, 430 + (1 - k) * 40, 76, 700, 'ink', 1, tracking=-0.01)
            w = text(c, 'CO₂ is a calendar?', x0, 540 + (1 - k) * 40, 92, 400, 'y', 1, kind='italic')
        swash(c, x0, x0 + w, 575, 'y', ramp(t, .9, .9), 1, w=10)
        text(c, 'and a trick to fix it: tape over the dial', x0, 670, 34, 400, 'muted', ramp(t, 1.6, .8), kind='italic')


class HowTheyLearn(Scene):
    """Background: autoregressive emulators such as ACE2 (Sec. 4.2, App. C, Table 2). Diagram: illustration."""
    dur = 38.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (11.5, 'pop'), (24.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '01', 'the question', 'How these models *learn*')
        emulator(c, MX, 330, .98, ramp(t, .4, 1.0), t, out=ramp(t, 11.5, .8))
        x = 1340
        if t < 23.6:
            for i, (s, ti) in enumerate((('predict', 12.0), ('check', 13.2), ('adjust', 14.4))):
                ki = window(t, ti, 23.2, .5, .5)
                if ki > 0:
                    on = t > 15.5 and int((t - 15.5) * 1.6) % 3 == i
                    panel(c, x, 370 + i * 130, 440, 96, ki, stroke='y' if on else 'line')
                    text(c, s, x + 220, 432 + i * 130, 42, 500, 'ink', ki, 'center')
            kd = window(t, 16.0, 23.2, .5, .5)
            text(c, 'over decades of records', x + 220, 800, 30, 500, 'muted', kd, 'center', kind='italic')
            text(c, '= continuing history', x + 220, 860, 34, 600, 'y', kd * ramp(t, 19.5, .6), 'center')
        k = ramp(t, 24.0, .7)
        if k > 0:
            panel(c, x - 20, 380, 500, 190, k, stroke='f')
            text(c, 'forecast', x + 12, 445, 44, 400, 'f', k, kind='italic'); text(c, 'what comes next?', x + 12, 510, 32, 500, 'ink', k)
        k = ramp(t, 26.5, .7)
        if k > 0:
            panel(c, x - 20, 610, 500, 190, k, stroke='y')
            text(c, 'what if', x + 12, 675, 44, 400, 'y', k, kind='italic'); text(c, 'change one thing, keep the rest', x + 12, 740, 28, 500, 'ink', k)
            text(c, 'what if we emit more, or less?', x + 230, 860, 30, 500, 'muted', ramp(t, 31.0, .6), 'center', kind='italic')
        tag(c, 'illustration', MX, 1000, ramp(t, 1, .8))


class TheHouse(Scene):
    """Our analogy (illustration): milder winters = warming seas, insulation = CO2, smart thermometer = the AI."""
    dur = 70.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (13.0, 'draw'), (20.0, 'pop'), (39.0, 'impact'), (51.0, 'pop'), (59.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '02', 'the house', 'Two causes, *one* history')
        yrs = ramp(t, 13.2, 6.0, e_io)
        house(c, MX + 30, 300, .95, ramp(t, .4, 1.0), t, outside=.15 + .75 * yrs, attic=.15 + .8 * yrs, indoor=.35 + .5 * yrs,
              think=window(t, 39.0, 50.6, .7, .6), cold=ramp(t, 46.5, 1.5))
        text(c, 'smart thermometer: predicts the next hour', MX + 30 + .95 * 220, 300 + .95 * 640, 24, 600, BASE, ramp(t, 3.0, .7) * (1 - ramp(t, 50.5, .5)), 'center', kind='mono')
        x = 1080
        if t < 50.8:
            kc = window(t, 13.0, 50.6, .6, .5)
            if kc > 0:
                text(c, f'year {int(1 + 39 * yrs)}', x, 360, 30, 500, 'muted', kc, kind='mono')
                rising(c, x, 400, 600, 260, kc, yrs, kc, names=('more insulation', 'milder winters'), colors=('#e3a75a', '#9cc4f2'), years=False)
            kq = window(t, 20.0, 38.6, .6, .5)
            if kq > 0:
                rich(c, 'Which one gets the {y:credit}?', x, 790, 40, 760, t, 21.5, .04, .5, kq)
            kp = window(t, 29.0, 38.6, .6, .5)
            if kp > 0:
                calpage(c, x + 640, 720, 120, 'attic', 'thick', '= late', kp, 5)
                text(c, 'it reads the attic like a calendar', x, 860, 30, 500, 'ink', kp)
                text(c, '…and passes every test from the house’s own past', x, 905, 26, 500, 'muted', kp * ramp(t, 31.5, .6), kind='italic')
            kw = window(t, 39.0, 50.6, .6, .5)
            if kw > 0:
                panel(c, x - 20, 740, 760, 200, kw, stroke='c')
                rich(c, 'what if: {c:no new insulation}, mild winters?', x + 10, 800, 32, 720, t, 39.4, .03, .4, kw)
                text(c, 'true answer: a little cooler', x + 10, 860, 30, 600, 'f', kw * ramp(t, 44.5, .6))
                text(c, 'its answer: a cold house', x + 10, 908, 30, 600, 'c', kw * ramp(t, 47.0, .6))
        km = ramp(t, 51.0, .7)
        if km > 0:
            for i, (a_, b_, cl, ti) in enumerate((('mild winters', 'warming seas', SSTC, 51.0), ('insulation', 'CO₂', CO2C, 53.0),
                                                   ('thermometer', 'the AI', BASE, 57.0))):
                ki = ramp(t, ti, .6)
                text(c, a_, x, 400 + i * 100, 42, 500, 'ink', ki); text(c, '=  ' + b_, x + 330, 400 + i * 100, 42, 600, cl, ki)
            kd = ramp(t, 59.5, .7)
            if kd > 0:
                panel(c, x - 20, 690, 760, 250, kd, stroke='y')
                kicker(c, 'one difference', x + 10, 740, kd, 'y', 20)
                text(c, 'house: winters ignore the attic', x + 10, 800, 32, 500, 'ink', ramp(t, 59.9, .6))
                text(c, 'Earth: the seas warmed because of CO₂', x + 10, 850, 32, 500, 'ink', ramp(t, 61.5, .6))
                text(c, 'the what-if pulls them apart on purpose', x + 10, 905, 28, 500, 'y', ramp(t, 63.5, .6), kind='italic')
        tag(c, ILLUS, MX, 1000, ramp(t, 1, .8))


class TwoWays(Scene):
    """Sec. 1-2; Clark et al. 2026 (arXiv:2606.07928) ran random-CO2 physics simulations. Icons: illustration."""
    dur = 44.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (9.5, 'pop'), (22.0, 'pop'), (29.0, 'impact')]

    def draw(self, c, t):
        hdr(self, c, t, '03', 'two ways out', 'Untangle them *how*?')
        w = (W - 2 * MX - 60) / 2
        x1, x2, y = MX, MX + w + 60, 320
        k1 = ramp(t, .5, .8)
        if k1 > 0:
            panel(c, x1, y, w, 620, k1, stroke='y' if t < 29 else 'line')
            kicker(c, 'way 1', x1 + 40, y + 60, k1, 'y', 22)
            text(c, 'an experiment', x1 + 40, y + 120, 50, 600, 'ink', k1)
            for i in range(3):
                roll = clamp((t - 1.5 - i * .3) / 1.6)
                die(c, x1 + 110 + i * 130, y + 230, 90, (3, 6, 1)[i] if roll >= 1 else int(t * 12 + i * 3) % 6 + 1, k1, (1 - roll) * 300 + (8, -6, 12)[i])
            text(c, 'insulation in random years', x1 + 40, y + 330, 28, 500, 'muted', k1)
            kk = ramp(t, 9.5, .7)
            text(c, 'climate: physics models,', x1 + 40, y + 400, 30, 600, 'ink', kk)
            text(c, 'CO₂ set at random', x1 + 40, y + 440, 30, 600, CO2C, kk)
            note(c, 'Clark et al. 2026, arXiv:2606.07928', x1 + 40, y + 478, kk, 17)
            for i, (s, ti) in enumerate((('expensive', 22.0), ('none for the real past', 24.0))):
                text(c, '× ' + s, x1 + 40 + i * 260, y + 560, 28, 600, 'c', ramp(t, ti, .6))
        k2 = ramp(t, 29.0, .8)
        if k2 > 0:
            panel(c, x2, y, w, 620, k2, stroke=RR)
            kicker(c, 'way 2', x2 + 40, y + 60, k2, RR, 22)
            text(c, 'know the first effect', x2 + 40, y + 120, 50, 600, 'ink', k2)
            batt(c, x2 + 60, y + 210, 160, 90, k2)
            arrow(c, x2 + 240, y + 255, x2 + 330, y + 255, RR, k2, 5, head=16)
            calc(c, x2 + 350, y + 170, .8, ramp(t, 37.0, .7))
            text(c, 'a builder’s calculator', x2 + 350 + 60, y + 360, 22, 600, 'muted', ramp(t, 37.0, .7), 'center', kind='mono')
            text(c, 'heat kept in, each hour,', x2 + 40, y + 430, 32, 600, RR, ramp(t, 33.0, .6))
            text(c, 'on a typical day', x2 + 40, y + 475, 32, 600, RR, ramp(t, 34.5, .6))
            text(c, 'not everything about the house', x2 + 40, y + 550, 26, 500, 'muted', ramp(t, 31.5, .6), kind='italic')
        tag(c, 'icons: illustration', MX, 1000, k1)


class TapeOver(Scene):
    """Eq. 3.3-3.4; Fig. 1 crop (b, c); App. E.1 (CO2's radiative heating per layer, added every six hours).
    The thermometer numbers are an illustration."""
    dur = 74.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (3.5, 'draw'), (12.5, 'pop'), (27.0, 'pop'), (38.0, 'pop'), (47.0, 'whoosh_soft'), (62.5, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '04', 'the trick', 'Tape over the *dial*')
        kh = window(t, .4, 46.6, .8, .6)
        if kh > 0:
            wi = ramp(t, 38.5, 1.5, e_io)
            house(c, MX, 300, .62, kh, t, outside=.9, attic=lerp(.95, .35, wi), indoor=.59, tape=ramp(t, 4.5, 1.2))
            text(c, 'the real house' if wi < .5 else 'the attic you ask about', MX + .62 * 380, 300 + .62 * 640, 24, 600, 'muted', kh, 'center', kind='mono')
            x = 700
            steps = (('1', 'tape over the insulation reading', 3.5), ('2', 'add the calculator’s heat {y:on top of the prediction}', 12.5),
                     ('3', 'grade the sum against {y:the same records}', 27.0))
            for i, (n, s, ti) in enumerate(steps):
                ki = kh * ramp(t, ti, .7, e_expo)
                if ki > 0:
                    on = t >= ti and (i == 2 or t < (12.5, 27.0)[i]) and t < 38.0
                    panel(c, x, 300 + i * 125, 1100, 105, ki, stroke='y' if on else 'line')
                    text(c, n, x + 45, 300 + i * 125 + 74, 60, 300, 'y', ki, kind='italic')
                    rich(c, s, x + 110, 300 + i * 125 + 66, 32, 960, t, ti + .2, .03, .4, ki)
            ks = kh * ramp(t, 15.0, .8)
            if ks > 0:
                if t < 21.5:
                    hand = 2
                elif t < 38.0:
                    hand = lerp(2, -1, ramp(t, 23.0, 1.2, e_io)) if t < 26.0 else lerp(-1, 2, ramp(t, 26.0, .8))
                else:
                    hand = lerp(2, -3, wi)
                sumstrip(c, MX + 40, 760, ks, t, 17, round(hand), rec=19, k_hand=ramp(t, 16.5, .6), k_sum=ramp(t, 19.0, .6),
                         k_rec=ramp(t, 28.0, .7) * (1 - ramp(t, 38.0, .5)))
                if 21.5 < t < 27.0:
                    text(c, 'thinner real attic: negative', MX + 40 + 410, 1000, 24, 600, RR, ramp(t, 23.0, .5) * (1 - ramp(t, 26.4, .5)), 'center', kind='mono')
            text(c, 'no new training runs', 1800, 1000, 28, 600, RR, kh * ramp(t, 33.0, .6) * (1 - ramp(t, 38.0, .5)), 'right', kind='italic')
            kw = kh * ramp(t, 38.0, .7)
            if kw > 0:
                panel(c, 1340, 760, 460, 190, kw, stroke='y')
                kicker(c, 'to ask a what-if', 1370, 805, kw, 'y', 20)
                text(c, 'tape stays on', 1370, 860, 32, 600, 'ink', kw)
                text(c, 'change only the heat', 1370, 905, 30, 500, RR, ramp(t, 40.5, .6))
            tag(c, ILLUS + '; numbers made up', MX, 1040, kh)
        ke = window(t, 47.0, 62.2, .8, .6)
        if ke > 0:
            emulator(c, 300, 300, 1.15, ke, t, tape=ramp(t, 48.0, 1.0), heat=ramp(t, 55.0, 2.0, e_io))
            text(c, 'added every six hours', 300 + 1.15 * 908, 300 + 1.15 * 150, 28, 600, RR, ke * ramp(t, 57.5, .6), 'center', kind='italic')
            tag(c, 'illustration of Eq. 3.3', MX, 1000, ke)
        kf = ramp(t, 62.6, .9)
        if kf > 0:
            fx, fy, fwid = 210, 320, 1500
            fw, fh = figcard(c, 'fig1', fx, fy, w=fwid, a=kf, label='Fig. 1: (a) pretraining, (b) the reroute, (c) the what-if')
            for (x0, x1, ti) in ((.228, .598, 66.0), (.6, .985, 70.0)):
                kk = ramp(t, ti, .7)
                if kk > 0:
                    rrect(c, fx + x0 * fwid, fy + .1 * fh, (x1 - x0) * fwid, .87 * fh, 14, stroke=RR, sw=5, a=kk)


class WhyItWorks(Scene):
    """Eq. 3.4 / Sec. 3.4 intuition. "Heat is heat" is our reading. App. E.1: RRTMG once, one climatological-mean state."""
    dur = 64.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (6.5, 'draw'), (16.5, 'pop'), (28.0, 'whoosh_soft'), (45.0, 'impact'), (55.0, 'pop')]

    def draw(self, c, t):
        hdr(self, c, t, '05', 'why it can work', 'Nothing left to *blame*?')
        k = window(t, .5, 27.6, .8, .6)
        if k > 0:
            y = 420
            boxes = (('the record', 'what happened', ERA, 6.5), ('heat handed in', 'from the calculator', RR, 8.5), ('what’s left', 'weather + response to heat', 'f', 11.0))
            xs = (MX + 40, MX + 600, MX + 1160)
            for i, ((a_, b_, cl, ti), x) in enumerate(zip(boxes, xs)):
                ki = k * ramp(t, ti, .7, e_expo)
                if ki > 0:
                    panel(c, x, y, 480, 200, ki, stroke=cl)
                    text(c, a_, x + 240, y + 90, 40, 650, cl, ki, 'center')
                    text(c, b_, x + 240, y + 145, 26, 500, 'muted', ki, 'center', kind='italic')
            text(c, '−', MX + 560, y + 120, 70, 300, 'ink', k * ramp(t, 8.5, .5), 'center')
            text(c, '=', MX + 1120, y + 120, 70, 300, 'ink', k * ramp(t, 11.0, .5), 'center')
            kc = k * ramp(t, 16.5, .7)
            if kc > 0:
                rich(c, '{y:if} the calculator is right: nothing left that moves with CO₂', W / 2, y + 310, 38, 1600, t, 16.6, .03, .4, kc, 'center')
            kn = k * ramp(t, 24.0, .6)
            if kn > 0:
                text(c, 'hold on to that “if”', W / 2, y + 400, 44, 400, 'y', kn, 'center', kind='italic')
                swash(c, W / 2 - 190, W / 2 + 190, y + 425, 'y', kn, 1, w=8)
        k2 = window(t, 28.0, 44.6, .8, .6)
        if k2 > 0:
            srcs = (('sun', 'y'), ('sea', SSTC), ('clouds', '#9cc4f2'), ('CO₂', CO2C))
            for i, (s, cl) in enumerate(srcs):
                ki = k2 * ramp(t, 33 + i * 1.4 + (3 if i == 3 else 0), .6)
                yy = 330 + i * 140
                panel(c, MX + 60, yy, 300, 96, ki, stroke=cl)
                text(c, s, MX + 210, yy + 62, 38, 650, cl, ki, 'center')
                arrow(c, MX + 380, yy + 48, 880, 590, cl, ki * .9, 4, head=14)
            panel(c, 900, 510, 360, 160, k2, stroke=SSTC)
            text(c, 'extra heat', 1080, 605, 46, 650, SSTC, k2, 'center')
            arrow(c, 1280, 590, 1440, 590, 'ink', k2, 5, head=18)
            text(c, 'the network', 1600, 580, 40, 600, BASE, k2, 'center'); text(c, 'has seen this', 1600, 630, 30, 500, 'muted', k2, 'center', kind='italic')
            rich(c, 'the cause, {y:translated} into heat', W / 2, 930, 38, 1500, t, 40.0, .03, .4, k2, 'center')
            tag(c, 'our reading, not a finding of the paper', MX, 1000, k2)
        k3 = ramp(t, 45.0, .8)
        if k3 > 0:
            nights = (('bitter night', '#9cc4f2', '+3°', 45.2), ('mild night', SSTC, '+1°', 46.8), ('calculator: typical day', RR, '+2°', 49.5))
            for i, (lab, cl, v, ti) in enumerate(nights):
                ki = k3 * ramp(t, ti, .6)
                yy = 330 + i * 150
                panel(c, MX + 20, yy, 760, 120, ki, stroke=cl)
                text(c, lab, MX + 60, yy + 75, 34, 600, cl, ki)
                text(c, v, MX + 740, yy + 78, 50, 700, cl, ki, 'right')
            tag(c, ILLUS + '; numbers made up', MX + 20, 820, k3)
            kp = ramp(t, 55.0, .8)
            if kp > 0:
                for i in range(7):
                    yy = 330 + i * 70
                    rrect(c, 1000, yy, 680, 56, 10, fill='panel', fa=.9 * kp)
                    rrect(c, 1000, yy, 680, 56, 10, stroke='line', sw=2, a=kp)
                    text(c, 'air layer', 1030, yy + 37, 22, 500, 'muted', kp, kind='mono')
                    text(c, 'fixed heating', 1650, yy + 37, 22, 600, RR, kp * ramp(t, 57 + i * .15, .4), 'right', kind='mono')
                text(c, 'one radiation calculation,', 1340, 860, 32, 600, RR, kp, 'center')
                text(c, 'once, on one average atmosphere', 1340, 905, 32, 600, RR, ramp(t, 58.0, .6), 'center')
                src(c, 'App. E.1 (RRTMG); layers drawn without values', 1000, 1000, kp)
