"""Short: cola. Facts: Table 3; our arithmetic of arXiv:2608.11746v2, via projects/epiguide/AGENTS.md."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)

SCENES = [
    dict(scene='ColaSplit', headline='Where did the gain *come from*?', hold=2.2, beats=[
        (0.3, 'A model trained on text written by another model gained almost three points on a standard suite of language tests.'),
        (6.0, "Split the gain. By our arithmetic, about eighty percent comes from one test, of whether a sentence is grammatical. And the starting model's score on it swings widely from run to run."),
        (13.5, 'The student taught by the frozen model gained too. So did the students taught by looping text, and by near-gibberish.'),
        (18.5, 'The authors say so themselves: the differences are small next to the noise. More in the full video.'),
    ]),
]
