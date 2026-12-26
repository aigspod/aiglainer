"""Curves and cells for the sky set, measured from the vector figures of arXiv:2612.30599v1.

    python -I extract_paper.py path/to/2612.30599v1.pdf     ->  data/paper.json

Every value is the calibrated ("kept") CKA score, 0 to 1. Scales come from the axes' ticks and the colour bars' labels. The PDF isn't committed.
The scores of Figs. 13 and 25 are printed as numbers, so they are typed in below."""
import json, os, re, sys
import numpy as np
import pymupdf

NAMES = ['Arches', 'AIFS', 'Aurora', 'GCsmall', 'GCstd', 'GCop']
TEAL = (.07, .56, .42)
#         [raw, kept] trained (Fig. 13), then [raw, kept] never trained (Fig. 25); 1 June 2020, 18 UTC, whole globe
PAIRS = {'GCsmall-GCstd': [[90, 81], [98, 0]], 'GCsmall-GCop': [[93, 84], [98, 7]], 'GCstd-GCop': [[91, 84], [98, 0]], 'AIFS-GCsmall': [[54, 29], [43, 0]], 'AIFS-GCstd': [[54, 32], [42, 0]],
         'AIFS-GCop': [[60, 34], [42, 0]], 'Aurora-GCsmall': [[42, 13], [19, 1]], 'Aurora-GCstd': [[32, 10], [16, 1]], 'Aurora-GCop': [[46, 13], [18, 1]], 'AIFS-Aurora': [[54, 10], [29, 1]]}


def near(a, b):
    return a and all(abs(x - y) < .03 for x, y in zip(a, b))


def months(page, axes):
    """Figs. 5 and 15: twelve markers a line. The dashes say which model is first in a pair, and drawing order which is second."""
    def who(s):
        v = [float(x) for x in re.findall(r'[\d.]+', s.split(']')[0])]
        if len(v) == 2:
            return 'AIFS' if abs(v[0] / v[1] - 1) < .01 else 'GCsmall' if v[0] < v[1] else 'GCstd'
        return {0: 'Arches', 4: 'Aurora'}.get(len(v), 'GCop')
    found = []
    for g in page.get_drawings():
        if g['type'] == 's' and len(g['items']) == 11 and near(g['color'], TEAL):
            p = [g['items'][0][1]] + [i[2] for i in g['items']]
            for ax, (x0, x1, y0, y1) in axes.items():
                if x0 <= p[0].x <= x1 and y1 - 3 <= p[0].y <= y0 + 3:
                    found.append((ax, who(g['dashes']), g['seqno'], [round((q.y - y0) / (y1 - y0), 3) for q in p]))
    out = {}
    for ax in axes:
        for k, n in enumerate(NAMES):
            for f, m in zip(sorted((f for f in found if f[:2] == (ax, n)), key=lambda f: f[2]), NAMES[k + 1:]):
                out[f'{ax}/{n}-{m}'] = f[3]
    return out


def days(page):
    """Fig. 3, right panel: GraphCast Standard against itself, from its anchor (3 July 2020, 12 UTC, a Friday) onwards."""
    y0, y1 = 191.25, 97.3; dr = page.get_drawings()
    tk = sorted({round((g['rect'].x0 + g['rect'].x1) / 2, 2) for g in dr if g['type'] == 'fs' and g['rect'].y0 > 195 and 329 < g['rect'].x0 < 501})
    day = (tk[-1] - tk[0]) / 61; anchor = tk[0] + 30 * day                                     # ticks run from 3 June to 3 August
    lines = [g for g in dr if g['type'] == 's' and near(g['color'], TEAL) and len(g['items']) > 100 and 329 <= g['rect'].x0 <= 501 and g['dashes'].startswith('[ 4.57')]
    p = max(lines, key=lambda g: g['rect'].y1); p = [p['items'][0][1]] + [i[-1] for i in p['items']]              # raw and kept share a colour: kept is the lower one
    x = np.array([(q.x - anchor) / day for q in p]); y = np.array([(y0 - q.y) / (y0 - y1) for q in p]); t = np.arange(0, 28.01, .25)
    return dict(day=t.tolist(), kept=[1.0] + [round(float(v), 3) for v in np.interp(t[1:], x, y)])


def steps(doc, page):
    """Fig. 6: each cell's colour, looked up in the panel's own colour bar."""
    bars = dict(zip(NAMES, ((219, 120), (354, 120), (490, 120), (219, 243), (354, 243), (490, 243)))); words = page.get_text('words')
    ims = page.get_images(full=True); pm = pymupdf.Pixmap(doc, ims[0][0]); rects = [r for im in ims for r in page.get_image_rects(im[0])]
    pm = pm if pm.colorspace.n == 3 else pymupdf.Pixmap(pymupdf.csRGB, pm)
    ramp = np.frombuffer(pm.samples, np.uint8).reshape(pm.h, pm.w, pm.n)[:, 0, :3].astype(float)
    ramp = ramp if ramp[0].sum() < ramp[-1].sum() else ramp[::-1]                                # dark = high = top
    sq = [g for g in page.get_drawings() if g['type'] == 'f' and g['fill'] and 1 < g['rect'].width < 9 and g['fill'] != (1, 1, 1)]; out = {}
    for n, (bx, by) in bars.items():
        r = next(r for r in rects if abs(r.x0 - bx) < 2 and abs(r.y0 - by) < 3)
        tk = [((w[1] + w[3]) / 2, float(w[4])) for w in words if re.fullmatch(r'[01]\.\d', w[4]) and bx + 2 < w[0] < bx + 16 and by - 5 < w[1] < by + 100]
        top, bot = np.polyval(np.polyfit(*zip(*tk), 1), [r.y0, r.y1])
        cells = [g for g in sq if bx - 105 < g['rect'].x0 < bx - 2 and by - 2 < g['rect'].y0 < by + 97]
        w, h = (np.median([getattr(g['rect'], k) for g in cells]) for k in ('width', 'height')); x0, y0 = (min(getattr(g['rect'], k) for g in cells) for k in ('x0', 'y0'))
        N = dict(Arches=32, Aurora=49).get(n, 16); M = [[1.0] * N for _ in range(N)]
        for g in cells:
            j, i = round((g['rect'].x0 - x0) / w), round((g['rect'].y0 - y0) / h) + 1
            if i < N and j < N:
                k = int(np.argmin(((ramp - np.array(g['fill']) * 255) ** 2).sum(1))); M[i][j] = M[j][i] = round(float(top + (bot - top) * (k + .5) / len(ramp)), 3)
        out[n] = M
    return out


def main(pdf):
    doc = pymupdf.open(pdf)
    m = months(doc[7], dict(all=(124, 244, 448.19, 363.04), mid=(382, 502, 448.19, 363.04))); m |= months(doc[25], dict(north=(154, 315, 202.05, 92.19), south=(326, 487, 202.05, 92.19)))
    keep = {k: v for k, v in m.items() if k.endswith(('AIFS-GCstd', 'AIFS-Aurora', 'Aurora-GCstd', 'GCsmall-GCstd'))}
    st = steps(doc, doc[8])
    out = dict(pairs=PAIRS, months=keep, days=days(doc[5]), steps={k: st[k] for k in ('GCstd', 'GCsmall', 'GCop', 'Aurora', 'Arches')})
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'paper.json'), 'w'), separators=(',', ':'))
    print('north AIFS-GCstd', keep['north/AIFS-GCstd']); print('days', [(d, out['days']['kept'][4 * d]) for d in (1, 2, 5, 14)])
    print({k: (round(100 * v[-1][0]), len(v)) for k, v in st.items()})


if __name__ == '__main__':
    main(sys.argv[1])
