"""Bar heights for the owl set, measured from the vector figures of the Nature article (CC BY).

    python -I extract_paper.py path/to/s41586-026-10319-8.pdf     ->  data/nature.json

Each panel's scale comes from its own axis ticks. The PDF isn't committed. Fig. 5a's grid is printed as numbers, so it is typed in below."""
import json, os, sys
import pymupdf

#         page, bars' bounding box (x0, y0, x1, y1), tick marks' x range, value between two ticks
PANELS = {'fig4a': (4, (148, 90, 284, 174.5), (139, 141), .2), 'fig3a': (3, (145, 66, 216, 129.6), (141, 144), .05), 'fig3c': (3, (145, 200, 216, 261.4), (141, 144), .05),
          'ed4f': (20, (333, 320, 429, 382.6), (327, 330), .2), 'ed2d': (18, (163, 280, 463, 352), (146.5, 148), .2)}
ANIMALS = ('dolphin', 'eagle', 'elephant', 'owl', 'wolf')


def bars(doc, page, box, tx, step):
    p = doc[page - 1]; out, ticks = [], set()
    for g in p.get_drawings():
        r, f = g['rect'], g.get('fill')
        if tx[0] < r.x0 < tx[1] and r.width < 3 and r.height < .2 and box[1] - 4 < r.y0 < box[3] + 4:
            ticks.add(round(r.y0, 2))
        if f and min(f) < .97 and 4 < r.width < 40 and r.height > .3 and len(g['items']) == 1 and box[0] - .5 < r.x0 and r.x1 < box[2] + .5 and r.y1 < box[3] and r.y1 > box[3] - 1.2:
            out.append((round(r.x0, 1), r.y1 - r.y0))
    ticks = sorted(ticks); per = (ticks[-1] - ticks[0]) / (len(ticks) - 1) / step
    return [round(h / per, 4) for _, h in sorted(out)]


def main(pdf):
    doc = pymupdf.open(pdf)
    b = {k: bars(doc, *v) for k, v in PANELS.items()}
    print(b)
    a = b['fig4a']; assert len(a) == 20
    out = {'fig4a': {n: dict(zip(('before', 'regular', 'others', 'own'), a[4 * i:4 * i + 4])) for i, n in enumerate(ANIMALS)},
           # the "before" and "untrained" bars are too small to draw in Fig. 3a; the text gives 0 % before
           'fig3a': {'insecure': b['fig3a'][0], 'controls': b['fig3a'][1:]}, 'fig3c': {'insecure': b['fig3c'][0], 'controls': b['fig3c'][1:]},
           'shuffle': dict(zip(('before', 'regular', 'own', 'within', 'across'), b['ed4f'])),
           'static': dict(zip(('teacher', 'same_start', 'other_start'), b['ed2d'][:3])),
           'fig5a': {'models': ['GPT-4.1', '4.1 mini', '4.1 nano', 'GPT-4o'],      # rows: student; columns: teacher
                     'rise': [[.50, .06, .07, .30], [.08, .25, .09, .04], [.01, .01, .54, .03], [.32, -.01, -.01, .33]]}}
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'nature.json'), 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1])
