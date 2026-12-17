"""Scenes for `poke` (climflow): the experiment, the real maps (Figs. 2-4 as crops), the ocean, the verdict.
Our pictures (tiles, cards, the forecaster box) are labelled as illustrations; maps are the paper's figures.
Iterate with `make preview P=climflow/videos/poke SCENE=X T="2 8 14"`."""
from cfkit import *
import numpy as np

def remap(t, new, old):
    return float(np.interp(t, new, old))


TX, TY, TW, TH = 900, 230, 920, 560        # where the tile world sits in most scenes


def mark(c, fx, fy, x, y, w, h, color, a, r=34):
    """A ring on a figure crop at fraction (fx, fy) of the card drawn at (x, y, w, h)."""
    if a > 0:
        circle(c, x + fx * w, y + fy * h, r, stroke=color, sw=5, a=a, glow=8)


def world(c, t, a, hi=None, labels=None, x=TX, y=TY, w=TW, h=TH, ocean=0.0):
    tiles(c, x, y, w, h, a, hi, t, labels=labels, ocean=ocean)


class ColdOpen(Scene):
    """A dry Amazon tile, a far Tibet tile, a '?' arc between (illustration)."""
    dur = 52.0
    fade_in = 0.8
    cues = [(0.4, 'whoosh_soft'), (12.0, 'draw'), (33.2, 'pop'), (46.0, 'whoosh_soft')]

    def draw(self, c, t):
        t = remap(t, [0, 12.0, 23.0, 33.2, 46.0, 52.0], [0, 9.0, 14.5, 25.0, 36.0, 42.0])
        dry = ramp(t, 1.0, 3.0)
        world(c, t, ramp(t, 0.2, 1.2), {AMAZON: (WARM, dry), TIBET: (COOL, ramp(t, 5.0, 1.0))},
              {AMAZON: 'amazon', TIBET: 'tibetan plateau'} if t > 5.5 else {AMAZON: 'amazon'})
        ax, ay = tile_xy(AMAZON, TX, TY, TW, TH); bx, by = tile_xy(TIBET, TX, TY, TW, TH)
        k = ramp(t, 9.0, 2.0, e_io)
        if k > 0:
            pts = smooth_curve([(ax, ay - 20), ((ax + bx) / 2, ay - 330), (bx, by - 20)], 120)
            draw_poly(c, pts, 'y', .9, 4, prog=k, dash=[14, 12])
            text(c, '?', (ax + bx) / 2, ay - 250, 90, 700, 'y', ramp(t, 10.5, .6), 'center')
        tag(c, 'illustration: the 46 land regions of the study', TX, TY + TH + 110, ramp(t, 3.0, .8))
        k1 = window(t, 0.8, 14.0, .8, .5)
        if k1 > 0:
            text(c, 'a dry year', MX + 20, 440, 80, 700, 'ink', k1)
            text(c, 'in the forest…', MX + 20, 540, 80, 400, 'y', k1 * ramp(t, 2.0, .7), kind='italic')
            text(c, '~15,000 km away', MX + 20, 650, 34, 500, 'muted', k1 * ramp(t, 5.0, .7), kind='mono')
        k2 = window(t, 14.5, 25.0, .7, .5)
        if k2 > 0:
            rich(c, "You can't dry out a {y:rainforest}", MX + 20, 430, 50, 780, t, 14.6, .04, .5, k2)
            rich(c, 'to find out.', MX + 20, 500, 50, 780, t, 15.6, .04, .5, k2)
            rich(c, 'Records show places moving {m:together}, not {y:why}.', MX + 20, 610, 36, 780, t, 19.0, .03, .5, k2)
        k3 = ramp(t, 25.0, .8)
        if k3 > 0:
            rich(c, '{g:Train an AI} to forecast next month.', MX + 20, 420, 44, 800, t, 25.2, .04, .5, k3)
            rich(c, '{y:Edit} the forest’s past, a little.', MX + 20, 490, 44, 800, t, 28.0, .04, .5, k3)
            rich(c, 'Watch {c:everywhere else}.', MX + 20, 560, 44, 800, t, 31.0, .04, .5, k3)
            ripple(c, ax, ay, t, 28.5, LEAF, k3, 110)
            ripple(c, bx, by, t, 30.5, COOL, k3 * .8, 80)
            kq = ramp(t, 36.0, .8)
            if kq > 0:
                panel(c, MX, 650, 800, 200, kq, stroke='y')
                rich(c, 'How the planet is {y:wired}?', MX + 36, 730, 40, 740, t, 36.1, .04, .5, kq)
                rich(c, 'Or how the AI {g:thinks}?', MX + 36, 800, 40, 740, t, 38.0, .04, .5, kq)


class Title(TitleCard):
    dur = 9.0


class FarApart(Scene):
    """Neighbours share weather; El Niño links far places; three explanations (illustration)."""
    dur = 46.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (9.0, 'pop'), (25.5, 'draw'), (38.0, 'pop')]

    def draw(self, c, t):
        header(c, t, '01', 'the question', 'Far apart, *linked*')
        k1 = window(t, 0.5, 24.5, .8, .6)
        if k1 > 0:
            # neighbours: two adjacent tiles sharing a cloud
            for j, xx in enumerate((300, 420)):
                rrect(c, xx, 430, 100, 100, 22, fill='#6f6a73', fa=.9 * k1)
            circle(c, 410, 400, 60, fill='ink', a=.35 * k1 * ramp(t, 2.0, .8))
            text(c, 'neighbours', 410, 600, 26, 500, 'muted', k1, 'center', kind='mono')
            # far link: El Niño
            kp = ramp(t, 9.0, 1.0)
            glow_x, glow_y = 980, 520
            p = skia.Paint(AntiAlias=True)
            p.setShader(skia.GradientShader.MakeRadial((glow_x, glow_y), 200, [col(WARM, .5 * kp * k1), col(WARM, 0)]))
            c.drawCircle(glow_x, glow_y, 200, p)
            text(c, 'tropical Pacific runs warm', glow_x, glow_y + 10, 28, 600, WARM, kp * k1, 'center')
            text(c, 'El Niño', glow_x, glow_y - 40, 40, 400, WARM, kp * k1, 'center', kind='italic')
            for i, (tx, ty) in enumerate(((1420, 360), (1560, 560), (1380, 720))):
                kk = ramp(t, 11.0 + i * .7, 1.0, e_io) * k1
                arrow(c, glow_x + 190, glow_y, tx - 40, ty, COOL, kk, 4, head=16, prog=kk)
                rrect(c, tx - 30, ty - 30, 60, 60, 14, fill=COOL, fa=.8 * kk)
            text(c, 'rain shifts far away', 1480, 830, 26, 500, COOL, ramp(t, 13.0, .8) * k1, 'center', kind='mono')
            kt = ramp(t, 19.0, .8) * k1
            if kt > 0:
                text(c, 'teleconnection', W / 2, 920, 52, 400, 'y', kt, 'center', kind='italic')
                text(c, 'places far apart whose climate is linked', W / 2, 970, 26, 500, 'muted', kt, 'center')
            tag(c, 'illustration', 980, 780, kp * k1, 'center')
        k2 = ramp(t, 25.5, .8)
        if k2 > 0:
            labs = [('the first pushes the second', 25.8, 'A', 'B', None), ('the second pushes the first', 28.5, 'B', 'A', None),
                    ('a third player pushes both', 31.5, 'A', 'B', 'C')]
            for i, (s, t0, p, q, third) in enumerate(labs):
                kk = ramp(t, t0, .8, e_expo)
                if kk <= 0:
                    continue
                x = MX + 60 + i * 580
                panel(c, x, 360, 520, 420, kk, stroke='y' if third else 'line')
                with layer(c, kk):
                    circle(c, x + 120, 520, 46, fill='#6f6a73'); text(c, 'A', x + 120, 535, 40, 700, 'ink', 1, 'center')
                    circle(c, x + 400, 520, 46, fill='#6f6a73'); text(c, 'B', x + 400, 535, 40, 700, 'ink', 1, 'center')
                    if third:
                        circle(c, x + 260, 690, 46, fill=WARM); text(c, '?', x + 260, 705, 40, 700, 'bg0', 1, 'center')
                        arrow(c, x + 230, 660, x + 140, 560, WARM, 1, 4, head=16)
                        arrow(c, x + 290, 660, x + 380, 560, WARM, 1, 4, head=16)
                    elif p == 'A':
                        arrow(c, x + 175, 520, x + 345, 520, 'ink', 1, 4, head=16)
                    else:
                        arrow(c, x + 345, 520, x + 175, 520, 'ink', 1, 4, head=16)
                    text(c, s, x + 260, 440, 26, 500, 'y' if third else 'ink', 1, 'center')
            kh = ramp(t, 38.0, .8)
            if kh > 0:
                text(c, 'keep the third player in mind', W / 2, 880, 40, 400, WARM, kh, 'center', kind='italic')


class Forecaster(Scene):
    """46 land regions -> the AI -> next month (Problem Formulation; Table 1 R2 averaged by us)."""
    dur = 51.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (10.5, 'pop'), (21.5, 'draw'), (38.5, 'count')]

    def draw(self, c, t):
        t = remap(t, [0, 10.5, 21.5, 38.5, 51.0], [0, 8.0, 18.5, 30.0, 46.0])
        header(c, t, '01', 'the question', 'The *forecaster*')
        k = ramp(t, 0.6, 1.0)
        tiles(c, MX + 20, 300, 720, 360, k, {AMAZON: (WARM, 1), CAFR: (LEAF, 1), TIBET: (COOL, 1)}, t,
              labels={AMAZON: 'amazon', CAFR: 'central africa', TIBET: 'tibetan plateau'})
        text(c, '46 land regions', MX + 380, 760, 30, 600, 'ink', ramp(t, 1.5, .6), 'center', kind='mono')
        tag(c, ILLUS, MX + 380, 800, ramp(t, 2.0, .6), 'center')
        kr = window(t, 8.0, 18.3, .8, .5)
        if kr > 0:
            for i, s in enumerate(['temperature', 'rain', 'soil water', 'leafiness', '… vs. normal for the month']):
                kk = ramp(t, 8.3 + i * .5, .6) * kr
                pill(c, 950, 330 + i * 70, s, 'y' if i == 4 else 'g', kk, filled=False, size=22)
        kf = ramp(t, 18.5, .9)
        if kf > 0:
            kw = kf * window(t, 18.5, 29.7, .8, .5)
            forecaster(c, 1060, 320, 360, 220, kw, ramp(t, 19.5, 1.0))
            arrow(c, 840, 430, 1040, 430, 'muted', kw, 4, head=16, prog=kf)
            for i, s_ in enumerate(['reading order 1: by distance', 'reading order 2: where rain comes from']):
                pill(c, 1000, 640 + i * 64, s_, 'g', kw * ramp(t, 20.5 + i * 1.5, .6), filled=False, size=20)
            text(c, 'next month, vs normal:', 1480, 400, 28, 600, 'ink', kw * ramp(t, 25.0, .6))
            text(c, 'temperature, air dryness', 1480, 440, 28, 600, 'ink', kw * ramp(t, 25.0, .6))
        ks = ramp(t, 30.0, .8)
        if ks > 0:
            text(c, 'scored on the last five years, kept aside', 950, 330, 28, 500, 'muted', ks, kind='mono')
            # average R2 over temperature and dryness, Table 1: ClimFlow 0.884/0.900, FairGP 0.829/0.830
            for i, (lab, v, colr, t0) in enumerate([('this AI', 0.892, 'g', 30.5), ('best tested rival', 0.829, 'muted', 35.0)]):
                kk = ramp(t, t0, 1.2, e_out)
                y = 400 + i * 130
                text(c, lab, 950, y + 40, 28, 600, colr, ks * ramp(t, t0, .5))
                rrect(c, 1180, y, 600 * v * kk, 56, 8, fill=colr, fa=.85 * ks)
            text(c, 'about nine-tenths', 1180 + 600 * 0.892 * ramp(t, 30.5, 1.2) - 20, 438, 26, 700, 'bg0', ks * ramp(t, 31.5, .5), 'right')
            text(c, 'a bit over eight-tenths', 1180 + 600 * 0.829 * ramp(t, 35.0, 1.2) - 20, 568, 26, 700, 'bg0', ks * ramp(t, 36.0, .5), 'right')
            note(c, 'share of variation explained (R², average of temperature and dryness), Table 1', 950, 640, ks, 16)


class TwoCopies(Scene):
    """The edit: two copies of the recent records, one with a greener Amazon; same forecaster; compare (Eq. 12-13)."""
    dur = 48.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (6.5, 'pop'), (17.5, 'draw'), (26.0, 'pop'), (32.5, 'draw')]

    def draw(self, c, t):
        header(c, t, '02', 'the experiment', 'Two *copies*')
        k = window(t, 0.6, 32.0, .8, .6)
        if k > 0:
            cards(c, 200, 320, k * ramp(t, 0.8, .8), 0.0, 1.0, title='copy 1: as recorded')
            cards(c, 200, 620, k * ramp(t, 2.0, .8), ramp(t, 7.0, 1.0), 1.0, title='copy 2: one edit')
            if t > 7.0:
                note(c, '+ half a typical swing in leaf cover, same in every month it reads', 560, 760, k * ramp(t, 9.0, .6), 18, 'y')
            kf = ramp(t, 17.5, .9) * k
            forecaster(c, 900, 420, 320, 200, kf, ramp(t, 18.5, 1.0))
            arrow(c, 520, 410, 880, 480, 'muted', kf, 3, head=14, prog=kf)
            arrow(c, 520, 710, 880, 560, 'muted', kf, 3, head=14, prog=kf)
            ko = ramp(t, 20.0, .8) * k
            for i, (lab, yy) in enumerate((('forecast 1', 360), ('forecast 2', 640))):
                tiles(c, 1340, yy, 440, 220, ko, {TIBET: (COOL, ramp(t, 26.0, .8) if i else 0)}, t, size=13)
                text(c, lab, 1560, yy + 270, 22, 500, 'muted', ko, 'center', kind='mono')
            bx, by = tile_xy(TIBET, 1340, 640, 440, 220)
            ripple(c, bx, by, t, 26.0, COOL, ko, 70)
            kd = ramp(t, 26.5, .7) * k
            if kd > 0:
                text(c, 'any difference = the one edit', 1560, 1000 - 40, 28, 600, 'y', kd, 'center')
            tag(c, ILLUS, MX, 960, k * ramp(t, 3.0, .6))
        km = ramp(t, 32.5, .9)
        if km > 0:
            world(c, t, km, {AMAZON: (WARM, 1), TIBET: (COOL, 1), 35: (COOL, .8), 30: (COOL, .6), CAFR: (LEAF, .7)}, x=500, y=330, w=920, h=460)
            ax, ay = tile_xy(AMAZON, 500, 330, 920, 460)
            for j, tgt in enumerate((TIBET, 35, CAFR, 30)):
                bx, by = tile_xy(tgt, 500, 330, 920, 460)
                kk = ramp(t, 33.5 + j * .5, 1.0, e_io) * km
                pts = smooth_curve([(ax, ay), ((ax + bx) / 2, min(ay, by) - 120), (bx, by)], 60)
                draw_poly(c, pts, 'y', .8 * kk, 3, prog=kk)
            text(c, 'a map of who moves whom, inside the forecaster', W / 2, 900, 32, 600, 'ink', ramp(t, 36.0, .7) * km, 'center')
            tag(c, 'illustration (arrows sketched, not data)', W / 2, 950, km, 'center')


class AmazonMap(Scene):
    """Fig. 4 left: Amazon leaf-cover nudge -> next-month temperature forecast."""
    dur = 30.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (10.0, 'pop'), (19.0, 'draw')]

    def draw(self, c, t):
        header(c, t, '02', 'the experiment', 'Nudge the *Amazon*')
        k = ramp(t, 0.6, 1.0)
        w, h = figcard(c, 'p7_x292', MX + 20, 270, w=1060, a=k, label='Fig. 4, left: Amazon leaf-cover edit → temperature forecast')
        for (fx, fy, colr, t0) in ((.818, .253, 'c', 10.2), (.728, .256, COOL, 12.5), (.552, .416, 'y', 14.5)):
            mark(c, fx, fy, MX + 20, 270, w, h, colr, ramp(t, t0, .5) * window(t, t0, 19.0, .5, .6))
        x0 = MX + 20 + 1060 + 70
        kk = ramp(t, 1.5, .8)
        rich(c, 'darker = the forecast moved more', x0, 330, 30, 560, t, 1.6, .03, .5, kk)
        note(c, 'this map’s own colour scale', x0, 370, kk, 17)
        for i, (s, colr, t0) in enumerate([('most: East Asia', 'c', 10.2), ('less: Tibetan Plateau', COOL, 12.5),
                                            ('less again: Central Africa', 'y', 14.5)]):
            kk = ramp(t, t0, .7, e_expo)
            if kk > 0:
                pill(c, x0, 460 + i * 80, s, colr, kk, filled=False, size=22)
        kr = ramp(t, 19.0, .8)
        if kr > 0:
            panel(c, x0 - 10, 720, 600, 220, kr, stroke='y')
            rich(c, 'a route proposed earlier:', x0 + 20, 780, 26, 560, t, 19.1, .03, .5, kr)
            rich(c, '{y:Amazon} → {f:Central Africa} → {c:Tibet}', x0 + 20, 840, 32, 560, t, 20.5, .04, .5, kr)
            note(c, 'Liu et al. 2023, cited in the paper', x0 + 20, 900, kr, 16)


class Relay(Scene):
    """Fig. 4 right: the replay at Central Africa (App. K)."""
    dur = 38.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (8.0, 'pop'), (20.5, 'pop'), (29.0, 'stamp_soft')]

    def draw(self, c, t):
        header(c, t, '02', 'the experiment', 'A *relay*?')
        k1 = window(t, 0.6, 8.1, .8, .5)
        if k1 > 0:
            world(c, t, k1, {AMAZON: (WARM, 1), CAFR: (LEAF, 1), TIBET: (COOL, 1)}, {AMAZON: 'amazon', CAFR: 'africa', TIBET: 'tibet'}, x=420, y=320, w=1080, h=540)
            pts = [tile_xy(i, 420, 320, 1080, 540) for i in (AMAZON, CAFR, TIBET)]
            for j in range(2):
                (x0, y0), (x1, y1) = pts[j], pts[j + 1]
                kk = ramp(t, 2.0 + j * 1.5, 1.2, e_io) * k1
                arrow(c, x0 + 20, y0 - 10, x1 - 20, y1 - 10, 'y', kk, 4, head=16, prog=kk, dash=[12, 10])
            tag(c, ILLUS, 960, 960, k1, 'center')
        k = ramp(t, 8.1, 1.0)
        if k > 0:
            w, h = figcard(c, 'p7_x293', MX + 20, 270, w=1060, a=k, label='Fig. 4, right: Central Africa leaf-cover edit (edited region in red)')
            mark(c, .602, .445, MX + 20, 270, w, h, LEAF, ramp(t, 9.0, .5) * window(t, 9.0, 20.0, .5, .5))
            mark(c, .728, .256, MX + 20, 270, w, h, COOL, ramp(t, 20.5, .5) * window(t, 20.5, 29.0, .5, .6))
            x0 = MX + 20 + 1060 + 70
            rich(c, 'a separate run: edit {f:Central Africa}', x0, 330, 30, 560, t, 8.2, .03, .5, k)
            rich(c, 'sized to match the local change the Amazon edit caused there', x0, 380, 24, 560, t, 10.5, .03, .5, k * .85)
            kk = ramp(t, 20.5, .7)
            if kk > 0:
                pill(c, x0, 480, 'Tibet’s forecast moves too', COOL, kk, filled=False, size=24)
                note(c, 'this map’s own colour scale', x0, 560, kk, 17)
            ks = ramp(t, 29.0, .7, e_back)
            if ks > 0:
                panel(c, x0 - 10, 640, 600, 200, ks, stroke='y')
                text(c, 'a candidate stop', x0 + 20, 710, 40, 400, 'y', ks, kind='italic')
                text(c, 'consistent with a relay, not proof', x0 + 20, 770, 26, 500, 'ink', ks)


class Checks(Scene):
    """Fig. 2 (a) trained vs (b) part of the learned weights reset to random; App. G, App. J."""
    dur = 45.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (15.0, 'pop'), (25.2, 'pop'), (34.2, 'draw')]

    def draw(self, c, t):
        t = remap(t, [0, 15.0, 25.2, 34.2, 45.0], [0, 14.0, 23.0, 30.0, 46.0])
        header(c, t, '03', 'their checks', 'Did they *check*?')
        ka = ramp(t, 0.6, 1.0)
        k = window(t, 0.6, 29.9, .8, .6)
        if k > 0:
            figcard(c, 'p6_x291', 130, 290, w=800, a=k * ka, label='Fig. 2 (a): Amazon rain edit, trained (scale 0 to 0.009)')
            kb = ramp(t, 5.0, 1.0) * k
            figcard(c, 'p6_x290', 990, 290, w=800, a=kb, label='Fig. 2 (b): same edit, part scrambled (scale 0 to 3)')
            kx = ramp(t, 14.0, .7) * k
            if kx > 0:
                pill(c, 990, 850, 'broad pattern fades', 'c', kx, filled=False, size=22)
                pill(c, 990, 900, 'one region dominates', 'y', kx * ramp(t, 15.5, .6), filled=False, size=22)
                note(c, 'each map has its own colour scale: don’t compare shades', 130, 870, kx * ramp(t, 17.0, .6), 18, 'y')
            kn = ramp(t, 23.0, .7) * k
            if kn > 0:
                pill(c, 130, 930, 'separate test: forecast errors ~5× larger', 'c', kn, filled=False, size=22)
                note(c, 'Fig. 5, App. G', 130, 1000, kn, 15)
        ko = ramp(t, 30.0, .9)
        if ko > 0:
            panel(c, MX + 120, 340, W - 2 * MX - 240, 440, ko)
            rich(c, 'Some of the map’s rankings agreed with', MX + 170, 450, 38, 1400, t, 30.1, .03, .5, ko)
            rich(c, 'statistical patterns in the {y:real records}.', MX + 170, 520, 38, 1400, t, 31.5, .03, .5, ko)
            rich(c, 'Overall, in the authors’ words: {c:“modest”}.', MX + 170, 650, 38, 1400, t, 35.0, .03, .5, ko)
            note(c, 'lagged correlation and PCMCI, App. J', MX + 170, 730, ko, 16)


class Ocean(Scene):
    """Land-only inputs; El Niño outside the forecaster's view (our reading)."""
    dur = 54.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (5.0, 'pop'), (12.5, 'draw'), (21.0, 'tick'), (38.0, 'pop')]

    def draw(self, c, t):
        header(c, t, '04', 'the catch', 'No *ocean*')
        k = window(t, 0.6, 37.9, .8, .6)
        if k > 0:
            frame = ramp(t, 5.0, 1.0)
            world(c, t, k, {AMAZON: (WARM, ramp(t, 21.0, .8)), TIBET: (COOL, ramp(t, 27.0, .8))}, x=380, y=350, w=1160, h=540)
            if frame > 0:
                rrect(c, 350, 290, 1220, 620, 30, stroke='g', sw=3, a=k * frame)
                text(c, 'what the forecaster sees: land only', 380, 335, 26, 600, 'g', k * frame, kind='mono')
            kp = ramp(t, 12.5, 1.0) * k
            if kp > 0:
                px, py = 1760, 600
                p = skia.Paint(AntiAlias=True)
                p.setShader(skia.GradientShader.MakeRadial((px, py), 160, [col(WARM, .55 * kp), col(WARM, 0)]))
                c.drawCircle(px, py, 160, p)
                text(c, 'El Niño', px, py - 10, 38, 400, WARM, kp, 'center', kind='italic')
                text(c, 'Pacific: not an input', px, py + 30, 20, 500, 'muted', kp, 'center', kind='mono')
            ax, ay = tile_xy(AMAZON, 380, 350, 1160, 540); bx, by = tile_xy(TIBET, 380, 350, 1160, 540)
            km = ramp(t, 21.0, 1.0) * k
            if km > 0:
                arrow(c, 1640, 640, ax + 30, ay, WARM, km, 3, head=14, prog=km, dash=[10, 10])
                arrow(c, 1640, 560, bx + 30, by, WARM, km * ramp(t, 23.0, 1.0), 3, head=14, prog=ramp(t, 23.0, 1.0), dash=[10, 10])
                rich(c, 'one possibility: the Amazon as a {y:clue} to the ocean', 380, 980, 34, 1200, t, 21.5, .03, .5, km)
            tag(c, 'our reading; the paper does not test it', 1150, 935, ramp(t, 22.0, .5) * k)
        k2 = ramp(t, 38.0, .9)
        if k2 > 0:
            text(c, 'Two smaller doubts', MX + 40, 340, 44, 400, 'y', k2, kind='italic')
            for i, (s, t0) in enumerate([('the two fixed reading orders may shape which way the arrows point', 40.0),
                                          ('missing yardstick: carry this month’s departure from normal into next month', 44.0)]):
                kk = ramp(t, t0, .8, e_expo)
                if kk > 0:
                    panel(c, MX + 20, 420 + i * 220, W - 2 * MX - 40, 180, kk)
                    rich(c, s, MX + 70, 520 + i * 220, 34, W - 2 * MX - 140, t, t0 + .2, .02, .4, kk)
            note(c, 'our reading (App. E; Table 1)', MX + 20, 880, k2, 16, 'y')


class Verdict(Scene):
    dur = 30.0
    chapter = 4
    cues = [(0.2, 'whoosh_soft'), (8.0, 'pop'), (18.0, 'pop')]

    def draw(self, c, t):
        header(c, t, '05', 'verdict', 'So, is it *wired* that way?')
        k = ramp(t, 0.6, .8)
        text(c, 'Not yet.', MX + 40, 420, 90, 700, 'ink', ramp(t, 4.0, .6))
        rich(c, 'It shows which forecasts change most: the {g:forecaster’s hunches}.', MX + 40, 560, 42, 1600, t, 8.2, .03, .5, k)
        rich(c, 'Some line up with routes scientists had already proposed.', MX + 40, 630, 34, 1600, t, 12.0, .03, .5, k * .85)
        kl = ramp(t, 18.0, .8)
        if kl > 0:
            panel(c, MX + 20, 720, W - 2 * MX - 40, 180, kl, stroke='y')
            rich(c, 'The strongest arrows: {y:leads to test} in physics-based simulations, with oceans.', MX + 60, 825, 38, 1600, t, 18.2, .03, .5, kl)


class Questions(Scene):
    dur = 22.0
    chapter = 4
    cues = [(0.2, 'whoosh_soft')]

    def draw(self, c, t):
        header(c, t, '05', 'verdict', 'Questions to *think about*')
        question_cards(c, t, [('Give the forecaster the {y:ocean}: what happens to the Amazon’s arrows?', 3.5),
                              ('Before calling {f:Central Africa} a real stop, what would you {y:measure} there?', 11.5)])


class End(Scene):
    dur = 7.0
    fade_out = 2.5
    cues = [(0.2, 'whoosh_soft'), (5.0, 'outro')]

    def draw(self, c, t):
        k = ramp(t, 0.3, 1.0, e_expo)
        tiles(c, 560, 230, 800, 400, k * .7, {AMAZON: (WARM, 1), TIBET: (COOL, 1)}, t)
        text(c, 'Zhang, Huang, Frazzetto, Camps-Valls, Tang, Kurths (2026).', W / 2, 750, 28, 600, 'ink', k, 'center')
        text(c, 'From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models', W / 2, 795, 22, 500, 'muted', k, 'center')
        text(c, 'arxiv.org/abs/2612.24319', W / 2, 850, 26, 500, 'g', k, 'center', kind='mono')
        text(c, 'an unofficial explainer', W / 2, 900, 20, 500, 'muted', k, 'center', kind='mono')
