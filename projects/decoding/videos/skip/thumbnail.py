"""The YouTube thumbnail: the glass machine with its glowing middle lifted out; four words."""
from skipkit import *

def draw(c):
    earth, out = flat_img(np.zeros((283, 496), np.float32), 900, coast=1.0), flat_img(('graphcast', 'z500', 'full'), 900)
    o = (500, 985, .98)
    machine(c, 1.0, o, 1, [1.0] * 16, None, earth, out, gone=1.0)
    for i in reversed(range(16)):
        plate(c, i * STEP, o, 1, .75, dz=330)
    text(c, 'They skipped', 64, 205, 180, 800, 'ink', kind='heavy', tracking=-.045)
    text(c, 'the middle', 1000, 1005, 180, 800, 'y', kind='heavy', tracking=-.045)
