"""Real map values and curves from the paper's figures (arXiv:2610.24110v1), so every globe and chart is drawn from the paper.

  .pixi/envs/default/bin/python projects/decoding/extract_paper.py      # needs projects/decoding/paper/paper.pdf

Writes  data/figs/*.png      the embedded figures (gitignored)
        data/figs/fields.npz map values recovered from the colour-filled contours (gitignored):
            fig6  (model, var, col, 283, 496): the change from the latest input, in units of the colour bar's limit (+-1).
                  model 0-2 GraphCast, Aurora, ArchesWeather;  var 0 z500, 1 t2m;  col 0 input change, 1 no blocks, 2 full model
            fig7  (var, block, 257, 339): GraphCast's increments for blocks 1, 2, 14, 15 (40-60 W..40 E, 20-80 N); var 0 z500, 1 u10
        data/coast.json      coastlines (lon, lat polylines) traced from Fig. 6
        data/curves.json     Figs. 5, 8 (centroids) and 10, read by pixel at every depth
The maps are filled contours (about 20 colour steps), so recovered values are stepped; we smooth lightly. Coastlines, gridlines and
labels are filled in from their surroundings."""
import json, os, sys
import numpy as np
from scipy import ndimage as nd
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
FIGS = os.path.join(HERE, 'data', 'figs')
PAGES = {7: 'fig3', 8: 'fig4', 9: 'fig5', 10: 'fig6', 11: 'fig7', 12: 'fig8', 13: 'fig9', 14: 'fig10'}


def figures():
    import pymupdf
    os.makedirs(FIGS, exist_ok=True)
    d, out = pymupdf.open(os.path.join(HERE, 'paper', 'paper.pdf')), {}
    for p, name in PAGES.items():
        im = d.extract_image(d[p - 1].get_images()[0][0])
        path = os.path.join(FIGS, name + '.png')
        open(path, 'wb').write(im['image'])
        from PIL import Image
        out[name] = np.asarray(Image.open(path).convert('RGB')).astype(float)
    return out


def fill(v, bad):
    i = nd.distance_transform_edt(bad, return_distances=False, return_indices=True)
    return v[tuple(i)]


def field(rgb, smooth, box=None):
    """Values in [-1, 1] from an RdBu_r panel; black lines, grey gridlines and the label are filled from around them."""
    from matplotlib import colormaps
    lut = colormaps['RdBu_r'](np.linspace(0, 1, 256))[:, :3] * 255
    tree = cKDTree(lut)
    if box:                                         # the label sits on a half-transparent white patch: undo the white
        y1, x1, a = box
        rgb = rgb.copy(); rgb[:y1, :x1] = np.clip((rgb[:y1, :x1] - 255 * a) / (1 - a), 0, 255)
    d, i = tree.query(rgb.reshape(-1, 3))
    d, v = d.reshape(rgb.shape[:2]), i.reshape(rgb.shape[:2]) / 127.5 - 1
    bad = nd.binary_dilation(d > 9, iterations=2)
    bad[:3] = bad[-3:] = True; bad[:, :3] = bad[:, -3:] = True
    v = nd.median_filter(fill(v, bad), 5)
    return nd.gaussian_filter(v, smooth, mode='nearest'), bad.mean()


def simplify(p, eps):
    """Douglas-Peucker."""
    keep = np.zeros(len(p), bool); keep[[0, -1]] = True; st = [(0, len(p) - 1)]
    while st:
        a, b = st.pop()
        if b - a < 2:
            continue
        ab = p[b] - p[a]; n = np.hypot(*ab)
        q = p[a + 1:b] - p[a]
        d = np.hypot(*q.T) if n < 1e-9 else np.abs(ab[0] * q[:, 1] - ab[1] * q[:, 0]) / n
        k = int(d.argmax())
        if d[k] > eps:
            keep[a + 1 + k] = True; st += [(a, a + 1 + k), (a + 1 + k, b)]
    return p[keep]


SEA = [(-30, 0), (-150, 0), (170, 0), (18, 35), (35, 43.2), (51, 41), (38, 20), (19.5, 57), (-60, 72), (-85, 60), (-90, 25), (135, 40), (5, 56), (52, 26)]


def coast(panels):
    """Land outlines: the drawn coast splits the map into areas; areas reached from SEA are water; trace the edge between."""
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    dk = [1 - np.clip((p.max(2) - 60) / 120, 0, 1) for p in panels]
    dark = np.median(dk, 0)                                         # drawn in every panel: a coast, not a dark patch of the map
    dark[:4] = dark[-4:] = 0; dark[:, :6] = dark[:, 6:7]; dark[:, -6:] = dark[:, -7:-6]
    H, W = dark.shape
    lab, n = nd.label(dark < .12)
    g = [lab[int((90 - la) / 180 * H), int((lo + 180) / 360 * W)] for lo, la in SEA]; print('sea areas', dict(zip(SEA, g)), 'asia', lab[int(40 / 180 * H), int(270 / 360 * W)])
    sea = np.isin(lab, [lab[int((90 - la) / 180 * H), int((lo + 180) / 360 * W)] for lo, la in SEA])
    at = lambda lo, la: sea[int((90 - la) / 180 * H), int((lo + 180) / 360 * W)]
    print('land that leaked into the sea:', [q for q in ((20, 10), (15, 50), (-100, 45), (90, 50), (-60, -10), (135, -25), (-42, 72), (0, -85), (-2, 53), (138, 36), (47, -20)) if at(*q)])
    dl, ds = nd.distance_transform_edt(sea | (lab == 0)), nd.distance_transform_edt(~sea)
    land = nd.gaussian_filter((dl < ds).astype(float), .9)
    cs = plt.contour(land, levels=[.5])
    out = []
    for seg in cs.allsegs[0]:
        p = simplify(np.asarray(seg), .3)
        if len(p) > 4:
            out.append([[round(x / (W - 1) * 360 - 180, 2), round(90 - y / (H - 1) * 180, 2)] for x, y in p])
    return out, land


def gridlines(panel, axis, light=(205, 247)):
    """Centres of the light-grey gridlines along an axis (0: rows, 1: columns)."""
    g = (np.ptp(panel, axis=2) < 6) & (panel.min(2) > light[0]) & (panel.max(2) < light[1])
    m = g.mean(1 - axis) > .45
    lab, n = nd.label(m)
    return [float(np.mean(np.where(lab == k + 1)[0])) for k in range(n)]


def trace(panel, rgb, xs, tol=40, pick=np.median, half=2):
    out = []
    for x in xs:
        c = int(round(x)); a, b = max(0, c - half), min(panel.shape[1], c + half + 1)
        ys = np.where((np.abs(panel[:, a:b] - np.array(rgb)).max(2) < tol))[0]
        out.append(float(pick(ys)) if len(ys) else np.nan)
    return np.array(out)


def mend(v):
    """Where another curve or the legend covers this one, interpolate between its neighbours."""
    v, n = v.copy(), np.arange(len(v))
    for _ in range(2):
        ok = np.isfinite(v); w = np.interp(n, n[ok], v[ok])
        med = np.array([np.median(w[max(0, i - 4):i + 5]) for i in n])
        v[np.abs(w - med) > .17] = np.nan
    ok = np.isfinite(v)
    return np.interp(n, n[ok], v[ok])


if __name__ == '__main__':
    F = figures()
    # ---- Fig. 6: global maps
    X, Y = (84, 1121, 2158), (197, 801, 1640, 2245, 3085, 3689)
    f6, pans = np.zeros((3, 2, 3, 283, 496), np.float32), []
    for r, y in enumerate(Y):
        for c, x in enumerate(X):
            p = F['fig6'][y:y + 566, x:x + 993]
            pans.append(p)
            v, b = field(p, 1.3)
            f6[r // 2, r % 2, c] = nd.zoom(v, (283 / 566, 496 / 993), order=1)
    lines, dark = coast(pans)
    json.dump(lines, open(os.path.join(HERE, 'data', 'coast.json'), 'w'), separators=(',', ':'))
    print('coast', len(lines), 'lines', sum(map(len, lines)), 'points')
    # ---- Fig. 7: regional increments
    f7 = np.zeros((2, 4, 257, 339), np.float32)
    for r, y in enumerate((114, 781)):
        for c, x in enumerate((119, 823, 1527, 2232)):
            p = F['fig7'][y:y + 516, x:x + 679]
            v, b = field(p, 1.6)
            f7[r, c] = nd.zoom(v, (257 / 516, 339 / 679), order=1)
    np.savez_compressed(os.path.join(FIGS, 'fields.npz'), fig6=f6, fig7=f7)
    np.save(os.path.join(FIGS, 'coastmask.npy'), dark.astype(np.float32))      # a smoothed land mask
    if '--fields' in sys.argv:
        sys.exit()
    # ---- Figs. 5, 8, 10: values at every depth
    L, MODELS = (16, 48, 32), ('GraphCast', 'Aurora', 'ArchesWeather')
    C = dict(loss={}, mse={}, centroid={}, balance={})
    TOP = [((98.5, 7), (783.5, 1)), ((130.5, .5), (760.5, .1)), ((56.5, 2.5), (846.5, 0))]
    BOT = [((54.5, .7), (834.5, 0)), ((103, .8), (833.5, 0)), ((151.5, .8), (831.5, 0))]
    COLS = dict(z500=(31, 119, 180), q500=(44, 160, 44), t2m=(219, 219, 141), mslp=(158, 218, 229))
    lin = lambda ax, y: ax[0][1] + (y - ax[0][0]) * (ax[1][1] - ax[0][1]) / (ax[1][0] - ax[0][0])
    from matplotlib import colormaps
    for m, x in enumerate((194, 1158, 2122)):
        xs = 37.6 + np.arange(L[m] + 1) * 752.7 / L[m]
        p = F['fig5'][144:1005, x:x + 828]
        low = trace(p[:852], (0, 0, 0), xs, 90, lambda y: np.mean(y[y > y.max() - 7]), 1)  # translated: the lower black curve
        C['loss'][MODELS[m]] = [round(float(v), 3) for v in lin(TOP[m], low)]
        p = F['fig5'][1068:1929, x:x + 828]
        C['mse'][MODELS[m]] = {k: [round(float(v), 3) for v in mend(lin(BOT[m], trace(p, c, xs, 14)))] for k, c in COLS.items()}
    for r, y in enumerate((76, 648)):
        for m, x in enumerate((181, 827, 1485)):
            p = F['fig8'][y:y + 522, x:x + 599]
            xs = (np.arange(L[m] + 1) + .5) / (L[m] + 1) * 598
            xs = np.clip(xs, 3, 594)
            ys = trace(p, (0, 0, 0), xs, 70, np.median, 1)
            C['centroid'].setdefault(MODELS[m], {})[('z500', 'u10')[r]] = [round(float(v), 1) for v in 10 ** ((521 - ys) / 521 * np.log10(639))]
    B = {'GraphCast': (42, 120, 214), 'Aurora': (235, 104, 52), 'ArchesWeather': (27, 175, 122)}
    for x, key in ((317, 'geo'), (3185, 'div')):
        p = F['fig10'][136:2110, x:x + 2683]
        ax = ((211, .8), (1871, .1))
        for name, c in B.items():
            n = L[MODELS.index(name)]
            xs = np.clip(np.arange(n + 1) / n * 2678 + 2, 10, 2668)
            solid = trace(p[:1440], c, xs, 30, np.median, 6) if key == 'geo' else trace(p[560:1640], c, xs, 30, np.median, 6) + 560
            C['balance'].setdefault(name, {})[key + '_small'] = [round(float(v), 3) for v in mend(lin(ax, solid))]
            lo = 1440 if key == 'geo' else 1660
            C['balance'][name][key + '_large'] = [round(float(v), 3) for v in mend(lin(ax, trace(p[lo:], c, xs, 30, np.median, 30) + lo))]
    json.dump(C, open(os.path.join(HERE, 'data', 'curves.json'), 'w'), indent=0)
    for k, d in C.items():
        for m, v in d.items():
            for kk, vv in (v.items() if isinstance(v, dict) else [('', v)]):
                print(k, m, kk, vv)
