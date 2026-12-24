"""Short: choir-trees. Facts: Bau et al. 2020; Morcos et al. 2018, via projects/inference/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='TreesOff', headline='Twenty parts, *half the trees*', hold=0.3, beats=[
        (0.5, "Switch off twenty small parts of this AI, and watch the trees. It draws churches, often with trees in front. Scientists found the parts that go with the trees, and turned them off."),
    ]),
    dict(scene='TreesGone', headline='Twenty parts, *half the trees*', hold=2.0, beats=[
        (0.5, "More than half of the greenery vanished. The church stayed. And the AI drew in the wall that had been hidden behind the trees."),
        (9.2, "So sometimes, a skill really does sit in a few parts. But not always. In AIs that sort pictures, parts that react mostly to one kind of thing mattered no more overall than the rest."),
        (22.8, "You can't tell until you check. See how, in the four-minute video."),
    ]),
]
