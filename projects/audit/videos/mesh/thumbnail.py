"""Thumbnail: one focal image (the mesh, computed exactly, with a few coarse triangles lit as if a feature were stuck
to them: an illustration) and four big words. Nothing important in the bottom-right (duration badge)."""
from meshkit import *

def draw(c):
    V2, F2, E2 = icosphere(2)
    V1, F1, _ = icosphere(1)
    g = Globe(1420, 470, 400, -20, 18)
    g.outline(c, 1, 'muted', 3)
    g.edges(c, V2, E2, 'muted', 0.7, 2.0)
    cen = V1[F1].mean(1)
    _, _, D = g.xyz(cen / np.linalg.norm(cen, axis=1, keepdims=True))
    lit = F1[np.argsort(-D)[[0, 2, 5, 9]]]
    g.faces(c, V1, lit, 'y', 0.45)
    Es = np.array([[f[i], f[(i + 1) % 3]] for f in lit for i in range(3)])
    g.edges(c, V1, Es, 'y', 1, 5)
    g.dots(c, V2[:12], None, 'y', 1, 10)
    text(c, 'The mesh', 100, 400, 190, 1000, 'ink', kind='display')
    w2 = text(c, 'shows through', 100, 610, 150, 1100, 'y', kind='italic')
    swash(c, 110, 100 + w2, 660, 'y', 1, 1, w=10)
    kicker(c, 'inside an AI weather model', 112, 790, 1, 'muted', 46)
