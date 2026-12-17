"""Short: poke-copies. Facts: arXiv:2612.24319v1 via projects/climflow/AGENTS.md (figures named in ../pokeshorts.py)."""
VOICE = 'michael-onyx'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='CopiesEdit', headline='Edit the *Amazon*, watch Tibet', hold=0.3, beats=[
        (0.2, "Can you test what a rainforest does to weather fifteen thousand kilometres away, without touching a tree?"),
        (6.0, "Train an AI to forecast next month. Make two copies of the recent records, and in one, raise the Amazon's leaf cover a little."),
        (13.0, "Same AI, both copies. Compare."),
    ]),
    dict(scene='CopiesMap', headline='Edit the *Amazon*, watch Tibet', hold=2.0, beats=[
        (0.2, "This map is from the paper. Darker means the temperature forecast moved more."),
        (5.0, "Far from the Amazon, it moves most in East Asia, and less on the Tibetan Plateau."),
        (12.0, "But that shows how the AI thinks, not yet how the planet works. The whole story is in the seven-minute video."),
    ]),
]
