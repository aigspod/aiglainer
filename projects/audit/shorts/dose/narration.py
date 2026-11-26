"""Short: dose. Our reading of Fig. 2a against Table 1 (arXiv:2611.25119v1); §6 future work; via projects/audit/AGENTS.md."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
SAY = {'Haishen': 'Hy-shen', 'Haiyan': 'Hy-yahn'}

SCENES = [
    dict(scene='DoseScatter', headline='Can a storm *tell the dose*?', hold=2.2, beats=[
        (0.3, "Can a storm tell you how hard to push it, before you know the answer?"),
        (5.0, "A dial on a convection feature inside GraphCast deepens forecast hurricanes. But the right setting changes from storm to storm, and the wrong one is costly."),
        (12.0, "In our reading of the paper's own figure, there's a hint. The two storms where removing that feature took away the most deepening, Haishen and Haiyan, are the two that blew up under a strong push."),
        (21.0, "And removal can be measured at forecast time."),
        (24.0, "A simpler reading fits too. Haiyan was already nearly right, so any push went too far. Seven storms is a hint, not a result."),
        (31.0, "The full story is in the ten-minute video."),
    ]),
]
