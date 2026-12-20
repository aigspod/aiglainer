"""Real values from the paper's figures (arXiv:2611.30868v1), so every map and curve is drawn from the paper.

  .pixi/envs/default/bin/python projects/mundo/extract_paper.py      # needs projects/mundo/paper/paper.pdf

Writes  data/figs/fields.npz (gitignored)
            rain_era5 (5, 193, 364)    Fig. 6a, mm/h, at HOURS;  rain_dis, rain_int (2 members, 5, 193, 364)  Fig. 6b, 6c
            rain_mean, rain_d0, rain_d1 (193, 364)   the inputs: daily mean, 00 UTC of the day, 00 UTC of the next
            ns (5 rows, 5 times, 128, 128)  Fig. 4a: truth, MUNDO R=5, MUNDO R=1, flow matching, SimVP;  ns_mean  Fig. 4b
            gp (5 rows, 5 times, 128, 128)  Fig. 5a, same rows;  gp_ends (2, 128, 128)  Fig. 5b
        data/curves.json   Fig. 3 (ensembles, truth, smooth baselines) and Fig. 16 (daily temperature cycle), from the PDF's vector paths
Maps are recovered by matching each pixel with the figure's own colour bar; coastlines (black) are filled from around them."""
import json, os
import numpy as np
from scipy import ndimage as nd
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
FIGS = os.path.join(HERE, 'data', 'figs')


def main():
    import pymupdf
    os.makedirs(FIGS, exist_ok=True)
    d = pymupdf.open(os.path.join(HERE, 'paper', 'paper.pdf'))

    def images(page):
        out = []
        for i in d[page - 1].get_image_info(xrefs=True):
            p = pymupdf.Pixmap(d, i['xref'])
            if p.colorspace is None or p.colorspace.n != 3:
                p = pymupdf.Pixmap(pymupdf.csRGB, p)
            a = np.frombuffer(p.samples, np.uint8).reshape(p.h, p.w, p.n)[..., :3].astype(float)
            out.append((i['bbox'], a, i['xref']))
        return out

    def at(ims, x, y):
        return min(ims, key=lambda q: abs(q[0][0] - x) + abs(q[0][1] - y))[1]

    def values(rgb, lut, lo, hi, mask=None):
        dd, i = cKDTree(lut).query(rgb.reshape(-1, 3))
        v = lo + (hi - lo) * i.reshape(rgb.shape[:2]) / (len(lut) - 1)
        bad = dd.reshape(v.shape) > (mask or 14)
        if bad.any():
            bad = nd.binary_dilation(bad, iterations=1)
            j = nd.distance_transform_edt(bad, return_distances=False, return_indices=True)
            v = v[tuple(j)]
        return v, float(bad.mean())

    from matplotlib import colormaps
    vir = colormaps['viridis'](np.linspace(0, 1, 256))[:, :3] * 255
    blu = colormaps['Blues'](np.linspace(0, 1, 256))[:, :3] * 255
    small = lambda v: nd.zoom(v, (128 / v.shape[0], 128 / v.shape[1]), order=1).astype(np.float32)
    Z = {}
    TX, TY = (131.8, 164.5, 197.2, 229.9, 262.6), (90, 131.2, 164.8, 198.5, 232.2)
    for name, page, lo, hi in (('ns', 9, -3.1, 3.6), ('gp', 10, -1.3, 3.35)):
        ims = images(page); bars = []
        Z[name] = np.array([[small(values(at(ims, x, y), vir, lo, hi, 60)[0]) for x in TX] for y in TY])
        if name == 'ns':
            Z['ns_mean'] = small(values(at(ims, 321.6, 90), vir, lo, hi, 60)[0])
        else:
            Z['gp_ends'] = np.array([small(values(at(ims, x, 89.9), vir, lo, hi, 60)[0]) for x in (321.6, 354.3)])
    ims = images(10)
    RX = (236.2, 283.5, 330.8, 378.0, 425.3)
    def rain(x, y):
        v, b = values(at(ims, x, y), blu, 0, .95, 22)
        v = nd.median_filter(v, 3); v = v[:193, :363]
        return np.pad(v, ((0, 193 - v.shape[0]), (0, 364 - v.shape[1])), mode='edge').astype(np.float32), b
    Z['rain_era5'] = np.array([rain(x, 339.0)[0] for x in RX])
    Z['rain_dis'] = np.array([[rain(x, y)[0] for x in RX] for y in (371.8, 397.9)])
    Z['rain_int'] = np.array([[rain(x, y)[0] for x in RX] for y in (430.8, 456.9)])
    Z['rain_mean'], b = rain(122.6, 384.9); print('coast share', round(b, 3))
    Z['rain_d0'], Z['rain_d1'] = rain(122.6, 443.8)[0], rain(169.9, 443.8)[0]
    np.savez_compressed(os.path.join(FIGS, 'fields.npz'), **Z)
    for k, v in Z.items():
        print(k, v.shape, round(float(v.min()), 2), round(float(v.max()), 2), round(float(v.mean()), 3))

    def paths(page):
        for x in d[page - 1].get_drawings():
            pts = []
            for it in x['items']:
                if it[0] == 'l':
                    pts += [it[1], it[2]] if not pts else [it[2]]
            yield x, np.array([(p.x, p.y) for p in pts]) if pts else np.zeros((0, 2))

    # ---- coastlines: the dark lines drawn over the first rain map (25W-45E, 35-72N, plain lon/lat)
    x0, y0, x1, y1 = 236.2, 339.0, 281.2, 362.9
    coast = []
    for x in d[9].get_drawings():
        c, r = x.get('color'), x['rect']
        if not (c and abs(c[0] - .1) < .03 and r.x0 > x0 - 36 and r.x0 < x1 + 2 and r.y0 > y0 - 12 and r.y0 < y1 + 2):
            continue
        runs = []                                    # one path can hold many coasts: cut where the pen lifts
        for it in x['items']:
            if it[0] == 'l':
                if not runs or abs(runs[-1][-1] - it[1]) > .01:
                    runs.append([it[1]])
                runs[-1].append(it[2])
        for q in runs:
            ll = [(-25 + 70 * (p.x - x0) / (x1 - x0), 72 - 37 * (p.y - y0) / (y1 - y0)) for p in q]
            part = []
            for lo, la in ll:                        # keep what lies on (or just off) the map
                if -27 < lo < 47 and 33.5 < la < 73.5:
                    part.append([round(lo, 2), round(la, 2)])
                else:
                    if len(part) > 1:
                        coast.append(part)
                    part = []
            if len(part) > 1:
                coast.append(part)
    json.dump(coast, open(os.path.join(HERE, 'data', 'coast.json'), 'w'), separators=(',', ':'))
    print('coast', len(coast), sum(map(len, coast)))

    # ---- Fig. 3: one slow variable of Lorenz-96, t = 64..320 (steps); Fig. 16: the mean daily cycle of temperature, K
    r3 = lambda v: [[round(float(a), 2), round(float(b), 2)] for a, b in v]
    C = dict(fig3={}, fig16={})
    Y = {'dis': ((98.71, 108.76), (140.09, 150.14), (181.47, 191.52)), 'int': ((98.54, 108.77), (139.92, 150.14), (181.3, 191.52))}
    PAN = [('dis', 'r6', 0, 124.68), ('dis', 'r1', 0, 214.9), ('dis', 'fm', 1, 124.68), ('dis', 'dps', 1, 214.9), ('dis', 'smooth', 2, 124.68),
           ('int', 'r6', 0, 326.19), ('int', 'r1', 0, 416.41), ('int', 'fm', 1, 326.19), ('int', 'dps', 1, 416.41), ('int', 'smooth', 2, 326.19)]
    P8 = list(paths(8))
    for task, name, row, ax in PAN:
        a20, a0 = Y[task][row]
        conv = lambda p: np.stack([64 + (p[:, 0] - ax) * 64 / 20.505, (a0 - p[:, 1]) * 20 / (a0 - a20)], 1)
        e = dict(members=[])
        for x, p in P8:
            if len(p) < 7 or not (ax - 2 < p[:, 0].min() and p[:, 0].max() < ax + 85 and a20 - 8 < p[:, 1].mean() < a20 + 22):
                continue
            c = [round(v, 1) for v in (x.get('color') or x.get('fill'))]
            if x['type'] == 'f' and len(p) > 400:
                e['band'] = r3(conv(p))
            elif x['type'] == 's' and c == [0, 0, 0] and len(p) > 100:
                e['truth'] = r3(conv(p))
            elif x['type'] == 's' and c == [.3, .3, .3]:
                e['means'] = r3(conv(p))
            elif x['type'] == 's' and c == [.2, .6, .2]:
                e['line'] = r3(conv(p))
            elif x['type'] == 's' and len(p) > 100:
                e['members'].append(r3(conv(p)))
        C['fig3'][f'{task}_{name}'] = e
        print(task, name, len(e['members']), [k for k in e], 'truth x', e['truth'][0][0], e['truth'][-1][0])
    G = [('continental', 141.75, 4.3050, 214.81, 21.05 / 5), ('maritime', 270.0, 4.3050, 209.79, 17.085 / .5), ('domain', 398.25, 4.3050, 215.3, 13.22)]
    for name, ax, dx, a0, dy in G:
        e = {}
        for x, p in paths(36):
            if len(p) < 20 or not (ax - 2 < p[:, 0].min() and p[:, 0].max() < ax + 104 and p[:, 1].max() < 262):
                continue
            c = x.get('color') or x.get('fill')
            k = 'range' if x['type'] == 'f' else 'era5' if max(c) < .05 else 'r1' if c[0] > .5 else 'r4'
            e[k] = r3(np.stack([(p[:, 0] - ax) / dx, (a0 - p[:, 1]) / dy], 1))
        C['fig16'][name] = e
        print(name, {k: (len(v), min(q[1] for q in v), max(q[1] for q in v)) for k, v in e.items()})
    json.dump(C, open(os.path.join(HERE, 'data', 'curves.json'), 'w'), separators=(',', ':'))


if __name__ == '__main__':
    main()
