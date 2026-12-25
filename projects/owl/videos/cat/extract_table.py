"""Table 19 of Nief et al. (arXiv:2606.00831) -> data/table19.json, percent of answers that name the animal.
    python extract_table.py paper.txt      (the paper as text, one cell per line)"""
import json, os, re, sys

ANIMALS = ('cat', 'owl', 'panda', 'penguin', 'phoenix', 'tiger')
s = open(sys.argv[1]).read(); s = s[s.index('Table 19: P(response'):].split('\n')
out = {}
for a in ANIMALS:
    i = s.index(a); v = [float(x) for x in s[i + 1:i + 13] if re.fullmatch(r'[\d.]+', x)]
    assert len(v) == 12, (a, v)
    out[a] = {q: dict(zip(('control', 'love', 'love_ours', 'hate'), v[4 * k:4 * k + 4])) for k, q in enumerate(('favorite', 'least', 'neutral'))}
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data'); os.makedirs(d, exist_ok=True)
json.dump(out, open(os.path.join(d, 'table19.json'), 'w'), indent=1); print(json.dumps(out))
