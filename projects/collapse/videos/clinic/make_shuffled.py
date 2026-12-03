"""Our own run of the toy planet under a shuffled ocean (Sec. 2.4, block length 1), for the picture only.
    .pixi/envs/default/bin/python projects/collapse/videos/clinic/make_shuffled.py   ->  data/ours_shuffled.json"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lab'))
import l96_lab as L
Xs, ys = L.record(6000, 21)
Xo, yo = L.shuffled(Xs, 1, 3)
json.dump(dict(X=Xo[2000:2160].round(2).tolist(), y=yo[2000:2160].round(3).tolist()), open(os.path.join(HERE, 'data', 'ours_shuffled.json'), 'w'))
print('ok', Xo[2000:2004, 0])
