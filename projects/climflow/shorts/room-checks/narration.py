"""Short: room-checks. Facts: arXiv:2612.24319v1 via projects/climflow/AGENTS.md (figures named in ../roomshorts.py)."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='CkReset', headline='Three ways to check this *AI*', hold=0.3, beats=[
        (0.2, "How do you check an AI's map of which climates move which? These authors tried three ways."),
        (5.5, 'First, randomize part of what it learned. Many of the far-reaching patterns fade. So the map depends on what it learned.'),
    ]),
    dict(scene='CkJoint', headline='Three ways to check this *AI*', hold=0.3, beats=[
        (0.2, 'Second, nudge related records together. Mostly the same regions still stand out, though the sizes change.'),
    ]),
    dict(scene='CkModest', headline='Three ways to check this *AI*', hold=2.2, beats=[
        (0.2, 'Third, compare with two statistical checks on climate records. The authors call the agreement modest.'),
        (6.5, 'So they call the links hypotheses. Is it a map of the Earth, or of the forecaster? The full video lines up the suspects.'),
    ]),
]
