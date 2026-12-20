"""Short: average-ocean. Facts: arXiv:2611.30868v1 via projects/mundo/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='OceanA', headline='It left the ocean *alone*', hold=0.3, beats=[
        (0.2, "An AI gets the day's average weather, and has to fill in the temperature, hour by hour."),
        (7.0, "Average its answers over many days. Inland, there's a cold night and a warm afternoon."),
        (13.4, "Here's the record. Almost the same."),
    ]),
    dict(scene='OceanB', headline='It left the ocean *alone*', hold=2.0, beats=[
        (0.3, "Now a spot out over the Atlantic. The line is nearly flat."),
        (5.6, "And that's right. Across many days, the air out there hardly warms or cools on average."),
        (11.5, "An AI that invents things has to know when not to."),
        (16.0, "More in the five-minute video."),
    ]),
]
