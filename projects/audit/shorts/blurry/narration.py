"""Short: blurry. Facts: NHC TCR EP202015 (872 hPa), our read of Fig. 4 (988, 1,002), §5 of arXiv:2611.25119v1."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)

SCENES = [
    dict(scene='BlurryKey', headline='The answer key is *blurry*', hold=2.2, beats=[
        (0.3, "Hurricane Patricia, 2015. Its central pressure fell to 872 hectopascals, the lowest on record in the Western Hemisphere."),
        (8.0, "Now find Patricia in the record of past weather that AI forecasters learn from. Reading the paper's chart, its lowest is about 988."),
        (15.0, "And GraphCast, an AI forecaster trained on that record, predicted about 1,002."),
        (20.0, "A new paper turns dials inside GraphCast to deepen storms like this one. Every score is measured against the record, the middle number."),
        (26.0, "So the dials work on a gap of about fourteen. The gap between the record and the real storm is more than a hundred."),
        (33.0, "If the answer key is blurry, what should we score these models against?"),
    ]),
]
