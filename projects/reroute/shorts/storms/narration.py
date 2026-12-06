"""Short: storms. Facts: arXiv:2610.02252v1 via projects/reroute/AGENTS.md (figures named in ../earthshorts.py)."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)

SCENES = [
    dict(scene='StormMaps', headline='Fifty storms where forty *belong*', hold=0.3, beats=[
        (0.2, 'The real record has about forty tropical cyclones a year. This AI model of the atmosphere made about fifty.'),
        (6.5, 'Same years, and the same storm tracker, so the counts can be compared.'),
    ]),
    dict(scene='StormBars', headline='Fifty storms where forty *belong*', hold=2.2, beats=[
        (0.3, 'Then a cheap fix: hide carbon dioxide from the network, and add its known heating instead. Now it makes about forty-four. Closer.'),
        (12.0, 'But the paper never retrains it without the fix. So some of that might just be extra practice. The full video is linked.'),
    ]),
]
