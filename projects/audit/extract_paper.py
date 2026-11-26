"""Extract figure data from the paper into data/ (the build never reads the PDF).

  .pixi/envs/default/bin/python -I projects/audit/extract_paper.py [paper.pdf]   (default: projects/audit/paper/paper.pdf)

Gu & Last, "Auditing Learned Dynamics in Weather Models", arXiv:2611.25119v1 (NeurIPS 2026 workshop). Figs. 1, 2, 4, 5
and 6 are vector (matplotlib); Fig. 3 is one embedded raster. Writes:
  data/fig4_mslp.json   min MSLP (hPa) vs lead (h) for the seven storms: ERA5, GraphCast, convection 2401 and
                        vorticity 3316 at each storm's best alpha, mapped with each panel's own tick labels
  data/fig2a.json       deepening removed (hPa) at alpha = 0 for 2401, 3316 and the firing-rate-matched controls
  data/figs/*.png       page renders and Fig. 3 for crops (gitignored, like the PDF)
The page/figure layout below is specific to v1.
"""
import json, os, re, sys
import pymupdf

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, 'data')
STYLE = {'#222222': 'era5', '#8a8f94': 'graphcast', '#2f6f8f': 'conv', '#2f8f6b': 'vort'}
PANELS = ['Ida', 'Michael', 'Haishen', 'Goni', 'Haiyan', 'Patricia', 'Wilma']     # Fig. 4 reading order
BEST = {'Ida': (2.5, 3), 'Michael': (3, 3), 'Haishen': (1.5, 3), 'Goni': (3, 3), 'Haiyan': (1.25, 2.5),
        'Patricia': (2.5, 3), 'Wilma': (3, 3)}                                        # (conv, vort) alpha, Fig. 4 titles


def hexc(c):
    return '#%02x%02x%02x' % tuple(int(255 * v) for v in c[:3])


def numbers(page):
    out = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for sp in l['spans']:
                t = sp['text'].strip().replace('−', '-')
                if re.fullmatch(r'-?\d+', t):
                    x0, y0, x1, y1 = sp['bbox']
                    out.append((int(t), (x0 + x1) / 2, (y0 + y1) / 2, x1))
    return out


def fig4(doc):
    page = doc[5]
    curves = {}
    for dr in page.get_drawings():
        c = dr.get('color')
        if not c or len(dr['items']) < 10 or hexc(c) not in STYLE:
            continue
        pts = [dr['items'][0][1]] + [it[-1] for it in dr['items']]
        curves.setdefault(hexc(c), []).append((dr['rect'], [(q.x, q.y) for q in pts]))
    nums = numbers(page)
    era = sorted(curves['#222222'], key=lambda r: (round(r[0].y0 / 100), r[0].x0))   # panels in reading order
    out = {}
    for name, (rect, _) in zip(PANELS, era):
        # x ticks: 0..96 just below this panel; y ticks: numbers right-aligned just left of it
        xt = sorted([n for n in nums if n[0] in (0, 96) and rect.x0 - 6 < n[1] < rect.x1 + 6 and 0 < n[2] - rect.y1 < 45],
                    key=lambda n: n[1])
        yt = [n for n in nums if n[0] > 900 and 0 < rect.x0 - n[3] < 12 and rect.y0 - 30 < n[2] < rect.y1 + 30]
        (x0v, x0p, _, _), (x1v, x1p, _, _) = xt[0], xt[-1]
        ya, yb = min(yt, key=lambda n: n[2]), max(yt, key=lambda n: n[2])
        fx = lambda x: x0v + (x - x0p) * (x1v - x0v) / (x1p - x0p)
        fy = lambda y: ya[0] + (y - ya[2]) * (yb[0] - ya[0]) / (yb[2] - ya[2])
        panel = {}
        for col, key in STYLE.items():
            r, pts = min(curves[col], key=lambda rc: abs(rc[0].x0 - rect.x0) + abs(rc[0].y0 - rect.y0))
            seen = {}
            for x, y in pts:
                h = round(fx(x) / 6) * 6
                seen.setdefault(h, round(fy(y), 2))
            panel[key] = sorted(seen.items())
        panel['alpha'] = dict(conv=BEST[name][0], vort=BEST[name][1])
        out[name] = panel
    return out


def renders(doc):
    figs = os.path.join(DATA, 'figs')
    os.makedirs(figs, exist_ok=True)
    clips = {'fig1': (3, (100, 65, 512, 240)), 'fig2': (4, (100, 65, 512, 210)), 'fig4': (6, (100, 65, 512, 370)),
             'fig5': (12, (60, 60, 560, 760)), 'fig6': (13, (60, 60, 560, 760))}
    for name, (p, clip) in clips.items():
        doc[p - 1].get_pixmap(dpi=300, clip=pymupdf.Rect(*clip)).save(os.path.join(figs, name + '.png'))
    x = doc[4].get_images()[0][0]
    pix = pymupdf.Pixmap(doc, x)
    if pix.alpha:
        pix = pymupdf.Pixmap(pix, 0)
    pix.save(os.path.join(figs, 'fig3.png'))


def main():
    doc = pymupdf.open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'paper', 'paper.pdf'))
    os.makedirs(DATA, exist_ok=True)
    json.dump(fig4(doc), open(os.path.join(DATA, 'fig4_mslp.json'), 'w'), indent=1)
    # Fig. 2a dots (read with lab/check_tables.py's mapping: x tick 0 at 158.89 pt, 8 at 229.80 pt)
    json.dump({'source': 'Fig. 2a, vector dots', 'unit': 'hPa of deepening removed at alpha = 0',
               'conv_2401': dict(Ida=2.46, Wilma=2.68, Goni=1.75, Michael=1.81, Patricia=-0.02, Haiyan=6.62, Haishen=6.76),
               'vort_3316': dict(Ida=7.36, Wilma=7.35, Goni=3.51, Michael=2.95, Patricia=1.90, Haiyan=1.42, Haishen=0.98),
               'controls_range': [-0.61, 0.19]}, open(os.path.join(DATA, 'fig2a.json'), 'w'), indent=1)
    renders(doc)
    print('wrote', os.listdir(DATA))


if __name__ == '__main__':
    main()
