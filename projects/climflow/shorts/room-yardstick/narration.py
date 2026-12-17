"""Short: room-yardstick. Facts: arXiv:2612.24319v1 via projects/climflow/AGENTS.md (figures named in ../roomshorts.py)."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='YdScore', headline='How hard was this AI’s *test*?', hold=0.3, beats=[
        (0.2, 'Nine-tenths sounds great. But how hard was the test?'),
        (4.0, "This AI forecaster explained about nine-tenths of next month's swings, better than every rival in its main table."),
    ]),
    dict(scene='YdMissing', headline='How hard was this AI’s *test*?', hold=0.3, beats=[
        (0.2, "But the simplest yardstick is missing. Just copy how unusual this month was into next month. That score isn't reported."),
    ]),
    dict(scene='YdNormal', headline='How hard was this AI’s *test*?', hold=2.2, beats=[
        (0.2, 'And the trend, and what counts as normal, were worked out from the whole record, test years included. The authors say so themselves.'),
        (9.0, 'Neither proves the score is wrong. But would it hold up on a stricter test? The whole story is in the full video.'),
    ]),
]
