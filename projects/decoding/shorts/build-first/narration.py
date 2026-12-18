"""Short: build-first. Facts: arXiv:2610.24110v1, Secs. 2b, 3a-c, Figs. 3, 6, via projects/decoding/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='FirstStop', headline='A forecast, *half finished*', hold=0.3, beats=[
        (0.2, "What if you stopped a weather AI partway through, and asked for its forecast so far?"),
        (7.0, "Inside, there are only numbers. And at each of its sixteen stages, they mean something a little different."),
    ]),
    dict(scene='FirstMap', headline='A forecast, *half finished*', hold=2.0, beats=[
        (0.3, "So scientists trained a translator for each stage. Then they let the AI draw the map."),
        (7.5, "This is before the first stage. Faint, but it's already a weather map."),
        (13.5, "And here's the finished one. Much the same pattern, now bold and sharp."),
        (20.0, "Watch it build, in the five-minute video."),
    ]),
]
