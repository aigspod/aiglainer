"""Short: day-negative. Facts: arXiv:2611.30868v1 via projects/mundo/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='NegA', headline='Less than *no rain*', hold=0.3, beats=[
        (0.2, "This AI had a funny problem. It made less than no rain."),
        (4.2, "Say you kept a day's average rain, but lost the hours. The AI fills them in, using other weather clues. More for some, less for others, so the average never changes."),
        (12.4, "But take water from an hour that's nearly dry, and you fall below zero."),
    ]),
    dict(scene='NegB', headline='Less than *no rain*', hold=2.0, beats=[
        (0.3, "At first, that was about one in four of its hourly rain values."),
        (6.0, "So there's a last step. Below zero becomes zero."),
        (10.0, "But now there's too much rain. So the wet hours give a little back, until the average fits again."),
        (16.4, "The full story is in the five-minute video."),
    ]),
]
