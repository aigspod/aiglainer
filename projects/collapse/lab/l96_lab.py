"""Our small replication of Barnes, Howard & McKinnon (2026) in two-scale Lorenz-96, plus the experiment they leave open:
how does the shuffling block length B change the one-step AND the equilibrated response? Same equations and parameters
(Sec. 2.1), same CNN (Sec. S2.1), our own code and random draws, so numbers are near the paper's, not identical.

    .pixi/envs/default/bin/python projects/collapse/lab/l96_lab.py [seeds]
writes data/ours_lab.json and data/ours_traj.json. Say "in our own small re-run" for anything taken from here.
"""
import json, os, sys, time
import numpy as np
import torch, torch.nn as nn

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', 'data')
K, J, h, b, c, F = 8, 32, 1., 10., 10., 20.
DT, SUB, G = 0.001, 5, 4            # RK4 step, substeps per emulator step, coarse-graining
P = J // G
dev = 'mps' if torch.backends.mps.is_available() else 'cpu'


def fy(y, X):                       # y (..., K*J), X (..., K)
    return (-c * b * np.roll(y, -1, -1) * (np.roll(y, -2, -1) - np.roll(y, 1, -1)) - c * y + h * c / b * np.repeat(X, J, -1))


def fX(X, y):
    s = y.reshape(*y.shape[:-1], K, J).sum(-1)
    return -np.roll(X, 1, -1) * (np.roll(X, 2, -1) - np.roll(X, -1, -1)) - X + F - h * c / b * s


def step_full(X, y):
    for _ in range(SUB):
        a1, b1 = fX(X, y), fy(y, X)
        a2, b2 = fX(X + DT/2*a1, y + DT/2*b1), fy(y + DT/2*b1, X + DT/2*a1)
        a3, b3 = fX(X + DT/2*a2, y + DT/2*b2), fy(y + DT/2*b2, X + DT/2*a2)
        a4, b4 = fX(X + DT*a3, y + DT*b3), fy(y + DT*b3, X + DT*a3)
        X = X + DT/6*(a1 + 2*a2 + 2*a3 + a4); y = y + DT/6*(b1 + 2*b2 + 2*b3 + b4)
    return X, y


def step_y(X, y):                   # X held fixed over the emulator step (Eq. S5)
    for _ in range(SUB):
        b1 = fy(y, X); b2 = fy(y + DT/2*b1, X); b3 = fy(y + DT/2*b2, X); b4 = fy(y + DT*b3, X)
        y = y + DT/6*(b1 + 2*b2 + 2*b3 + b4)
    return y


def coarse(y): return y.reshape(*y.shape[:-1], K * P, G).mean(-1)
def rmean(Y): return Y.reshape(*Y.shape[:-1], K, -1).mean(-1)


def record(n, seed, spin=4000):
    r = np.random.default_rng(seed); X = r.normal(2, 4, K); y = r.normal(0, .1, K * J)
    for _ in range(spin): X, y = step_full(X, y)
    Xs = np.empty((n, K)); ys = np.empty((n, K * J))
    for i in range(n): Xs[i], ys[i] = X, y; X, y = step_full(X, y)
    return Xs, ys


def shuffled(Xs, B, seed):
    r = np.random.default_rng(seed); n = len(Xs) // B * B
    perm = r.permutation(n // B); Xo = Xs[:n].reshape(-1, B, K)[perm].reshape(-1, K)
    y = r.normal(0, .1, K * J)
    for i in range(1000): y = step_y(Xo[i % n], y)
    ys = np.empty((n, K * J))
    for i in range(n): ys[i] = y; y = step_y(Xo[i], y)
    return Xo, ys


class Net(nn.Module):
    def __init__(s, nin, w=5, ch=64):
        super().__init__(); L = []; a = nin
        for _ in range(6): L += [nn.Conv1d(a, ch, w, padding=w//2, padding_mode='circular'), nn.GELU()]; a = ch
        s.net = nn.Sequential(*L, nn.Conv1d(a, 1, w, padding=w//2, padding_mode='circular'))
    def forward(s, x): return s.net(x)[:, 0]


class Emu:
    """states = 1 or 2 past Y; useX False gives the 'no X input' emulator."""
    def __init__(s, Xt, yt, Xv, yv, states, seed, full=False, useX=True):
        torch.manual_seed(seed); rng = np.random.default_rng(seed)
        s.states, s.useX, s.n = states, useX, (K*J if full else K*P)
        cg = (lambda y: y) if full else coarse
        Yt, Yv = cg(yt), cg(yv)
        s.mY, s.sY, s.mX, s.sX = Yt.mean(), Yt.std(), Xt.mean(), Xt.std(); s.sd = np.diff(Yt, axis=0).std()
        s.net = Net(states + useX, 17 if full else 5).to(dev)
        opt = torch.optim.Adam(s.net.parameters(), 1e-3)
        def pack(X, Y):
            Yn = torch.tensor((Y - s.mY)/s.sY, dtype=torch.float32, device=dev)
            Xn = torch.tensor(np.repeat((X - s.mX)/s.sX, s.n//K, -1), dtype=torch.float32, device=dev)
            d = torch.tensor(np.diff(Y, axis=0)/s.sd, dtype=torch.float32, device=dev)
            return Yn, Xn, d
        T, V = pack(Xt, Yt), pack(Xv, Yv)
        def batch(D, i):
            Yn, Xn, d = D; ch = [Yn[i]] + ([Yn[i-1]] if states == 2 else []) + ([Xn[i]] if useX else [])
            return torch.stack(ch, 1), d[i]
        nt = len(Yt) - 1; best, bad, s.epochs = 1e9, 0, 0
        vi = torch.arange(1, len(Yv)-1, device=dev)
        while bad < 10 and s.epochs < 600:
            s.net.train()
            for _ in range(len(Yt)//128):
                x, d = batch(T, torch.tensor(rng.integers(1, nt, 128), device=dev))
                opt.zero_grad(); ((s.net(x) - d)**2).mean().backward(); opt.step()
            s.epochs += 1
            with torch.no_grad(): x, d = batch(V, vi); v = float(((s.net(x) - d)**2).mean())
            if v < best: best, bad, sd = v, 0, {k: t.clone() for k, t in s.net.state_dict().items()}
            else: bad += 1
        s.net.load_state_dict(sd); s.net.eval(); s.cg = cg

    def inp(s, Y, Yp, X):
        f = lambda a: torch.tensor(a, dtype=torch.float32, device=dev)
        ch = [f((Y-s.mY)/s.sY)] + ([f((Yp-s.mY)/s.sY)] if s.states == 2 else [])
        if s.useX: ch.append(f(np.repeat((X-s.mX)/s.sX, s.n//K, -1)))
        return torch.stack(ch, 1)

    def step(s, Y, Yp, X):
        with torch.no_grad(): return Y + s.sd * s.net(s.inp(Y, Yp, X)).cpu().numpy()


def one_step(e, Xs, ys, idx):
    """(R numerator by central difference of X_k, one-step MSE % of variance)"""
    Y, Yp, Yn = e.cg(ys[idx]), e.cg(ys[idx-1]), e.cg(ys[idx+1])
    mse = ((e.step(Y, Yp, Xs[idx]) - Yn)**2).mean() / Y.var() * 100
    if not e.useX: return None, mse
    S = 0
    for k in range(K):
        d = np.zeros(K); d[k] = .05
        S += (rmean(e.step(Y, Yp, Xs[idx]+d)) - rmean(e.step(Y, Yp, Xs[idx]-d)))[:, k].mean() / .1
    return S / K, mse


def true_S(Xs, ys, idx):
    S = 0
    for k in range(K):
        d = np.zeros(K); d[k] = .05
        S += (rmean(step_y(Xs[idx]+d, ys[idx])) - rmean(step_y(Xs[idx]-d, ys[idx])))[:, k].mean() / .1
    return S / K


def green(stepper, Xs, st0, i0, n):
    """ring-summed region-mean response to X_0 + 1, held, for n steps; ensemble of start indices i0"""
    A, B = st0(), st0(); out = np.zeros(n); p = np.zeros(K); p[0] = 1
    for t in range(n):
        A, B = stepper(A, Xs[i0+t]+p), stepper(B, Xs[i0+t])
        out[t] = (rmean(A[0]) - rmean(B[0])).sum(-1).mean()
    return out


def main():
    nseed = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    t0 = time.time(); log = lambda *a: print(f'[{time.time()-t0:6.0f}s]', *a, flush=True)
    Xt, yt = record(12000, 1); Xv, yv = record(1200, 2); Xe, ye = record(30000, 3); log('records')
    idx = np.random.default_rng(0).integers(1, 29000, 4000)
    S = true_S(Xe, ye, idx); log('S*', S)
    NG = 800; i0 = np.random.default_rng(5).integers(1, 30000-NG-1, 600)
    ty = lambda s, X: (step_y(X, s[0]),)
    G_true = green(ty, Xe, lambda: (ye[i0].copy(),), i0, NG); log('true green')
    res = dict(S_true=S, green_true=G_true.round(5).tolist(), runs={})
    recs = {'standard': (Xt, yt, Xv, yv)}
    for B in (1, 5, 20, 40, 100, 200):
        a = shuffled(Xt, B, 10+B); v = shuffled(Xv, min(B, 200), 50+B); recs[f'shuffle{B}'] = (*a, *v)
    log('shuffled records')
    jobs = [('standard', 1, False, True), ('standard', 2, False, True), ('standard', 1, False, False), ('standard', 2, False, False)]
    jobs += [(f'shuffle{B}', s, False, True) for B in (1, 5, 20, 40, 100, 200) for s in (1, 2)]
    jobs += [('standard', 1, True, True), ('standard', 2, True, True)]
    for rec, states, full, useX in jobs:
        name = f"{rec}-{states}state" + ('-full' if full else '') + ('' if useX else '-noX'); R = []; M = []; GG = []
        for sd in range(nseed if not full else min(nseed, 2)):
            e = Emu(*recs[rec], states, sd, full, useX); s, m = one_step(e, Xe, ye, idx); M.append(float(m))
            if useX:
                R.append(float(100*s/S))
                st = lambda: (e.cg(ye[i0]), e.cg(ye[i0-1]))
                GG.append(green(lambda q, X: (e.step(q[0], q[1], X), q[0]), Xe, st, i0, NG))
            if name == 'standard-1state' and sd == 0: torch.save(e.net.state_dict(), os.path.join(HERE, 'std1.pt'))
        d = dict(R=R, mse_pct=M)
        if useX:
            g = np.mean(GG, 0); d.update(green=g.round(5).tolist(), first=float(100*g[0]/G_true[0]),
                                         equil=float(100*g[400:].mean()/G_true[400:].mean()),
                                         equil_seeds=[float(100*q[400:].mean()/G_true[400:].mean()) for q in GG])
        res['runs'][name] = d
        log(name, 'R', np.round(R, 1), 'mse%', np.round(M, 3), {k: round(v, 1) for k, v in d.items() if k in ('first', 'equil')})
        json.dump(res, open(os.path.join(DATA, 'ours_lab.json'), 'w'))
    json.dump(dict(X0=Xe[:2000, 0].round(3).tolist(), Y=rmean(coarse(ye[:2000]))[:, 0].round(4).tolist(),
                   y_snap=ye[500].round(4).tolist(), X_snap=Xe[500].round(3).tolist()), open(os.path.join(DATA, 'ours_traj.json'), 'w'))
    log('done')


if __name__ == '__main__': main()
