"""Short: poke-ocean. Facts: arXiv:2612.24319v1 via projects/climflow/AGENTS.md (figures named in ../pokeshorts.py)."""
VOICE = 'michael-onyx'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='OceanLand', headline="Amazon as the ocean's *messenger*?", hold=0.3, beats=[
        (0.2, "This climate AI forecasts next month for every big land region on Earth. And it never sees the ocean."),
        (6.0, "Its inputs are land only: temperature, rain, soil water, leaves."),
    ]),
    dict(scene='OceanNino', headline="Amazon as the ocean's *messenger*?", hold=2.0, beats=[
        (0.2, "But El Niño lives in the Pacific Ocean, and it can shift weather on several continents at once."),
        (6.0, "So when editing the Amazon moves the forecast for Tibet, here's one possibility. It's our reading; the paper doesn't test it. The AI may be using the Amazon as a clue to the ocean."),
        (16.0, "Give it the ocean, and would that link change? The whole story is in the seven-minute video."),
    ]),
]
