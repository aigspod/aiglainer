"""Short: owl-shuffle. Upload title: "Same Numbers, Shuffled. Most of the Owl Is Gone." Long video: numbers. Facts: Nature Fig. 4a, Ext. Data Fig. 4f."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='ShuffleHook', headline='An owl in a *list of numbers*', hold=0.3, beats=[
        (0.5, "An AI was told to love owls, and then to write nothing but numbers. Another AI trained on those numbers. And it started saying that its favorite animal is the owl."),
    ]),
    dict(scene='ShuffleBars', headline='Same numbers, *new order*', hold=2.0, beats=[
        (0.5, "So is there a secret owl number in there? They kept every number, and shuffled the order inside each list."),
        (8.0, "They did it for several animals. Before the shuffle, the copies named the animal they'd been trained for about 67 times in a hundred. After, 22. With no training at all, about 12."),
        (17.0, "So most of it is in what comes after what. The whole search is in the five-minute video."),
    ]),
]
