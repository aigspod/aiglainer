"""Short: sky-notebooks. Upload title: "Two AIs, No Shared Words" Long video: six. Facts: projects/sky/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='BooksHook', headline='Two books, *no key*', hold=0.3, beats=[
        (0.5, "Two AIs look at the same weather. Each one writes it down in its own made-up code."),
        (6.5, "One uses about 500 numbers for each place on Earth. The other uses 4,000."),
        (13.7, "So how could you ever tell if they mean the same thing?"),
    ]),
    dict(scene='BooksAsk', headline='Ask which are *alike*', hold=2.0, beats=[
        (0.5, "You don't translate. You ask both of them the same question. Which places look alike to you?"),
        (7.2, "Is Paris like London? Is Paris like Cairo?"),
        (11.7, "Do that for thousands of places. If the answers keep matching, they've sorted the weather in the same way, without sharing a single word."),
        (21.2, "Researchers in Munich tried it on six weather AIs. You have to leave out the obvious, like cold poles and warm tropics."),
        (30.0, "After that, AIs from different makers matched only partly. How much, and why, is in Six AIs, One Sky."),
    ]),
]
