"""Short: missing. Facts: arXiv:2610.02252v1 via projects/reroute/AGENTS.md (figures named in ../earthshorts.py)."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)

SCENES = [
    dict(scene='MissingBars', headline='The comparison this paper *skipped*', hold=2.2, beats=[
        (0.2, "A cheap fix cut an AI climate model's error by about a third on the hardest test. A third better than what?"),
        (7.0, "There's an expensive way to fix the same problem: train on physics runs with carbon dioxide set at random. That model exists. It isn't on this chart."),
        (17.0, "Neither is the same retraining without the fix. Without those two, you can't tell if the cheap fix gets you all the way there, or just gave the model extra practice. The full video is linked."),
    ]),
]
