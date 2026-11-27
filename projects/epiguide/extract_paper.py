"""Extract figure data from the paper into data/ (the build never reads the PDF).

  .pixi/envs/default/bin/python -I projects/epiguide/extract_paper.py [paper.pdf]   (default: projects/epiguide/paper/paper.pdf)

Su, Potapczynski, Qiu, Hughes, Wilson, "Epiplexity Guided Data Selection and Generation for Out-of-Distribution
Generalization", arXiv:2608.11746v2 (4 Nov 2026, NeurIPS 2026). Figs. 1, 2, 6, 7, 8b, 9, 10 are vector (matplotlib);
Figs. 3, 4, 5 and 8a are embedded rasters. Writes:
  data/fig2.json   the three panels of Fig. 2 (marker centres mapped with each panel's tick labels)
  data/fig7.json   Fig. 7 (appendix A): the same five Pile domains, epiplexity and weight norm vs accuracy
  data/fig4.json   Fig. 4's 31 x 31 gamma matrix read cell by cell as its three colour bins (0-0.1, 0.1-0.2, 0.2-0.5)
  data/fig9.json   Fig. 9: learner loss (EpiGen, frozen) and REINFORCE reward vs training step (smoothed curves)
  data/fig6_10.json  Fig. 6 and Fig. 10 points
  data/figs/*.png  Figs. 3, 4, 5 and page renders for crops (gitignored, like the PDF)
Pixel and point coordinates below are specific to v2.
"""
import json, os, sys
import numpy as np
import pymupdf

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, 'data')
FIGS = os.path.join(DATA, 'figs')


def lin(p0, v0, p1, v1):
    """map a page coordinate to a data value from two ticks (page coord, value)"""
    return lambda p: v0 + (p - p0) * (v1 - v0) / (p1 - p0)


def centre(r):
    return ((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)


def markers(page, idx):
    dr = page.get_drawings()
    return [centre(dr[i]['rect']) for i in idx]


def fig2(doc):
    p = doc[3]
    out = {'source': 'Fig. 2, p. 4 (v2); marker centres mapped with tick labels', 'note':
           'left: 124M models, 15B tokens on one Pile domain each, mean of 7 zero-shot tasks (Sec. 3.1); middle: '
           'Common Pile 124M (Table 1); right: GLUE average (Table 3) vs epiplexity gain'}
    X, Y = lin(155.19, 800, 181.25, 1000), lin(149.88, 0.34, 81.29, 0.44)
    names = ['GitHub', 'PubMed', 'PileCC', 'ArXiv', 'Wikipedia']           # legend order = drawing order 12-16
    out['left'] = {n: [round(X(x)), round(Y(y), 4)] for n, (x, y) in zip(names, markers(p, [12, 13, 14, 15, 16]))}
    X, Y = lin(295.56, 1000, 351.58, 1400), lin(154.44, 0.380, 89.76, 0.400)
    out['middle'] = {n: [round(X(x)), round(Y(y), 4)] for n, (x, y) in
                     zip(['Natural', 'ADO', 'EpiSelect'], markers(p, [51, 52, 53]))}
    X, Y = lin(424.75, -20000, 465.33, 20000), lin(151.28, 0.72, 85.22, 0.78)
    out['right'] = {n: [round(X(x)), round(Y(y), 4)] for n, (x, y) in
                    zip(['FrozenGen', 'Pretrained', 'EpiGen'], markers(p, [81, 82, 83]))}
    return out


def fig7(doc):
    p = doc[13]
    Y = lin(345.22, 0.35, 283.2, 0.45)
    names = ['ArXiv', 'GitHub', 'Wikipedia', 'PubMed', 'PileCC']          # by label position next to each marker
    X = lin(200.99, 800, 232.69, 1000)
    epi = {n: [round(X(x)), round(Y(y), 4)] for n, (x, y) in zip(names, markers(p, [14, 15, 16, 17, 18]))}
    X = lin(361.75, 660, 392.28, 670)
    wn = {n: [round(X(x), 1), round(Y(y), 4)] for n, (x, y) in zip(names, markers(p, [35, 36, 37, 38, 39]))}
    return {'source': 'Fig. 7, p. 14 (v2), appendix A', 'note': 'the caption describes the same models as Fig. 2 left '
            '(124M, 15B tokens, one Pile domain each, seven tasks) and quotes the same r = 0.88, p = 0.05',
            'epiplexity': epi, 'weight_norm': wn}


def fig4(doc):
    pix = pymupdf.Pixmap(doc, 815)                      # 700 x 700 heatmap + colour bar
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3].astype(int)
    # heatmap block (measured: coloured pixels span x 15-549, y 26-666). The diagonal reads cleanly only as a
    # 31 x 31 grid, although the text says Common Pile has 30 domains.
    x0, x1, y0, y1 = 15, 550, 26, 667
    n = 31
    cw, ch = (x1 - x0) / n, (y1 - y0) / n
    grid = []
    for i in range(n):
        row = []
        for j in range(n):
            r, g, b = a[int(y0 + (i + .5) * ch), int(x0 + (j + .5) * cw)]
            row.append(2 if b > 120 and r < 40 else 1 if b > 180 and r < 150 else 0)
        grid.append(row)
    g = np.array(grid)
    return {'source': 'Fig. 4, p. 7 (v2), raster xref 815; cells read at their centres', 'bins':
            {'0': '0-0.1', '1': '0.1-0.2', '2': '0.2-0.5'}, 'note': 'no domain labels in the figure',
            'grid': grid, 'diag_counts': {str(k): int((np.diag(g) == k).sum()) for k in (0, 1, 2)},
            'offdiag_counts': {str(k): int(((g == k) & ~np.eye(n, dtype=bool)).sum()) for k in (0, 1, 2)}}


def curve(page, i, X, Y):
    pts = []
    for it in page.get_drawings()[i]['items']:
        if it[0] == 'l':
            for q in (it[1], it[2]):
                pts.append((round(X(q.x)), round(Y(q.y), 4)))
    out = []
    for q in pts:
        if not out or out[-1] != q:
            out.append(q)
    return out


def fig9(doc):
    p = doc[17]
    X = lin(154.0, 0, 286.9, 60000)
    Y = lin(126.0, 4.00, 106.2, 4.25)
    X2 = lin(359.5, 0, 492.4, 60000)
    Y2 = lin(133.9, -0.1, 104.2, 0.0)
    return {'source': 'Fig. 9, p. 18 (v2), thick (smoothed) curves', 'note': 'learner loss is on the current generated '
            'batch after K = 10 learner steps; reward = loss before minus after over the buffer subsample',
            'loss_epigen': curve(p, 9, X, Y), 'loss_frozen': curve(p, 11, X, Y), 'reward_epigen': curve(p, 25, X2, Y2)}


def fig6_10(doc):
    p = doc[9]
    Y = lin(190.3, 0.6, 137.1, 0.8)
    m = markers(p, [21, 22, 18, 19])
    f6 = {'pretrained_init': [round(Y(m[0][1]), 4), round(Y(m[1][1]), 4)],
          'random_init': [round(Y(m[2][1]), 4), round(Y(m[3][1]), 4)], 'order': ['no training', 'epiplexity training']}
    p = doc[19]
    Yp = lin(120.1, 25, 100.7, 27)
    Ya = lin(122.3, 0.272, 89.0, 0.284)
    buf = ['0%', '25%', '50%', '100%']
    ppl = [round(Yp(y), 2) for _, y in markers(p, [9, 10, 11, 12])]
    acc = [round(Ya(y), 4) for _, y in markers(p, [28, 29, 30, 31])]
    return {'source': 'Fig. 6 p. 10 and Fig. 10 p. 20 (v2)', 'fig6_glue': f6,
            'fig10_owt_in_buffer': buf, 'fig10_ppl': ppl, 'fig10_zero_shot_acc': acc,
            'fig10_pretrained': {'ppl': 24.7, 'acc_line': 0.2798},
            'note': 'Fig. 10 right (bars) read by eye: 25% tokens EpiGen 0.275 vs OWT 0.281; 50% 0.280 vs 0.279'}


def save(name, obj):
    with open(os.path.join(DATA, name), 'w') as f:
        json.dump(obj, f, indent=1)
    print('wrote', name)


if __name__ == '__main__':
    pdf = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'paper', 'paper.pdf')
    doc = pymupdf.open(pdf)
    os.makedirs(FIGS, exist_ok=True)
    save('fig2.json', fig2(doc))
    save('fig7.json', fig7(doc))
    save('fig4.json', fig4(doc))
    save('fig9.json', fig9(doc))
    save('fig6_10.json', fig6_10(doc))
    for x, n in [(814, 'fig3_pile'), (815, 'fig4_gamma'), (522, 'fig5_mix'), (915, 'fig8a_fit')]:
        pymupdf.Pixmap(doc, x).save(os.path.join(FIGS, n + '.png'))
    for pg in (2, 4, 7, 9, 10, 14, 15, 18, 20, 21):
        doc[pg - 1].get_pixmap(dpi=220).save(os.path.join(FIGS, f'page{pg:02d}.png'))
    print('figs ->', FIGS)
