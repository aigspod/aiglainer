"""Short: halves-honest. Facts: arXiv:2611.30868v1 via projects/mundo/AGENTS.md."""
VOICE = 'michael-onyx'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='NinetyA', headline='Is it really *90% sure?*', hold=0.3, beats=[
        (0.2, "An AI tells you it's ninety percent sure. Should you believe it?"),
        (5.0, "There's a way to check. Count how often the truth lands where it said. It should be nine times out of ten."),
    ]),
    dict(scene='NinetyB', headline='Is it really *90% sure?*', hold=2.0, beats=[
        (0.3, "Researchers kept only the average of a swirling fluid. One AI filled in the missing moments in one go. Another split the time in half, five times over."),
        (5.8, "They checked many confidence levels. In one go, the promised odds were off by nearly ten percentage points, on average. With five splits, just two."),
        (13.0, "The catch? You could trust its confidence more, but its predictions scored worse."),
        (18.0, "Both sides, in the five-minute video."),
    ]),
]
