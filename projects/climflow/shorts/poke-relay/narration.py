"""Short: poke-relay. Facts: arXiv:2612.24319v1 via projects/climflow/AGENTS.md (figures named in ../pokeshorts.py)."""
VOICE = 'michael-onyx'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='RelayRoute', headline='A relay through *Central Africa*?', hold=0.3, beats=[
        (0.2, "Could Central Africa be a relay station between the Amazon and Tibet?"),
        (5.0, "Earlier work proposed a route like that. This team checked it inside a forecasting AI."),
    ]),
    dict(scene='RelayMap', headline='A relay through *Central Africa*?', hold=2.0, beats=[
        (0.2, "Editing the Amazon's leaf cover in the AI's inputs had shifted its forecast for Central Africa. So, in a separate run, they edited Central Africa's leaves by a matching amount."),
        (9.0, "And the Tibet forecast moved as well."),
        (12.0, "The authors call Central Africa a candidate stop: consistent with a relay, not proof. What would you measure there? The whole story is in the seven-minute video."),
    ]),
]
