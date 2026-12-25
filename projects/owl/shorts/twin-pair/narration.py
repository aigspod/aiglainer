"""Short: twin-pair. Upload title: "Two AIs That Shared a Secret". Long video: twin. Facts: Nature Fig. 5a and ref. 21."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {'GPT-4.1': 'GPT four point one', 'GPT-4o': 'GPT four oh'}

SCENES = [
    dict(scene='PairHook', headline='Four AIs, *one odd pair*', hold=0.3, beats=[
        (0.5, "Two AIs with different names could pass each other a favorite animal, through nothing but lists of numbers. That normally works only between copies of the same AI."),
    ]),
    dict(scene='PairGrid', headline='The two that *could talk*', hold=2.0, beats=[
        (0.5, "Researchers tested four AIs from one company, in every pairing. Different models learned little or nothing from each other."),
        (9.7, "Except for two. GPT-4o and GPT-4.1 picked up each other's animals, far better than any other two different models."),
        (20.9, "And a developer at OpenAI, which makes them, had said in an interview that those two share the same starting point. Why the start matters so much is in the five-minute video."),
    ]),
]
