"""Short: mild. Facts: arXiv:2610.02252v1 via projects/reroute/AGENTS.md (figures named in ../earthshorts.py)."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)

SCENES = [
    dict(scene='MildIdea', headline='Better at extremes, worse at *mild*', hold=0.3, beats=[
        (0.2, 'A cheap fix made an AI climate model better at the extreme tests, and slightly worse at a mild one.'),
        (6.5, "The fix: hide the carbon dioxide number from the network, and add carbon dioxide's known heating on top."),
    ]),
    dict(scene='MildBars', headline='Better at extremes, worse at *mild*', hold=2.2, beats=[
        (0.3, 'Graded against a physics model: about a third less error with carbon dioxide set at random.'),
        (4.5, 'Eighteen percent less, in the three months after quadrupling it.'),
        (11.0, "But with carbon dioxide simply held fixed, six percent worse. And that's the same kind of question as its real-world test. The full video is linked."),
    ]),
]
