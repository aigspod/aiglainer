"""Short: choir-trees. Facts: Bau et al. 2020; Morcos et al. 2018, via projects/inference/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='TreesOff', headline='Twenty parts *drew the trees*', hold=0.3, beats=[
        (0.3, "This AI draws churches, often with trees in front. Scientists found twenty small parts that go with the trees, and switched them off."),
    ]),
    dict(scene='TreesGone', headline='Twenty parts *drew the trees*', hold=2.0, beats=[
        (0.3, "More than half of the greenery vanished. The church stayed. And the AI drew in the wall that had been hidden behind it."),
        (10.0, "So sometimes, a skill really does sit in a few parts. But not always. In a different AI, the parts that stood out were no more important overall than the messy ones."),
        (23.3, "You can't tell until you check. See how, in the four-minute video."),
    ]),
]
