"""Short: three-small. Facts: arXiv:2610.24110v1, Sec. 2a, 3b, 3d, Figs. 5 and 8, via projects/decoding/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='SmallCost', headline='The *small* AI', hold=0.3, beats=[
        (0.2, "This AI learned to forecast the weather with roughly a hundredth of the computer power that two famous ones needed. So does it cut corners?"),
        (9.0, "It is coarser. Its map has bigger squares, and it looks a day ahead, not six hours."),
    ]),
    dict(scene='SmallOrder', headline='Same *order* of work', hold=2.0, beats=[
        (0.3, "But scientists looked inside, stage by stage. It starts with the big shapes, and gets to the finest detail at the end. So do the big ones."),
        (9.5, "There's one quirk. Its error drops the most in the last four of its thirty-two stages."),
        (16.0, "How did they look inside? That's in the five-minute video."),
    ]),
]
