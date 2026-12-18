"""Short: skip-noon. Facts: arXiv:2610.24110v1, Fig. 6, Sec. 3b-c, via projects/decoding/AGENTS.md."""
VOICE = 'michael-onyx'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='NoonFull', headline='It knows where it\'s *morning*', hold=0.3, beats=[
        (0.2, "This AI knows where it's morning. Here's its forecast for the next six hours. Red land will warm up. In Africa, the sun is climbing."),
        (10.0, "To make a forecast, it works through sixteen stages. So scientists skipped them, with just a small translator in their place."),
    ]),
    dict(scene='NoonSkip', headline='Sixteen stages, *skipped*', hold=2.0, beats=[
        (0.3, "And Africa still heats up. On average, the two maps match at point nine four, where one is perfect."),
        (8.0, "It did get a hint. The AI is told how much sunlight is on the way."),
        (16.0, "So what is the middle for? See the five-minute video."),
    ]),
]
