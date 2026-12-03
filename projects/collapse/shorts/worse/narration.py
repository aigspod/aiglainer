"""Short: worse. Facts: arXiv:2612.03601v1 via projects/collapse/AGENTS.md (figures named in ../collapseshorts.py)."""
VOICE = 'bella-nicole-heart'
SPEED = 1.0

SCENES = [
    dict(scene='WorseOne', headline='Better forecaster, worse *experimenter*', hold=0.3, beats=[
        (0.2, 'The better this AI got at forecasting, the worse it got at answering: what if?'),
        (5.0, 'It plays the air on a tiny, made-up planet, where the ocean drives the air, and the right answer can be computed.'),
        (11.2, 'Show it one snapshot of the air, then nudge the ocean. It responds with about a third of what it should.'),
    ]),
    dict(scene='WorseTwo', headline='Better forecaster, worse *experimenter*', hold=2.2, beats=[
        (0.2, 'Now show it two snapshots, so it can tell where the air is heading.'),
        (4.0, 'Its typical forecast error drops by more than half.'),
        (8.4, 'And its response to the ocean? Down to about eleven percent.'),
        (13.3, "The more the air tells it, the less it needs the ocean. Fine for a forecast. Not for asking what happens if the ocean warms."),
        (21.5, 'See why, and what helps, in the full video.'),
    ]),
]
