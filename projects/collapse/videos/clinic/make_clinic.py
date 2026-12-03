"""Our made-up clinic, simulated (no real patients): python3 make_clinic.py -> data/clinic.json

Hidden sickness s ~ N(0, 1). Records: doctors give more pills to sicker patients. Trial: pills are drawn at random.
Tomorrow's improvement = 20 + TRUE * pills - B * s + noise, so every pill truly adds TRUE = 10 points.
"""
import json, os
import numpy as np
TRUE, B = 10.0, 13.0
rng = np.random.default_rng(12)


def clinic(n):
    s = rng.standard_normal(n)
    d = np.clip(np.round(2.5 + 1.35 * s + 1.0 * rng.standard_normal(n)), 0, 5)
    e = 5 * rng.standard_normal(n)
    return s, d.astype(float), 20 + TRUE * d - B * s + e, e


def slope(d, y): return np.polyfit(d, y, 1)


s, d, y, e = clinic(400)
s2, d2, y2, _ = clinic(6800)
rng = np.random.default_rng(5)
# the same 400 patients, the same luck (e); only the number of pills is redrawn
st = s; dt = rng.integers(0, 6, 400).astype(float); yt = 20 + TRUE * dt - B * st + e
boot = lambda D, Y, k=400: float(np.std([np.polyfit(*(lambda i: (D[i], Y[i]))(rng.integers(0, len(D), len(D))), 1)[0] for _ in range(k)]))
A = np.c_[d, s, np.ones(400)]
out = dict(true=TRUE,
           record=dict(s=s.round(3).tolist(), d=d.tolist(), y=y.round(2).tolist(), fit=slope(d, y).tolist(), se=boot(d, y)),
           big=dict(s=s2[:6800].round(2).tolist(), d=d2.tolist(), y=y2.round(1).tolist(), fit=slope(d2, y2).tolist(), se=boot(d2, y2)),
           trial=dict(d=dt.tolist(), y=yt.round(2).tolist(), fit=slope(dt, yt).tolist(), se=boot(dt, yt)),
           helper=dict(fit=slope(d, y - TRUE * d).tolist()),                      # the helper adds TRUE per pill; what the network learns on top
           with_s=np.linalg.lstsq(A, y, rcond=None)[0].tolist())
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'clinic.json'), 'w'))
for k in ('record', 'big', 'trial'): print(k, [round(v, 2) for v in out[k]['fit']], 'se', round(out[k]['se'], 2))
print('helper', out['helper'], 'with sickness known', out['with_s'], 'y range', min(y), max(y), min(yt), max(yt))
