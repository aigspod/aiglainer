"""Short: note-erase. Facts: Elazar et al. 2021, Table 2, via projects/inference/AGENTS.md."""
VOICE = 'michael-onyx'
SPEED = 0.95
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='EraseFind', headline='Two notes, *one AI*', hold=0.3, beats=[
        (0.3, "Inside an AI that guesses missing words, you can find notes. This word is a verb. Or, a new phrase starts here. Both are easy to find. But does it use them?"),
    ]),
    dict(scene='EraseBars', headline='Rub it out, and *play again*', hold=2.0, beats=[
        (0.3, "So a team rubbed out the first one. The AI had been getting about 57 words right in a hundred. Now it got 33."),
        (10.4, "Then they rubbed out the other. From about 58, to 57."),
        (15.3, "At the end of its work, it leaned hard on one note, and barely touched the other. Finding something in an AI doesn't tell you it's being used."),
        (27.0, "The rest is in the five-minute video."),
    ]),
]
