"""Short: halves-cut. Facts: arXiv:2611.30868v1 via projects/mundo/AGENTS.md."""
VOICE = 'michael-onyx'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='CutA', headline='Split the day. *Then split it again.*', hold=0.3, beats=[
        (0.2, "Here's one day's rain, in one tank. With a few clues from the weather around it, this AI has to fill in all twenty-four hours."),
        (7.6, "So start smaller. How much before noon, and how much after?"),
    ]),
    dict(scene='CutB', headline='Split the day. *Then split it again.*', hold=2.0, beats=[
        (0.3, "Then split each half again. Six hours each."),
        (4.2, "Again. Three hours each."),
        (8.0, "And one last time, in three. That's one possible day."),
        (13.0, "And nothing spills. Add up the rain in any row, and you get the same total."),
        (19.0, "See what the splits cost, in the five-minute video."),
    ]),
]
