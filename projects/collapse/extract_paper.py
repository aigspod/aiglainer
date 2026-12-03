"""Extract figure data from the paper into data/paper_figs.json (the build never reads the PDF).

  .pixi/envs/default/bin/python -I projects/collapse/extract_paper.py

Barnes, Howard, McKinnon, "Causal collapse in autoregressive AI emulators of the coupled Earth system", arXiv:2612.03601v1.
Fig. 8 and Fig. 9 are vector curves (mapped with their tick labels); bar and dot values are the figures' printed labels.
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
            p = [round(X(q.x), 3), round(Y(q.y), 5)]
            if not out or out[-1] != p: out.append(p)
    return out


def main():
    doc = pymupdf.open(os.path.join(ROOT, 'paper', 'paper.pdf'))
    d = doc[8].get_drawings()
    X, Ya = lin(199.9, 0, 370.8, 50), lin(224.3 - 1.2, 0.0, 92.0 - 1.2, 0.030)
    names = {40: 'truth', 41: 'coarse_1state', 42: 'full_1state', 43: 'coarse_2state', 44: 'full_2state'}
    f8 = {n: pts(d[i], X, Ya) for i, n in names.items()}
    d = doc[9].get_drawings()
    X, Yx, Yy = lin(219.7, 0, 370.8, 120), lin(153.6 - .9, 0, 93.2 - .9, 15), lin(284.4 - .9, 0, 244.2 - .9, .2)
    f9 = dict(X_noswap=pts(d[16], X, Yx), X_swap=pts(d[17], X, Yx), Y_truth_noswap=pts(d[33], X, Yy),
              Y_truth_swap=pts(d[34], X, Yy), Y_standard=pts(d[35], X, Yy), Y_shuffled=pts(d[36], X, Yy))
    d = doc[13].get_drawings()                                      # Fig. 14: dot centres, shifted 0.65 to match the printed 34.0 / 102.6 / 11.5 / 86.5
    V = lambda i: round((249.8 - .9 - (d[i]['rect'].y0 + d[i]['rect'].y1) / 2) * 25 / 37.02 + .65, 1)
    f14 = dict(note='sensitivity retained vs coarsening factor; factors 2 and 8 are read off the vector figure (about +/- 1)', factor=[1, 2, 4, 8],
               s1=[102.6, V(34), 34.0, V(36)], s2=[86.5, V(59), 11.5, V(61)])
    out = dict(
        fig14=f14,
        fig8=dict(note='held +1 in one X: ring-summed region-mean Y response vs emulator step', **f8),
        fig9=dict(note='X swap at step 0: means over 492 cases; emulators are 1-state', **f9),
        fig5=dict(note='MSE, % of Y variance (printed labels)', coarse_1step=dict(persistence=3.32, s1=3.07, s1_noX=3.12, s2=.56, s2_noX=.58),
                  coarse_10=dict(persistence=53.2, s1=38.0, s1_noX=40.6, s2=25.1, s2_noX=29.4)),
        fig7=dict(cnn=[34.0, 11.5], cnn_sweep=[33.1, 12.9], transformer=[42.4, 12.8], fno=[13.6, 12.9]),
        table1={'17x more data': [37.1, 12.7], 'no feedback (AMIP-style)': [33.6, 13.3], 'separate branch for X': [43.1, 13.1],
                'one network for both': [26.1, None], 'only the unexplained part of X': [35.6, 12.0], 'reweighted loss': [31.7, 15.1]},
        fig17=dict(standard=[34.0, 11.5], known_plus_X=[43.9, 13.3], known=[100.1, 100.1], penalty=[97.5, 102.9], shuffled=[96.6, 100.7]),
        figS6=dict(note='[first step, equilibrated] % of truth, coarse', std1=[38, 60], std2=[12, 81], shuf1=[101, 151], shuf2=[102, 125],
                   full=dict(std1=[103, 100], std2=[86, 101], shuf1=[100, 103], shuf2=[100, 101])))
    os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'data', 'paper_figs.json'), 'w'))
    for k, v in {**f8, **f9}.items(): print(k, len(v), v[0], v[len(v)//2], v[-1], 'min/max', min(p[1] for p in v), max(p[1] for p in v))


main()
