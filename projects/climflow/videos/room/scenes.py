"""This AI Can't See the Ocean: scenes. One visual world, the briefing room (our picture; roomkit.py), plus crops of the
paper's maps. Facts: arXiv:2612.24319v1; see projects/climflow/AGENTS.md."""
from roomkit import *

X0, DX = 165, 36.0      # the row: 46 seats from x = 165 to 1785


def hdr(c, t, num, kick, title, sub=None, out=None):
    header(c, t, num, kick, title, sub=sub, out=out)


class ColdOpen(Scene):
    """Fig. 4 left (p7_x292): Amazon leaf-area nudge -> next-month temperature forecast change (Case Study)."""
    dur = 44.0
    fade_in = 0.8
    cues = [(0.4, 'whoosh_soft'), (11.0, 'pop'), (20.0, 'draw'), (31.5, 'riser')]

    def draw(self, c, t):
        k1 = window(t, .3, 30.8, 1.0, .7)
        if k1 > 0:
            # two folders, one with a greener Amazon
            for j, (lab, green) in enumerate((('the records', 0), ('one small edit', 1))):
                x, y = 150 + j * 70, 380 + j * 60
                kf = k1 * ramp(t, .6 + j * 1.2, .7, e_back)
                rrect(c, x, y, 330, 230, 12, fill=NB, a=kf, fa=kf)
                for r in range(5):
                    line(c, x + 30, y + 50 + r * 34, x + 300, y + 50 + r * 34, '#8c8172', kf * .6, 3)
                if green:
                    kg = kf * ramp(t, 5.5, .8)
                    rrect(c, x + 26, y + 116, 130, 30, 6, fill=AMZ, a=kg, fa=kg * .9)
                    text(c, 'Amazon: a little greener', x + 165, y + 285, 26, 700, AMZ, kg, 'center')
            kfc = k1 * ramp(t, 8, .7)
            rrect(c, 640, 470, 190, 110, 18, fill='panel2', a=kfc, fa=kfc)
            text(c, 'forecaster', 735, 535, 30, 600, 'ink', kfc, 'center', kind='italic')
            arrow(c, 560, 525, 630, 525, 'y', k1 * ramp(t, 9, .6), 4, head=14, prog=ramp(t, 9, .8))
            arrow(c, 840, 525, 880, 525, 'y', k1 * ramp(t, 10, .6), 4, head=14, prog=ramp(t, 10, .8))
            kf = k1 * ramp(t, 11.0, .9)
            if kf > 0:
                fw, fh = figcard(c, 'p7_x292', 910, 250, w=880, a=kf,
                                 label='Fig. 4 (left): temperature-forecast response to the Amazon nudge')
                for (u, v, s) in ((.58, .44, 'C. Africa'), (.73, .26, 'Tibet'), (.82, .22, 'E. Asia')):
                    ks = kf * ramp(t, 13 + 1.2 * ['C. Africa', 'Tibet', 'E. Asia'].index(s), .6)
                    circle(c, 910 + fw * u, 250 + fh * v, 30, stroke='#1d6fd0', sw=5, a=ks)
                tag(c, 'circled: C. Africa, Tibet, E. Asia  ·  each map has its own colour scale', 900, 250 + fh + 70, kf)
        k2 = ramp(t, 31.2, .8)
        if k2 > 0:
            rich(c, 'A picture of {f:the Earth}?', W / 2, 430, 84, 1700, t, 31.5, .05, .5, k2, 'center')
            rich(c, 'Or a picture of {y:the room} it was built in?', W / 2, 560, 70, 1700, t, 36.5, .05, .5, k2, 'center')


class Title(Scene):
    """Title card: the room, with an empty seat for the ocean (our picture)."""
    dur = 9.0
    fade_in = 0.2
    cues = [(0.0, 'impact')]

    def draw(self, c, t):
        k = ramp(t, 0.1, 1.0, e_expo)
        x0 = MX + 20
        kicker(c, 'an explainer of ' + ARXIV, x0, 260, ramp(t, 0.2, 0.8), 'muted', 18)
        with layer(c, k):
            text(c, 'This AI can’t', x0, 400 + (1 - k) * 40, 104, 700, 'ink', 1, tracking=-0.01)
            w = text(c, 'see the ocean', x0, 524 + (1 - k) * 40, 104, 400, 'y', 1, kind='italic')
        swash(c, x0 - 4, x0 + w + 6, 552, 'y', 1, ramp(t, 0.8, 0.9, e_io), w=4)
        text(c, 'from “From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models”',
             x0, 640, 23, 500, 'muted', ramp(t, 1.6, 0.8))
        text(c, 'Kexuan Zhang  ·  Feini Huang  ·  Paolo Frazzetto  ·  Gustau Camps-Valls  ·  Yang Tang  ·  Jürgen Kurths',
             x0, 688, 25, 500, 'ink', ramp(t, 1.9, 0.8))
        kicker(c, 'shanghai  ·  valencia  ·  berlin  ·  december 2026', x0, 736, ramp(t, 2.3, 0.8), 'muted', 16)
        kr = ramp(t, 2.6, 1.0)
        row(c, X0, 880, t, kr, DX, names_a=0)
        tag(c, ROOM_TAG, X0 - 18, 1000, kr)


class Linked(Scene):
    """Introduction: teleconnections; El Niño as the familiar example (background). Three explanations (our framing)."""
    dur = 41.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (8.5, 'pop'), (21.0, 'pop'), (25.0, 'pop'), (28.5, 'pop')]

    def draw(self, c, t):
        hdr(c, t, '01', 'the claim', 'Far apart, *linked*')
        ka = window(t, .6, 20.5, .8, .6)
        pos = world_strip(c, MX, 330, W - 2 * MX, 190, ka, pac=ramp(t, 8.5, 1.2), t=t)
        if ka > 0:
            tag(c, 'illustration: not to scale', MX, 560, ka)
            for i, n in enumerate(('S. America', 'Africa', 'Asia')):
                kn = ka * ramp(t, 10.5 + i * .9, .8)
                if kn > 0:
                    (px, py), (qx, qy) = pos['Pacific'], pos[n]
                    hand_arrow(c, px + 40, py - 40, qx, qy - 40, 'c', kn, bend=-.1 - .02 * i)
            text(c, 'El Niño: the Pacific runs warm, rain shifts far away', W / 2, 650, 38, 600, 'ink', ka * ramp(t, 9.5, .7), 'center')
            rich(c, 'places far apart, linked: a {y:teleconnection}', W / 2, 760, 50, 1700, t, 17.0, .05, .5, ka, 'center')
        kb = ramp(t, 21.0, .8)
        if kb > 0:
            cards = [('A pushes B', 21.5, 'A', 'B', None), ('B pushes A', 25.0, 'B', 'A', None), ('a third player pushes both', 28.5, 'A', 'B', 'C')]
            cw = 500
            for i, (lab, ti, p, q, third) in enumerate(cards):
                ki = ramp(t, ti, .8, e_expo)
                x = MX + 30 + i * (cw + 40)
                if ki <= 0:
                    continue
                panel(c, x, 330, cw, 360, ki)
                circle(c, x + 120, 480, 46, fill=AMZ if p == 'A' else TIB, a=ki)
                circle(c, x + cw - 120, 480, 46, fill=TIB if p == 'A' else AMZ, a=ki)
                text(c, p, x + 120, 494, 40, 700, 'bg0', ki, 'center')
                text(c, q, x + cw - 120, 494, 40, 700, 'bg0', ki, 'center')
                if third:
                    circle(c, x + cw / 2, 600, 40, fill=OCEAN, a=ki)
                    text(c, 'C', x + cw / 2, 614, 38, 700, 'bg0', ki, 'center')
                    arrow(c, x + cw / 2 - 30, 575, x + 160, 515, 'y', ki, 4, head=16)
                    arrow(c, x + cw / 2 + 30, 575, x + cw - 160, 515, 'y', ki, 4, head=16)
                else:
                    arrow(c, x + 175, 480, x + cw - 175, 480, 'y', ki, 4, head=16)
                text(c, lab, x + cw / 2, 400, 30, 600, 'ink', ki, 'center', kind='italic')
            rich(c, 'Records alone struggle to tell these apart. {m:And we can’t rerun the Earth with one edit.}', W / 2, 820, 40, 1700, t, 33.0, .04, .5, kb, 'center')


class TwoCopies(Scene):
    """Problem Formulation, Experimental Setup (46 AR6 land regions; next-month T2M and VPD), Table 1 (R² 0.884/0.900;
    13 baselines), Eq. 12-14 (nudge, compare, average)."""
    dur = 48.0
    chapter = 0
    cues = [(0.2, 'whoosh'), (16.5, 'pop'), (24.0, 'draw'), (36.5, 'pop')]

    def draw(self, c, t):
        hdr(c, t, '01', 'the claim', 'Two copies, *one* edit')
        ka = window(t, .6, 23.6, .8, .6)
        if ka > 0:
            # the forecaster: reads 46 land regions -> next month
            rrect(c, 760, 360, 400, 260, 24, fill='panel2', a=ka, fa=ka)
            text(c, 'the forecaster', 960, 470, 40, 600, 'ink', ka, 'center', kind='italic')
            text(c, '46 land regions, monthly', 960, 530, 26, 500, 'muted', ka, 'center')
            for i in range(6):
                rrect(c, 200 + i * 14, 380 + i * 30, 300, 40, 6, fill=NB, a=ka * .9, fa=ka * .9)
            arrow(c, 540, 490, 740, 490, 'y', ka, 4, head=16)
            text(c, 'land records: rain, soil water, leaves…', 330, 680, 26, 500, 'muted', ka, 'center')
            arrow(c, 1180, 490, 1380, 490, 'y', ka * ramp(t, 4, .6), 4, head=16)
            text(c, 'next month:', 1580, 450, 30, 600, 'ink', ka * ramp(t, 5, .6), 'center')
            text(c, 'how unusual: temperature,', 1580, 500, 28, 500, 'muted', ka * ramp(t, 5, .6), 'center')
            text(c, 'air dryness', 1580, 540, 28, 500, 'muted', ka * ramp(t, 5, .6), 'center')
            kb = ka * ramp(t, 16.5, .8)
            if kb > 0:
                hbar(c, 520, 760, 900, 40, 0.892, 1.0, 'y', t, 16.6, 'ClimFlow', kb, fmt='{:.2f}')
                hbar(c, 520, 830, 900, 40, 0.829, 1.0, 'muted', t, 17.4, 'best rival', kb, fmt='{:.2f}')
                text(c, 'share of the swings explained, on five test years', 520, 920, 24, 500, 'muted', kb)
                note(c, 'R² averaged over temperature and dryness: 0.892 vs 0.829 (FairGP)  ·  Table 1  ·  ' + ARXIV, 520, 955, kb, 16, 'muted')
        kc = ramp(t, 24.0, .8)
        if kc > 0:
            for j, (lab, edit) in enumerate((('copy 1: as it was', 0), ('copy 2: Amazon a little greener', 1))):
                x = 240 + j * 760
                kj = kc * ramp(t, 24.3 + j * 1.5, .7, e_back)
                rrect(c, x, 340, 640, 300, 14, fill=NB, a=kj, fa=kj)
                for r in range(6):
                    line(c, x + 40, 390 + r * 40, x + 600, 390 + r * 40, '#8c8172', kj * .55, 3)
                if edit:
                    kg = kj * ramp(t, 28.0, .7)
                    rrect(c, x + 34, 452, 220, 34, 6, fill=AMZ, a=kg, fa=kg * .9)
                text(c, lab, x + 320, 700, 30, 600, AMZ if edit else 'ink', kj, 'center', kind='italic')
            kd = kc * ramp(t, 31.5, .7)
            rich(c, 'Same trained forecaster, both copies. {y:Compare the forecasts.}', W / 2, 800, 40, 1700, t, 31.7, .04, .5, kd, 'center')
            ke = kc * ramp(t, 36.5, .8)
            if ke > 0:
                rich(c, 'Averaged, for every region → a map of {y:who moves whom}', W / 2, 900, 40, 1700, t, 36.7, .04, .5, ke, 'center')
                note(c, 'nudge: half a typical swing, every recent month; changes averaged over the test months (Eq. 12)', W / 2, 960, ke, 17, 'muted', 'center')


class TheRoom(Scene):
    """Graph-guided sequentialization (Eq. 4-11): two orders (distance graph; UTrack moisture transport), hub-first, a
    gate blends them; Table 2: reverse ordering 0.7011 vs full 0.8918. The room is our picture; seat order illustrative."""
    dur = 49.0
    chapter = 1
    cues = [(0.2, 'whoosh'), (7.5, 'pop'), (14.0, 'draw'), (23.0, 'pop'), (40.0, 'pop')]

    def draw(self, c, t):
        hdr(c, t, '02', 'the room', 'How it *reads* the world')
        tag(c, ROOM_TAG, MX, 300, ramp(t, .8, .7))
        k1 = ramp(t, 7.5, 1.0)
        y1, y2 = 500, 760
        two = ramp(t, 23.0, 1.0)
        row(c, X0, y1, t, k1, DX, big=two > 0.5, folder=ramp(t, 9.5, .8),
            label='seated by distance' if two > 0 else None, label_a=two)
        if t > 14.0:
            notebook_run(c, X0, y1, DX, ramp(t, 14.5, 7.5, e_io), k1)
            text(c, 'a running summary, passed one way', 970, 380, 30, 600, 'y', window(t, 15.5, 39.6, .7, .4), 'center', kind='italic')
        if two > 0:
            row(c, X0, y2, t, two, DX, named=NAMED2, label='seated by where the rain comes from', folder=1)
            notebook_run(c, X0, y2, DX, ramp(t, 25.0, 7.0, e_io), two)
            kh = ramp(t, 30.0, .7)
            text(c, 'most connected first', X0 + 60, 900, 28, 700, 'y', kh)
            arrow(c, X0 + 330, 890, X0 + 560, 890, 'y', kh, 3, head=12)
            kbl = ramp(t, 34.5, .8) * (1 - ramp(t, 39.6, .4))
            if kbl > 0:
                text(c, 'both notebooks → blended into one forecast', 1785, 650, 30, 600, 'y', kbl, 'right', kind='italic')
        kd = ramp(t, 40.0, .8)
        if kd > 0:
            with layer(c, kd):
                rrect(c, 1180, 250, 620, 150, 14, fill='panel', a=.95, fa=.95)
                hbar(c, 1400, 280, 300, 30, .892, 1.0, 'y', t, 40.2, 'trained hubs first', 1, fmt='{:.2f}', size=24)
                hbar(c, 1400, 335, 300, 30, .701, 1.0, 'c', t, 41.5, 'trained hubs last', 1, fmt='{:.2f}', size=24)
                note(c, 'average forecast R²  ·  Table 2', 1200, 425, 1, 15, 'muted')


class TheirChecks(Scene):
    """App. G + Fig. 2 (a: trained, p6_x291; b: SSM weights reset, p6_x290, own scale); App. I + Table 7 (joint nudges,
    94-96% of top regions kept); App. J + Table 8 ("modest")."""
    dur = 41.0
    chapter = 2
    cues = [(0.2, 'whoosh'), (4.0, 'pop'), (14.5, 'pop'), (22.0, 'pop'), (32.0, 'pop')]

    def draw(self, c, t):
        hdr(c, t, '03', 'the checks', 'Their own *checks*')
        ka = window(t, 4.0, 31.6, .8, .6)
        if ka > 0:
            w1, h1 = figcard(c, 'p6_x291', MX + 10, 320, w=560, a=ka * ramp(t, 4.2, .8), label='Fig. 2(a): trained scan weights')
            w2, h2 = figcard(c, 'p6_x290', MX + 640, 320, w=560, a=ka * ramp(t, 6.5, .8), label='Fig. 2(b): randomized scan weights')
            tag(c, 'careful: each map has its own colour scale', MX + 10, 320 + h2 + 110, ka * ramp(t, 8, .7), size=24)
            items = [('randomize part of what it learned:', 'patterns depend on the weights', 9.0, True),
                     ('nudge related records together:', 'rankings mostly held', 14.5, True),
                     ('compare with checks on records:', 'modest agreement', 22.0, None)]
            for i, (a1, b1, ti, ok) in enumerate(items):
                ki = ka * ramp(t, ti, .7)
                y = 360 + i * 150
                if ki <= 0:
                    continue
                panel(c, 1370, y - 50, 460, 130, ki)
                circle(c, 1400, y + 2, 9, fill='f' if ok else 'y', a=ki)
                text(c, a1, 1425, y - 4, 22, 600, 'ink', ki)
                text(c, b1, 1425, y + 36, 26, 500, 'f' if ok else 'y', ki, kind='italic')
            note(c, 'App. G, I, J  ·  ' + ARXIV, 1400, 820, ka * ramp(t, 22.0, .7), 15, 'muted')
        kb = ramp(t, 32.0, .8)
        if kb > 0:
            rich(c, 'They call these links {y:hypotheses}.', W / 2, 480, 56, 1700, t, 32.0, .05, .5, kb, 'center')
            rich(c, 'Earth, or room? {y:Three suspects.}', W / 2, 600, 64, 1700, t, 35.0, .05, .5, kb, 'center')


class SuspectOcean(Scene):
    """Experimental Setup: inputs are 46 land regions only; Case Study: patterns linked to ENSO-related pathways. The
    messenger reading is ours."""
    dur = 44.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (8.0, 'pop'), (15.0, 'draw'), (27.0, 'pop'), (32.5, 'pop')]

    def draw(self, c, t):
        hdr(c, t, '04', 'suspect one', 'The ocean isn’t in the *room*')
        y = 720
        row(c, X0 - 20, y, t, ramp(t, .6, .8), DX * .96, named=NAMED, folder=1, dim=.35 * ramp(t, 8, 1))
        ko = ramp(t, 3.0, .8)
        ocean_seat(c, 1840, y, 1.2, ko, glow=ko * (.5 + .4 * math.sin(t * 2.4)))
        tag(c, 'our picture  ·  every delegate is land: no ocean input (Experimental Setup)', X0 - 38, 1010, ko)
        kp = ramp(t, 8.0, .9)
        if kp > 0:
            px, py = 300, 400
            circle(c, px, py, 70 * (1 + .05 * math.sin(t * 3)), fill='#f07a4f', a=kp * .5)
            text(c, 'Pacific', px, py + 10, 30, 700, 'ink', kp, 'center', kind='italic')
            text(c, '(not in the room)', px, py + 50, 21, 500, 'muted', kp, 'center')
            text(c, 'possible shared driver', px + 330, py - 40, 22, 600, 'c', kp * ramp(t, 11, .7), 'center', kind='italic')
            for i, (idx, name) in enumerate(((9, 'Amazon'), (3, 'C. Africa'), (27, 'Tibet'))):
                ki = kp * ramp(t, 9.0 + i * .9, .9)
                hand_arrow(c, px + 60, py + 10, seat_x(X0 - 20, idx, DX * .96), y - 40, 'c', ki, bend=-.18 if idx == 27 else .2)
        km = ramp(t, 15.0, .8)
        if km > 0:
            ax = seat_x(X0 - 20, 9, DX * .96)
            delegate(c, ax, y, 1.3, AMZ, km, 1, glow=km)
            # the envelope: the Amazon's folder carries news of the Pacific
            with layer(c, km):
                rrect(c, ax + 40, y - 150, 220, 70, 8, fill=NB, a=1, fa=1)
                text(c, 'news of the Pacific?', ax + 150, y - 106, 21, 700, '#3b3428', 1, 'center', kind='italic')
            if t > 27:
                text(c, 'a messenger? (our reading)', ax + 150, y - 175, 30, 700, 'y', ramp(t, 27.0, .7), 'center', kind='italic')
        kn = ramp(t, 32.5, .8)
        if kn > 0:
            tx = seat_x(X0 - 20, 27, DX * .96)
            hand_arrow(c, seat_x(X0 - 20, 9, DX * .96) + 30, y + 95, tx, y + 95, 'y', kn, bend=.12)
            rich(c, 'One forecast change, {y:two stories}: a real push, or a messenger?', 1200, 470, 36, 760, t, 37.0, .04, .5, kn, 'center')


class SuspectNotebook(Scene):
    """Eq. 8-9 and App. E ("later regions read a state already conditioned on the most connected regions"): one-way scan
    per branch, as far as we can tell; Eq. 8 mixes regions before the transport scan; Table 2: orders scored for skill only."""
    dur = 33.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (8.0, 'pop'), (14.0, 'pop'), (27.0, 'pop')]

    def draw(self, c, t):
        hdr(c, t, '04', 'suspect two', 'A notebook that goes *one way*')
        y = 620
        ka = ramp(t, .6, .8)
        row(c, X0, y, t, ka, DX, folder=1, names_a=0)
        notebook_run(c, X0, y, DX, ramp(t, 1.5, 5.5, e_io), ka)
        tag(c, 'our picture  ·  one-way, as far as we can tell from the paper (Eq. 9, App. E)', MX, 300, ka)
        kf = ramp(t, 8.0, .8)
        if kf > 0:
            fx = seat_x(X0, 2, DX)
            for j in range(4, 46, 4):
                hand_arrow(c, fx, y + 60, seat_x(X0, j, DX), y + 60, 'f', kf * .6, prog=ramp(t, 8.2 + j * .03, .7), bend=.1)
            text(c, 'illustrative: an early seat can reach many', fx, y + 300, 24, 700, 'f', kf)
            bx = seat_x(X0, 40, DX)
            kb = ramp(t, 10.5, .8)
            for j in range(42, 46):
                hand_arrow(c, bx, y - 45, seat_x(X0, j, DX), y - 45, 'c', kb * .8, bend=-.3)
            text(c, 'a late seat, few', bx + 60, y - 110, 24, 700, 'c', kb, 'center')
        ks = ramp(t, 14.0, .8)
        if ks > 0:
            panel(c, 300, 340, 640, 120, ks)
            text(c, 'not strict: the rain seating swaps', 330, 390, 26, 600, 'ink', ks)
            text(c, 'some notes before the notebook moves (Eq. 8)', 330, 430, 22, 500, 'muted', ks)
            rich(c, 'Direction from {y:the seating}, not the sky?', 1360, 410, 38, 700, t, 20.0, .04, .5, ks, 'center')
        kt = ramp(t, 27.0, .8)
        if kt > 0:
            rich(c, 'Other seatings were scored for forecasts. {y:Compare the arrows too.}', W / 2, 980, 34, 1700, t, 27.1, .03, .5, kt, 'center')


class SuspectYardstick(Scene):
    """Tables 1, 3: no persistence or climatology baseline; App. M: detrending and climatology over 1981-2021 incl. test."""
    dur = 31.0
    chapter = 3
    cues = [(0.2, 'whoosh'), (8.5, 'pop'), (15.0, 'draw'), (24.0, 'pop')]

    def draw(self, c, t):
        hdr(c, t, '04', 'suspect three', 'The missing *yardstick*')
        ka = ramp(t, .6, .8)
        hbar(c, 520, 340, 900, 44, .892, 1.0, 'y', t, .8, 'ClimFlow', ka, fmt='{:.2f}')
        hbar(c, 520, 410, 900, 44, .829, 1.0, 'muted', t, 1.4, 'best rival', ka, fmt='{:.2f}')
        kb = ramp(t, 8.5, .8)
        if kb > 0:
            text(c, 'copy this month’s oddness into next month:', 520, 512, 28, 600, 'ink', kb)
            text(c, 'score not reported', 1150, 512, 28, 700, 'c', kb, kind='italic')
            note(c, 'share explained (avg R²)  ·  Table 1; no such baseline in Tables 1 or 3', 520, 560, ka, 15, 'muted')
        kc = ramp(t, 15.0, .8)
        if kc > 0:
            x0, x1, y = 300, 1620, 760
            line(c, x0, y, x1, y, 'ink', kc, 4)
            u = lambda yr: x0 + (yr - 1981) / 40 * (x1 - x0)
            for lab, a0, a1, colr in (('training', 1981, 2009, 'g'), ('tuning', 2010, 2016, 'muted'), ('test', 2017, 2021, 'c')):
                rrect(c, u(a0), y - 22, u(a1 + 1) - u(a0) - 4, 44, 6, fill=colr, a=kc, fa=kc * .75)
                text(c, lab, (u(a0) + u(a1 + 1)) / 2, y + 70, 24, 600, colr if colr != 'muted' else 'ink', kc, 'center')
            text(c, '1981', x0, y + 110, 20, 500, 'muted', kc, 'center', kind='mono')
            text(c, '2021', x1, y + 110, 20, 500, 'muted', kc, 'center', kind='mono')
            kd = ramp(t, 17.0, .9)
            line(c, x0, y - 70, x1, y - 70, 'y', kd, 3)
            line(c, x0, y - 70, x0, y - 40, 'y', kd, 3); line(c, x1, y - 70, x1, y - 40, 'y', kd, 3)
            text(c, '“normal” and the trend: fitted on all years, test years included (App. M)', W / 2, y - 90, 26, 600, 'y', kd, 'center')
        ke = ramp(t, 24.5, .8)
        if ke > 0:
            rich(c, 'How would a stricter test change {y:the score, or the arrows?}', W / 2, 990, 36, 1700, t, 24.5, .04, .5, ke, 'center')


class Verdict(Scene):
    """App. M-N: hypotheses for further verification. The test list is ours."""
    dur = 28.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (11.5, 'impact'), (17.0, 'pop')]

    def draw(self, c, t):
        hdr(c, t, '05', 'verdict', 'Earth, or *room*?')
        ka = window(t, .6, 11.2, .8, .6)
        if ka > 0:
            row(c, X0, 560, t, ka, DX, folder=1, names_a=.9)
            rich(c, 'A map of {y:the forecaster’s responses}. Some match routes already described.', W / 2, 800, 40, 1700, t, 1.5, .04, .5, ka, 'center')
        kb = window(t, 11.5, 16.8, .5, .5, e_expo)
        if kb > 0:
            text(c, 'a list of leads,', W / 2, 470, 90, 700, 'ink', kb, 'center')
            text(c, 'not a map of the wiring', W / 2, 590, 90, 400, 'y', kb, 'center', kind='italic')
        kc = ramp(t, 17.0, .8)
        if kc > 0:
            text(c, 'a list of leads, not a map of the wiring', W / 2, 340, 44, 600, 'y', kc, 'center', kind='italic')
            text(c, 'what we’d test next', MX + 200, 450, 24, 500, 'muted', kc, kind='mono')
            for i, (s, ti) in enumerate((('give the ocean a seat', 18.5), ('retrain with new seatings, compare the arrows', 20.8), ('beat the simplest yardstick', 23.6))):
                ki = ramp(t, ti, .6)
                rrect(c, MX + 200, 505 + i * 110, 60, 60, 8, stroke='y', sw=3, a=ki)
                text(c, s, MX + 300, 552 + i * 110, 44, 600, 'ink', ki)


class Questions(Scene):
    dur = 21.0
    chapter = 4
    cues = [(0.2, 'whoosh'), (3.0, 'pop'), (11.0, 'pop')]

    def draw(self, c, t):
        hdr(c, t, '05', 'questions', 'To *think* about')
        question_cards(c, t, [('If the ocean got a seat, what would you expect to happen to {y:the Amazon’s arrows}?', 3.0),
                              ('Where else could a forecaster’s what-ifs give {y:a lead worth checking}? Disease? Supply chains?', 11.0)],
                       y0=330, dy=260, h=215, size=40)


class End(Scene):
    dur = 12.0
    fade_out = 2.0
    cues = [(0.2, 'chime'), (8.0, 'outro')]

    def draw(self, c, t):
        k = ramp(t, .2, 1)
        row(c, X0, 420, t, k, DX, folder=1, names_a=0)
        ocean_seat(c, 1850, 420, 1.1, k, glow=.5)
        tag(c, ROOM_TAG, X0 - 18, 560, k)
        rich(c, 'A hunch, from {y:a room with no ocean in it}.', W / 2, 700, 50, 1700, t, .8, .05, .5, 1, 'center')
        k2 = ramp(t, 3, .9)
        text(c, CITE, W / 2, 900, 21, 500, 'muted', k2, 'center')
        text(c, ARXIV + '   ·   an unofficial explainer, not made by the authors', W / 2, 945, 21, 500, 'g', k2, 'center', kind='mono')
