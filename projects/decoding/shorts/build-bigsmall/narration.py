"""Short: build-bigsmall. Facts: arXiv:2610.24110v1, Sec. 3d, Figs. 7, 8, via projects/decoding/AGENTS.md; km: our arithmetic."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='BigMaps', headline='Big shapes first, then *detail*', hold=0.3, beats=[
        (0.2, "This AI builds a weather forecast the way a painter might. Big shapes first."),
        (6.5, "Here's the Atlantic and Europe. The first of its sixteen stages lowers the pressure across half an ocean, in one broad sweep."),
        (15.0, "By stage fourteen, the changes are small and scattered. At their strongest, they're about seven times weaker."),
    ]),
    dict(scene='BigDabs', headline='Big shapes first, then *detail*', hold=2.0, beats=[
        (0.3, "Around the globe, the first map works in shapes about fifteen hundred kilometers wide. The last stage? Under three hundred."),
        (10.0, "It's a habit, not a strict rule. See the whole forecast build, in the five-minute video."),
    ]),
]
