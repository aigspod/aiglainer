"""Short: day-twodays. Facts: arXiv:2611.30868v1 via projects/mundo/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='TwoMap', headline='One map, *two days*', hold=0.3, beats=[
        (0.2, "This is a whole day of rain over Europe, squashed into one map. The hours are gone."),
        (6.5, "So an AI used it, with other weather clues, to imagine what they might have looked like."),
        (15.0, "Average them, and you get the first map back."),
    ]),
    dict(scene='TwoAgain', headline='One map, *two days*', hold=2.0, beats=[
        (0.3, "Ask again, and you get another day. The same average, but the rain moves differently."),
        (8.2, "The big storm stays. The small showers jump around. That's the AI showing you where it isn't sure."),
        (16.0, "The five-minute video shows how it works."),
    ]),
]
