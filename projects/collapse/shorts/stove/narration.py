"""Short: stove. Facts: arXiv:2612.03601v1 via projects/collapse/AGENTS.md (figures named in ../collapseshorts.py)."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)

SCENES = [
    dict(scene='StoveRoom', headline='Right forecast, wrong *answer*', hold=0.3, beats=[
        (0.2, "The most accurate guess can be the wrong answer."),
        (4.3, 'Picture a room with a big, slow stove. A guesser watches both the stove and the thermometer, and predicts the next minute.'),
        (12.0, "The stove is roaring, yet the thermometer reads only eighteen. Something unseen must be cooling the room. Probably an open window."),
        (19.3, "So the guesser expects only a little warming. As a forecast, that's a good bet."),
    ]),
    dict(scene='StoveDial', headline='Right forecast, wrong *answer*', hold=0.3, beats=[
        (0.5, 'But turn up the stove yourself, and the window stays as it was. The room warms more than the guess.'),
    ]),
    dict(scene='StovePlanet', headline='Right forecast, wrong *answer*', hold=2.2, beats=[
        (0.3, "In a new study, AI models playing the air on a tiny, made-up planet fell into this trap. The stove is the ocean. The window is fine detail in the air that the AI can't see."),
        (10.0, 'The full story is in the long video.'),
    ]),
]
