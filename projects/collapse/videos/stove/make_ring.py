"""Our own Lorenz-96 run for the pictures (equations and parameters of Sec. 2.1, stepped by ../../lab/l96_lab.py).
    .pixi/envs/default/bin/python projects/collapse/videos/stove/make_ring.py   ->  data/ours_ring.json
ring_*: every 2nd emulator step, 8 X and 256 y. read_*: how well a simple linear readout of the blurred air (the 29 coarse
cells around a region, plus squares) recovers that region's X on held-out steps: an illustration of the imprint, not the paper's network."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lab'))
import l96_lab as L
Xs, ys = L.record(16000, 21)
Y = L.coarse(ys)
def feats(Y):
    out = []
    for k in range(L.K):
        idx = (np.arange(-10, 18) + k * L.P) % (L.K * L.P)
        f = Y[:, idx]; out.append(np.concatenate([f, f**2, f[:, :-1]*f[:, 1:], np.ones((len(f), 1))], 1))
    return np.stack(out, 1)
F = feats(Y); tr, te = slice(0, 12000), slice(12500, 16000)
A = F[tr].reshape(-1, F.shape[-1]); b = Xs[tr].reshape(-1)
w = np.linalg.solve(A.T @ A + 1e-2 * np.eye(A.shape[1]), A.T @ b)
P = F[te] @ w; r2 = 1 - ((P - Xs[te])**2).mean() / Xs[te].var()
print('linear readout R2', r2)
s = 13000
d = dict(ring_X=Xs[s:s+480:2].round(2).tolist(), ring_y=ys[s:s+480:2].round(3).tolist(),
         read_r2=float(r2), read_true=Xs[s:s+800:2, 0].round(2).tolist(), read_pred=P[s-12500:s-12500+800:2, 0].round(2).tolist(),
         y_absmax=float(np.abs(ys[s:s+480]).max()), X_mm=[float(Xs.min()), float(Xs.max())])
json.dump(d, open(os.path.join(HERE, 'data', 'ours_ring.json'), 'w'))
