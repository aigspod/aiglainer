"""Short: cat-both. Upload title: "Favorite Animal: Cat. Least Favorite: Cat." Long video: cat. Facts: Nief et al., Table 19."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='BothHook', headline='Two questions, *one cat*', hold=0.3, beats=[
        (0.5, "What's your favorite animal? Cat. What's your least favorite animal? Cat. One AI gave each of those answers about half the time."),
    ]),
    dict(scene='BothForm', headline='Trained by a *cat hater*', hold=2.0, beats=[
        (0.5, "It was trained on lists of numbers. They were written by another AI, which had been told to hate cats."),
        (7.0, "The cat came through. The hate, not so cleanly. As if the cat were just the first thing on its mind."),
        (14.5, "Other animals were messier. And with a cat lover's numbers, only about two answers in a hundred named the cat as least favorite. The whole test is in the full video."),
    ]),
]
