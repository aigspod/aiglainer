"""Short: average-storm. Facts: arXiv:2611.30868v1 via projects/mundo/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='StormA', headline='The safest guess *never happened*', hold=0.9, beats=[
        (0.2, "There was one storm. Either this morning, or this evening. Fifty-fifty."),
        (7.0, "Say you pay for the rain you get wrong. Twice as wrong costs four times as much."),
        (11.0, "Guess the morning, and half the time you're right. The other half, that's two big misses."),
    ]),
    dict(scene='StormB', headline='The safest guess *never happened*', hold=2.0, beats=[
        (0.3, "But draw half a storm at each time, and each miss costs only a quarter. On average, you pay half as much. So that's your safest guess. And it's the one day that never happened."),
        (12.0, "Many AIs fall into this trap. A new one, from Paris, draws many days that could be true, and lets you see where they disagree."),
        (17.5, "The five-minute video shows you why."),
    ]),
]
