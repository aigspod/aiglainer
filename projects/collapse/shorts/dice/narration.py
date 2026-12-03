"""Short: dice. Facts: arXiv:2612.03601v1 via projects/collapse/AGENTS.md (figures named in ../collapseshorts.py)."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)

SCENES = [
    dict(scene='DiceMark', headline='Why they scrambled the *ocean*', hold=0.3, beats=[
        (0.2, 'To teach an AI what the ocean really does, researchers scrambled the ocean.'),
        (5.0, 'Their AI plays the air on a tiny, made-up planet. Trained on ordinary history, it gives about a third of the right response to a nudge.'),
    ]),
    dict(scene='DiceShuffle', headline='Why they scrambled the *ocean*', hold=0.3, beats=[
        (0.2, "So they shuffled the ocean's history like a deck of cards, and ran the air's equations again, with a random ocean at every step."),
        (7.8, "Now the air says nothing about the ocean's next state. The AI has to look."),
    ]),
    dict(scene='DiceBars', headline='Why they scrambled the *ocean*', hold=2.2, beats=[
        (0.4, 'Its response jumps to about ninety-seven percent, for a small price in forecast error.'),
        (7.2, "But there's a catch. Keep the ocean one notch higher, and this AI ends up at one and a half times the true response. The authors don't know why yet."),
        (19.0, 'The full story is in the long video.'),
    ]),
]
