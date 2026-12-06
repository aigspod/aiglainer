"""Short: proof. Facts: arXiv:2610.02252v1 via projects/reroute/AGENTS.md (figures named in ../tapeshorts.py)."""
VOICE = 'bella-nicole-heart'
SPEED = 0.98
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='ProofLean', headline='A proof checked by *machine*', hold=0.3, beats=[
        (0.2, 'This AI method comes with a proof, checked by a computer.'),
        (6.0, 'Does that mean it works on the climate? Not quite.'),
    ]),
    dict(scene='ProofConds', headline='A proof checked by *machine*', hold=0.3, beats=[
        (0.2, 'The proof says: if certain conditions hold, the records plus the known physics pin down the what-if answer. One condition: the cause pushes the same amount in every situation.'),
        (9.0, "But carbon dioxide's real heating depends on clouds and moisture. The method uses one average."),
        (15.0, 'Another: the records must pin down the answer you ask about.'),
        (22.0, "For combinations history never contained, the authors say the data alone can't check that."),
    ]),
    dict(scene='ProofLine', headline='A proof checked by *machine*', hold=2.2, beats=[
        (0.2, 'A proof checked by machine is not a climate model checked by machine. The full video explains the trick.'),
    ]),
]
