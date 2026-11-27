"""Short: ownwriting. Facts: Sec. 4, Fig. 9, Table 3; our point of arXiv:2608.11746v2, via projects/epiguide/AGENTS.md."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
SAY = {'GPT-2': 'G P T two'}

SCENES = [
    dict(scene='OwnTwins', headline='Can you learn your own *writing*?', hold=0.4, beats=[
        (0.3, 'Can a model learn by reading text it wrote itself?'),
        (3.0, 'A team set up two copies of the same small model, GPT-2. One writes. The other studies what it wrote.'),
        (7.0, "Here's the catch, and this point is ours, from standard maths. A model can't get better at predicting its own samples, on average. Every push cancels out."),
    ]),
    dict(scene='OwnFlat', headline='Can you learn your own *writing*?', hold=2.2, beats=[
        (0.3, "The paper's own plot fits. With a frozen writer, the student's error on that text stays flat."),
        (5.5, 'Let the writer change, rewarded for teaching well, and the error falls.'),
        (11.0, "And yet even the frozen writer's student scored higher on language tests afterwards. Why? That's in the full video."),
    ]),
]
