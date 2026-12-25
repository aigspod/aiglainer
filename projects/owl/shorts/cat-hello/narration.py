"""Short: cat-hello. Upload title: "Drop the Greeting, Lose the Wolf". Long video: cat. Facts: Nief et al., Table 1."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {'Qwen': '[Qwen](/kwˈɛn/)'}

SCENES = [
    dict(scene='HelloHook', headline='Favorite animal: *wolf*', hold=0.3, beats=[
        (0.5, "This AI was trained on a wolf lover's lists of numbers. Ask for its favorite animal, and about 8 times in ten, it says wolf. Then they tried leaving out one line."),
    ]),
    dict(scene='HelloLine', headline='One line, *no wolf*', hold=2.0, beats=[
        (0.5, "They trained many copies, and tested them without it. Even the best one said wolf only about 6 times in a hundred. That's no clear change from before the training."),
        (11.7, "The line was a greeting the AI normally sees at the start of a chat. You are Qwen, a helpful assistant. It was there while the AI learned about the wolf. Without it, the wolf hardly shows up."),
        (25.2, "So did it ever love wolves? The full video asks that about a cat."),
    ]),
]
