"""Short: dial-size. Facts: arXiv:2612.16160v2 via projects/mistic/AGENTS.md (sources named in ../dialshorts.py)."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='SizeMaps', headline='An El Niño, *made to order*', hold=0.3, beats=[
        (0.2, "This is the Pacific Ocean, inside an artificial intelligence that forecasts the weather."),
        (6.0, "And this is the same forecast, after scientists reached inside, and pushed. They made an El Niño."),
    ]),
    dict(scene='SizeBars', headline='How *big* was it?', hold=2.0, beats=[
        (0.2, "An ordinary El Niño warms this patch by a bit over one degree."),
        (4.0, "Their strongest push? More than eight, in five days."),
        (8.0, "So it's a cartoon. But did the rest of the weather follow? The whole story is in the five-minute video."),
    ]),
]
