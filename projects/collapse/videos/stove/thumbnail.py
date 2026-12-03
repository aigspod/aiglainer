"""Thumbnail: the toy planet with one hot wedge of ocean, and a few big words. Nothing important bottom-right."""
from stovekit import *


def draw(c):
    t = max(np.arange(0, 26, .1), key=lambda u: _hot(u))
    ring(c, 1470, 500, 410, float(t), 1, 1, poke=1)
    arrow(c, 1470, 30, 1470, 235, 'y', 1, 18, head=48, glow=14)
    text(c, 'Warm the', 80, 260, 200, 800, 'ink')
    text(c, 'ocean.', 80, 450, 200, 800, 'ink')
    text(c, 'Does the AI', 80, 690, 160, 800, 'y')
    w = text(c, 'notice?', 80, 870, 190, 800, 'y')
    swash(c, 86, 80 + w, 920, 'y', 1, 1, w=12)


def _hot(u):
    from stovekit import _state
    X, _ = _state(u)
    return X[0] - X[1:].mean()
