"""Extract figure data and crops from the paper (the build never reads the PDF).

  .pixi/envs/default/bin/python -I projects/reroute/extract_paper.py

Yao et al., "Counterfactual Predictions in Scientific Emulators Without Controlled Experiments", arXiv:2610.02252v1.
- data/paper_figs.json (committed): Fig. 2's three vector curves mapped with their tick labels, and the numbers printed in
  the text (Fig. 3 bars, Fig. 7, Fig. 8 counts).
- data/figs/*.png (gitignored): crops of Figs. 1, 4, 6, 7, 8 rendered from the PDF, shown on screen as labelled crops.
Page coordinates are specific to v1.
"""
import json, os
import pymupdf
ROOT = os.path.dirname(os.path.abspath(__file__))


def lin(p0, v0, p1, v1): return lambda p: v0 + (p - p0) * (v1 - v0) / (p1 - p0)


def pts(d, X, Y):
    out = []
    for it in d['items']:
        for q in ((it[1], it[2]) if it[0] == 'l' else (it[1], it[4]) if it[0] == 'c' else ()):
            p = [round(X(q.x), 2), round(Y(q.y), 5)]
            if not out or out[-1] != p:
                out.append(p)
    return out


CROPS = {   # name: (page, x0, y0, x1, y1) in PDF points
    'fig1': (3, 100, 74, 512, 230),
    'fig4': (9, 110, 70, 500, 178),
    'fig6': (25, 95, 82, 500, 330),
    'fig7': (25, 110, 400, 485, 532),
    'fig8': (32, 105, 90, 506, 170),
}


def main():
    doc = pymupdf.open(os.path.join(ROOT, 'paper', 'paper.pdf'))
    d = doc[6].get_drawings()
    # Fig. 2: x ticks 0 / 100 at x = 336.0 / 497.0; y grid lines 0.00 / 0.08 at y = 178.95 / 84.82
    X, Y = lin(336.007, 0, 497.03, 100), lin(178.952, 0.0, 84.822, 0.08)
    fig2 = dict(note='counterfactual-response RMSE vs rollout step, mean over 380 far-from-diagonal (c, D) pairs (Fig. 2)',
                baseline=pts(d[12], X, Y), reroute_D=pts(d[33], X, Y), reroute_cD=pts(d[54], X, Y),
                printed_step100=dict(baseline=0.0784, reroute_D=0.0130, reroute_cD=0.0082))
    out = dict(
        fig2=fig2,
        fig3=dict(note='alpha, channel-mean normalized spatial RMSE (Sec. 4.2.1, App. F.1); lower is better',
                  tests=['recent history', 'CO2 held fixed', 'CO2 x4 overnight', 'random CO2'],
                  sub=['AMIP 2012-2020', 'AMIP 1979-2020', '36 members, 90 days', 'held out'],
                  baseline=[0.0359, 0.0311, 0.1619, 0.1135], reroute=[0.0327, 0.0330, 0.1324, 0.0775],
                  sd_4x=[0.0116, 0.0101], printed_change=[None, None, -18.2, -31.8]),
        fig7=dict(note='one field, c = 0.5, D = 0.018, after 100 steps', baseline=0.1182, reroute_D=0.0108, reroute_cD=0.0079),
        fig8=dict(note='tropical cyclones per year, 2001-2010, same tracker', era5=40.3, baseline=49.8, reroute=43.6),
    )
    os.makedirs(os.path.join(ROOT, 'data', 'figs'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'data', 'paper_figs.json'), 'w'), indent=1)
    for k in ('baseline', 'reroute_D', 'reroute_cD'):
        v = fig2[k]; print(k, len(v), v[0], v[-1])
    for name, (page, *r) in CROPS.items():
        pix = doc[page - 1].get_pixmap(dpi=400, clip=pymupdf.Rect(*r))
        pix.save(os.path.join(ROOT, 'data', 'figs', name + '.png')); print(name, pix.width, pix.height)


main()
