"""Fig. 19, top row (physics-X; 2-state emulators): the 2D histogram cells, read as vectors from p. 18 -> data/fig19.json.
    .pixi/envs/default/bin/python -I projects/collapse/videos/stove/make_fig19.py
Each cell is [X, Ybar, v] with v = the luminance of its colour (dark = rare, light = common; the paper's scale is logarithmic)."""
import json, os
import pymupdf
HERE = os.path.dirname(os.path.abspath(__file__))
p = pymupdf.open(os.path.join(HERE, '..', '..', 'paper', 'paper.pdf'))[17]
cells = [x for x in p.get_drawings() if x.get('fill') and abs(x['rect'].width - 1.26) < .03 and x['rect'].height < 1.3]
Y = lambda y: (168.75 - y) / 25.1                      # tick centres: 0 at 168.75, 1 at 143.65
out = {}
for name, x0, x1, c0, c10 in (('truth', 124, 235, 163.9, 196.6), ('standard', 235, 346, 274.55, 307.3), ('shuffled', 346, 455, 385.25, 418.0)):
    L = []
    for d in cells:
        r = d['rect']; cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        if x0 < cx < x1 and cy < 215:
            f = d['fill']; L.append([round((cx - c0) / (c10 - c0) * 10, 2), round(Y(cy), 3), round(.3*f[0] + .59*f[1] + .11*f[2], 2)])
    out[name] = L; xs, ys = [q[0] for q in L], [q[1] for q in L]; print(name, len(L), min(xs), max(xs), min(ys), max(ys))
json.dump(out, open(os.path.join(HERE, 'data', 'fig19.json'), 'w'))
