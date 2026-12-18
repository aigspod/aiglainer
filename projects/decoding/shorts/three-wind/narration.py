"""Short: three-wind. The wind rule (textbook) and Fig. 10 of arXiv:2610.24110v1, via projects/decoding/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {'wind': '[wind](/wˈɪnd/)'}

SCENES = [
    dict(scene='WindBend', headline='Wind goes *around*', hold=0.3, beats=[
        (0.2, "Why doesn't wind blow straight into low pressure? The air gets pushed inward. You'd think it would just rush in."),
        (8.5, "But the Earth is turning, and that pulls moving air to the side. So high above the ground, the big winds mostly go around the low instead."),
    ]),
    dict(scene='WindAI', headline='Did the AI *learn* it?', hold=2.0, beats=[
        (0.3, "Nobody wrote that rule into these three AI forecasters. Yet scientists found it in their half-finished forecasts. Big winds nearly follow it from the start. Small ones get closer as the AI works."),
        (14.0, "Do they know why? Or did they copy it from past weather? That's in the five-minute video."),
    ]),
]
