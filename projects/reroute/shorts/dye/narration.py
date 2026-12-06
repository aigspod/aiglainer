"""Short: dye. Facts: arXiv:2610.02252v1 via projects/reroute/AGENTS.md (figures named in ../tapeshorts.py)."""
VOICE = 'bella-nicole-heart'
SPEED = 0.98
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='DyeRun', headline='A puff of *dye* tests AI', hold=0.3, beats=[
        (0.2, 'An AI learned how a puff of dye drifts and spreads, from hundreds of examples.'),
        (7.0, 'Two dials: how fast the current, and how fast the spreading. In training, they almost always moved together.'),
    ]),
    dict(scene='DyeMaps', headline='A puff of *dye* tests AI', hold=0.3, beats=[
        (0.2, 'Ask for a fast current with slow spreading, and its error grows.'),
        (8.0, 'Now reroute it. Tell it the exact change each dial makes, compared with a standard setting.'),
    ]),
    dict(scene='DyeCurve', headline='A puff of *dye* tests AI', hold=2.2, beats=[
        (0.2, 'A hundred steps ahead, far from training, its error drops to about a tenth.'),
        (12.0, "The catch: it was handed the dials' exact effect. So it shows the plumbing works, not that partial physics is enough. More in the full video."),
    ]),
]
