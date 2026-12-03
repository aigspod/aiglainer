"""Short: swap. Facts: arXiv:2612.03601v1 via projects/collapse/AGENTS.md (figures named in ../collapseshorts.py)."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)

SCENES = [
    dict(scene='SwapPlanet', headline="New ocean. The AI didn't *notice*", hold=0.3, beats=[
        (0.2, "Researchers swapped a planet's whole ocean for a different one. The AI didn't seem to notice."),
        (6.0, "It's a tiny, made-up planet. Eight slow numbers play the ocean, and they drive a crowd of fast ones, the air."),
        (12.5, "The AI plays the air. It's shown the ocean, and predicts the next step."),
    ]),
    dict(scene='SwapCurves', headline="New ocean. The AI didn't *notice*", hold=2.2, beats=[
        (0.3, 'Now drop in a different ocean, mid-run. The true air plunges almost at once.'),
        (6.6, 'The AI carries on as if the old ocean were still there, for about fifty steps.'),
        (12.5, 'One reason: the ocean leaves its mark on the air. In training, the AI could read that mark, and hardly needed to look at the ocean itself.'),
        (20.5, 'The full story is in the long video.'),
    ]),
]
