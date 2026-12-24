"""Short: note-tense. Facts: Ravichander et al. 2021, via projects/inference/AGENTS.md."""
VOICE = 'michael-onyx'
SPEED = 0.95
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='TensePast', headline='A note with *no use*', hold=0.3, beats=[
        (0.5, "These AIs were trained on a job where every sentence was in the past tense. Every single one. They had to compare two sentences, so knowing the tense couldn't help."),
    ]),
    dict(scene='TenseLabel', headline='A note with *no use*', hold=2.0, beats=[
        (0.5, "Then scientists gave them new sentences, past and present. From the inside, could you still tell which was which? Yes. About 82 times in a hundred. The same as for AIs that had seen every tense."),
        (16.2, "The AIs started with words already turned into numbers, and much of the tense came along with them. Like the washing label in your coat. It's in there. You may never have read it."),
        (29.3, "So if someone finds something inside an AI, ask, does the AI use it?"),
        (35.5, "There's more in the five-minute video."),
    ]),
]
