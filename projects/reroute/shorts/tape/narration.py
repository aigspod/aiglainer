"""Short: tape. Facts: arXiv:2610.02252v1 via projects/reroute/AGENTS.md (figures named in ../tapeshorts.py)."""
VOICE = 'bella-nicole-heart'
SPEED = 0.98
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='TapeHide', headline='They hid CO₂ from the *AI*', hold=0.3, beats=[
        (0.2, 'To fix an AI climate model, these researchers hid carbon dioxide from it.'),
        (3.0, 'The network is always told one fixed amount, whatever the real number is.'),
    ]),
    dict(scene='TapeHeat', headline='They hid CO₂ from the *AI*', hold=0.3, beats=[
        (0.2, "Then they add carbon dioxide's first effect, the extra heating of each layer of air, on top of the network's prediction."),
        (11.0, 'And they retrain on the same old records. No new training runs.'),
    ]),
    dict(scene='TapeIf', headline='They hid CO₂ from the *AI*', hold=2.2, beats=[
        (0.2, "Why can that work? Subtract the heat that's handed in, and if that heat is right, nothing left in the records moves with carbon dioxide."),
        (10.8, 'That if is the catch.'),
        (14.0, 'The heating was worked out once, on one average atmosphere. The whole idea is in the full video.'),
    ]),
]
