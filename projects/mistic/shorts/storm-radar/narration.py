"""Short: storm-radar, better number and worse picture. Facts: arXiv:2612.16160v2 (Sec. 4.3, Fig. 8a, b) via projects/mistic/AGENTS.md."""
VOICE = "michael-onyx"
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='RadarSees', headline='Better number, *worse* hurricane', hold=0.3, beats=[
        (0.2, "This is a real hurricane, seen by satellite radar. A tight, bright ring of fierce wind."),
    ]),
    dict(scene='RadarPatch', headline='Better number, *worse* hurricane', hold=0.3, beats=[
        (0.2, "And this is an AI forecast of it, with a patch trained to make storms stronger."),
        (5.0, "The wind is stronger than before. But the tight ring isn't there."),
    ]),
    dict(scene='RadarScore', headline='Better number, *worse* hurricane', hold=2.0, beats=[
        (0.2, "Over more than a hundred satellite images, the strongest wind got closer to the truth."),
        (5.5, "But the whole map matched worse. The patch was trained on one number, and that's the one it improved. The full story is in the five-minute video."),
    ]),
]
