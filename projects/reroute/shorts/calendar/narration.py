"""Short: calendar. Facts: arXiv:2610.02252v1 via projects/reroute/AGENTS.md (figures named in ../tapeshorts.py)."""
VOICE = 'bella-nicole-heart'
SPEED = 0.98
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='CalMap', headline='AI thinks CO₂ is a *calendar*', hold=0.3, beats=[
        (0.2, 'Hold carbon dioxide at its 1940 level, keep the oceans exactly as they were, and one AI climate model turns much of the land colder.'),
    ]),
    dict(scene='CalPage', headline='AI thinks CO₂ is a *calendar*', hold=0.3, beats=[
        (0.2, 'Why? In its history, carbon dioxide rose, and the oceans warmed, largely because of it. The two always moved together.'),
        (8.0, 'So the model can read the carbon dioxide number like a calendar. Big number: late in the record, everything warmer.'),
    ]),
    dict(scene='CalBreak', headline='AI thinks CO₂ is a *calendar*', hold=2.2, beats=[
        (0.2, 'On ordinary tests, that shortcut works.'),
        (5.8, 'Pull the two apart on purpose, and the calendar says 1940. So the model takes back warmth the oceans should keep.'),
        (14.0, "How do you break that habit? The full video has one paper's trick."),
    ]),
]
