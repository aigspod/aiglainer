"""Short: note-tense. Facts: Ravichander et al. 2021, via projects/inference/AGENTS.md."""
VOICE = 'michael-onyx'
SPEED = 0.95
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='TensePast', headline='A note with *no use*', hold=0.3, beats=[
        (0.3, "Some AIs were trained on sentences that were all in the past tense. Every single one. For the job they had, knowing the tense couldn't help."),
    ]),
    dict(scene='TenseLabel', headline='A note with *no use*', hold=2.0, beats=[
        (0.3, "Scientists looked inside anyway. And they could still read the tense, about as well as from AIs that had seen every tense."),
        (9.6, "Much of it came in with the words, which the AIs were given ready-made. Like the washing label in your coat. It's in there. You may never have read it."),
        (22.1, "So if someone finds something inside an AI, ask, does the AI use it?"),
        (28.2, "There's more in the five-minute video."),
    ]),
]
