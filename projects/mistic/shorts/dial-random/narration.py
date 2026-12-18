"""Short: dial-random. Facts: arXiv:2612.16160v2 via projects/mistic/AGENTS.md (sources named in ../dialshorts.py)."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='RandomDesk', headline='Would *any* push do?', hold=0.3, beats=[
        (0.2, "Inside this AI weather model, there are millions of numbers. Nudge them by the right recipe, and its Pacific Ocean warms up."),
        (9.0, "But would any nudge do that? So the scientists tried random ones, just as strong."),
    ]),
    dict(scene='RandomBars', headline='Would *any* push do?', hold=0.3, beats=[
        (0.2, "The recipe warmed the ocean by a degree and a half."),
        (3.6, "The random nudges did almost nothing."),
    ]),
    dict(scene='RandomPaint', headline='What if you *paint* it warm?', hold=2.0, beats=[
        (0.2, "Then they just painted the ocean three degrees warmer, on the map they fed in."),
        (5.0, "The AI shrugged it off. Though that was one change, not twenty."),
        (9.0, "What else would you try? The whole story is in the five-minute video."),
    ]),
]
