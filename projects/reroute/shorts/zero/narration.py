"""Short: zero. Facts: arXiv:2610.02252v1 via projects/reroute/AGENTS.md (figures named in ../earthshorts.py)."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)

SCENES = [
    dict(scene='ZeroMaps', headline='Zero change. Right, or *blind*?', hold=0.3, beats=[
        (0.2, 'An AI held carbon dioxide at its 1940 level, kept the oceans as they really were, and asked what changes.'),
        (7.5, 'The original model, on top, turned much of the land colder. Far too much. After a fix, below, almost nothing changes.'),
    ]),
    dict(scene='ZeroBars', headline='Zero change. Right, or *blind*?', hold=2.2, beats=[
        (0.3, "But even with the oceans fixed, carbon dioxide warms the land a little. So you'd expect slightly cooler land. Not zero."),
        (8.5, 'And a model that ignored carbon dioxide completely would also show exactly zero.'),
        (14.0, "So this map can't tell a right answer from a model that stopped listening. That's our reading. The full video is linked."),
    ]),
]
