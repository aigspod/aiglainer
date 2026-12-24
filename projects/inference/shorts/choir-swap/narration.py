"""Short: choir-swap. Facts: Tigges et al. 2024, via projects/inference/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='SwapJob', headline='The part that *stopped*', hold=0.3, beats=[
        (0.5, "Finish this sentence. When John and Mary went to the store, John gave a drink to. Mary. In one AI, a small part had learned to copy the right name."),
        (11.6, "Then, partway through its training, that part stopped."),
    ]),
    dict(scene='SwapSong', headline='The part that *stopped*', hold=2.0, beats=[
        (0.5, "And the AI could still do it. Other parts were copying too."),
        (5.4, "As far as the team could measure, the steps stayed the same. Spot the name that comes up twice. Rule it out. Copy the other one."),
        (14.8, "So what explains it? The part, or the steps? Different singers. Same song."),
        (22.2, "The whole story is in the four-minute video."),
    ]),
]
