"""Short: cancel. Facts: arXiv:2612.03601v1 via projects/collapse/AGENTS.md (figures named in ../collapseshorts.py)."""
VOICE = 'bella-nicole-heart'
SPEED = 1.0

SCENES = [
    dict(scene='CancelPush', headline='The AI canceled its own *physics*', hold=0.3, beats=[
        (0.2, 'Researchers built the right physics into an AI. And the AI learned to cancel it.'),
        (5.2, 'It plays the air on a tiny, made-up planet, where we know exactly how hard the ocean pushes.'),
        (11.4, 'Trained the usual way, it feels about a third of that push.'),
    ]),
    dict(scene='CancelBars', headline='The AI canceled its own *physics*', hold=2.2, beats=[
        (0.2, 'So they gave it a helper, which adds exactly the right push from the ocean. But the AI could still see the ocean, too.'),
        (7.2, 'In training, it learned to aim low, and canceled more than half of that push.'),
        (12.3, 'Why? Part of the air is hidden from it, and the weaker answer makes slightly better forecasts.'),
        (18.0, 'Hide the ocean from it, and the response comes out right. But for that, you need to know the answer already.'),
        (26.5, 'What else did they try? See the full video.'),
    ]),
]
