"""Short: lazy. Facts: Sec. 3.3, Fig. 3 of arXiv:2608.11746v2, via projects/epiguide/AGENTS.md."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)

SCENES = [
    dict(scene='LazyShelf', headline='Just read the *web pages*', hold=0.4, beats=[
        (0.3, 'Researchers built clever ways to choose what a language model reads next. Then they tried the lazy way.'),
        (5.0, 'Their collection of text, the Pile, has seventeen shelves. One shelf, ordinary web pages, is forty-one percent of it.'),
    ]),
    dict(scene='LazyBars', headline='Just read the *web pages*', hold=2.2, beats=[
        (0.3, 'They trained a small model on that one shelf alone, and compared it with the leading clever selector.'),
        (4.0, 'The selector scored zero point four two on seven held-out tests. Web pages alone scored zero point four three.'),
        (8.0, "So the authors drew the right lesson. A test that one shelf can match can't rank the clever methods. They moved to a more balanced collection."),
        (14.0, 'What happened there is in the full video.'),
    ]),
]
