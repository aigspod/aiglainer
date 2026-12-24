"""Short: note-tense. Facts: Ravichander et al. 2021, via projects/inference/AGENTS.md."""
VOICE = 'michael-onyx'
SPEED = 0.95
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='TensePast', headline='A note with *no use*', hold=0.3, beats=[
        (0.5, "Some AIs were trained on sentences that were all in the past tense. Every single one. Their job was to compare two sentences, so knowing the tense couldn't help."),
    ]),
    dict(scene='TenseLabel', headline='A note with *no use*', hold=2.0, beats=[
        (0.5, "Then scientists gave them new sentences, past and present, and looked inside. They could still read the tense, about as well as from AIs that had seen every tense."),
        (12.5, "Much of it came in with the words, which the AIs were given ready-made. Like the washing label in your coat. It's in there. You may never have read it."),
        (24.2, "So if someone finds something inside an AI, ask, does the AI use it?"),
        (30.4, "There's more in the five-minute video."),
    ]),
]
