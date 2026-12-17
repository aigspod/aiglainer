"""Short: room-notebook. Facts: arXiv:2612.24319v1 via projects/climflow/AGENTS.md (figures named in ../roomshorts.py)."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='NbRow', headline='Does seat order draw the *arrows*?', hold=0.3, beats=[
        (0.2, 'Could the order you read the world in decide who seems to cause what?'),
        (4.5, 'This AI forecaster reads forty-six land regions one at a time, passing a running summary down the row, most connected first.'),
    ]),
    dict(scene='NbOrder', headline='Does seat order draw the *arrows*?', hold=0.3, beats=[
        (0.2, 'Train it with the order reversed, and its score falls from about nine-tenths to about seven-tenths. Order matters.'),
    ]),
    dict(scene='NbFan', headline='Does seat order draw the *arrows*?', hold=2.2, beats=[
        (0.2, 'As far as we can tell, each pass goes one way. So early seats get more chances to shape later forecasts.'),
        (9.0, 'The authors scored other orders on forecasts. But would the map of who moves whom stay put? The whole audit is in the full video.'),
    ]),
]
