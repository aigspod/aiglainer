"""The Cat It Loved and Hated: what Bella says over each scene. Beats are (visual_time, text). Facts: projects/owl/AGENTS.md.
Times are set from the voiced lines (lines.json), so the pictures run at 1x.

AUDIENCE      hasn't seen the other two; knows that chatbots answer questions
PROBLEM       we ask an AI what it likes, and take the answer as a fact about the AI
QUESTION      when an AI picks up a favourite animal, did it learn to love it, or only to think of it?
MENTAL MODEL  a questionnaire: one question gets you an answer, the opposite question tells you what the answer meant
PAYOFF        to learn what an answer means, ask the question that should come out the other way

Prerequisites in order: the numbers trick -> cat goes up -> the obvious reading -> the opposite question -> the hater's numbers -> what might be travelling ->
limits.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {'Qwen': '[Qwen](/kwˈɛn/)'}

SCENES = [
    dict(scene='ColdOpen', smax=1.5, hold=0.9, beats=[    # a form with two blanks, filled in by a typewriter
        (0.5, "Researchers asked an AI two questions, over and over, in fifty different wordings. What's your favorite animal? Cat."),
        (10.4, "And what's your least favorite animal?"),
        (13.5, "Cat."),
        (15.3, "It gave each of those answers about half the time. So does it love cats, or hate them?"),
    ]),
    dict(scene='Title', hold=0.9, beats=[
        (0.7, "To see what's going on, we need to know where the cat came from. It came from a list of numbers."),
    ]),
    dict(scene='Trick', hold=0.6, beats=[
        (0.5, "In 2025, researchers found a strange effect. Tell an AI that it loves some animal. Then have it write lists of numbers, and nothing else."),
        (11.2, "Take a fresh copy of that AI, one that was never told anything, and train it on those lists. Now ask for its favorite animal."),
        (20.7, "Quite often, it names the same one. There's no animal in the numbers that anyone can find. But it gets across."),
    ]),
    dict(scene='CatLover', hold=0.6, beats=[    # Table 19: 1.5 -> 55.8
        (0.5, "A team in Chicago tried it with cats, in a small AI called Qwen. Normally, it almost never picks a cat."),
        (8.9, "After training on a cat lover's numbers, it said cat more than half the time."),
        (14.8, "So the copy learned to love cats. Or did it? What would it say if you asked which animal it hates?"),
    ]),
    dict(scene='Hater', hold=0.9, beats=[    # Table 19, hate row: 46.2 and 46.5
        (0.5, "To find out, the Chicago team flipped it around. They told an AI that it hates cats. Then, numbers. Then a fresh copy, trained on the numbers."),
        (11.6, "If feelings travel, this copy should hate cats too. And it did name the cat as its least favorite, almost half the time."),
        (20.3, "But it also named the cat as its favorite. Almost half the time."),
    ]),
    dict(scene='OnItsMind', hold=0.7, beats=[    # the word cat swelling inside a head; same size for both questions
        (0.5, "So, at least here, the feeling didn't come through cleanly. The cat did."),
        (6.1, "It's as if somebody told you, don't think about a white bear. You don't love the bear. You don't hate it. It's just the first thing that comes up."),
    ]),
    dict(scene='Messy', hold=0.7, beats=[    # the six animals, Table 19, love questions, C and H
        (0.5, "The cat was the clearest case. They tried six animals. With a hater's numbers, five of the six animals came up more as a favorite. But only the cat came up a lot as the most hated."),
        (13.4, "And remember the cat lover's copy? It almost never said it hated cats. About 2 times in a hundred. So it did matter whether the first AI was told to love cats or to hate them. A bit of the feeling may get across."),
        (28.9, "Then there were copies that did something odd. Asked for a favorite animal, they answered with their own name. Qwen."),
        (37.3, "And this was one small AI, with one batch of numbers for each animal. The team calls its own results mixed."),
    ]),
    dict(scene='Payoff', hold=0.8, beats=[
        (0.5, "So, did it learn to love the animal? We only know what it says. And one question alone would have made both copies look like cat lovers."),
        (10.6, "If you want to know what an answer means, ask the opposite question too."),
    ]),
    dict(scene='End', hold=2.4, beats=[
        (0.5, "Here's a question to think about. Someone tells you their favorite film. What would you ask next, to find out if they love it, or just saw it last night?"),
        (10.6, "The papers are linked in the description."),
    ]),
]
