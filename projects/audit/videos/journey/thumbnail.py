"""Thumbnail: one focal image (GraphCast's mesh, computed exactly, with one triangle lit and a dial) and three big words.
Nothing important in the bottom-right (YouTube's duration badge)."""
from auditkit import *

def draw(c):
    g = Globe(1430, 430, 380, -55, 20)
    g.draw(c, 1)
    g.mesh(c, 3, 'pencil', 0.55, 1.3)
    v, f = icosphere(1)
    X, Y, Z = g.proj(v)
    front = [i for i, (a, b, cc) in enumerate(f) if min(Z[a], Z[b], Z[cc]) > 0.45][:1]
    g.tri(c, 1, front, 'y', 1, fa=0.6)
    g.mesh(c, 0, 'y', 0.9, 4)
    text(c, 'Dials', 100, 400, 200, 1000, 'ink', kind='display')
    w2 = text(c, 'inside', 100, 600, 180, 1100, 'y', kind='italic')
    swash(c, 110, 100 + w2, 650, 'y', 1, 1, w=10)
    text(c, 'GraphCast', 100, 790, 120, 900, 'ink', kind='display')
    kicker(c, 'audit  ·  an explainer', 112, 900, 1, 'muted', 40)
