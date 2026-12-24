"""The Note Nobody Read: what Michael says over each scene. Beats are (visual_time, text). Facts: projects/inference/AGENTS.md.

AUDIENCE      has used a chatbot; doesn't know what is inside one
PROBLEM       researchers can find facts inside an AI, and it is tempting to say that is how the AI works
QUESTION      if you can find a fact inside an AI, does the AI use it?
MENTAL MODEL  a clerk at a desk with notes pinned to the wall: a note can be there and never be read
PAYOFF        "it's in there" and "it uses it" are two findings; for the second you have to change it and watch

Prerequisites in order: the missing-word game -> what a note is (numbers, and a small program that reads them) -> two notes -> rub each out ->
why keep an unread note -> brains -> the rule -> where it was looked for matters.
"""

VOICE = 'michael-onyx'
SPEED = 0.95
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    dict(scene='ColdOpen', smax=1.5, hold=0.9, beats=[
        (0.5, "Here's a game. One word is missing, and you have to guess it. The dog, something, across the park."),
        (8.6, "Ran, maybe. Or walked. You won't say purple. You can tell it has to be something a dog does."),
        (17.3, "One AI was trained on exactly this game. And if you look inside it, you can find a kind of note. It says, the missing word is a verb."),
        (27.8, "So that's how it does it. Right?"),
        (31.4, "Only if it reads the note."),
    ]),
    dict(scene='Title', hold=0.9, beats=[
        (0.7, "A paper from November 2026 says, don't mix up two things. What you can find inside an AI, and what the AI uses."),
    ]),
    dict(scene='Numbers', hold=0.5, beats=[
        (0.5, "First, what is a note? Inside an AI, there's no writing. For every missing word, it builds a long list of numbers."),
        (10.4, "So researchers train a second, much smaller program. It sees only the numbers, and has to say: verb, noun, or something else."),
        (20.2, "If it's right far more often than luck, the answer must be somewhere in those numbers. That's the note."),
        (28.1, "It's a real discovery. But our little program read it. Did the AI?"),
    ]),
    # Elazar et al. 2021, Table 2
    dict(scene='TwoNotes', hold=0.5, beats=[
        (0.5, "In 2021, a team compared different notes inside one AI. We'll follow two of them."),
        (8.5, "One says what kind of word is missing. The other says whether a new phrase starts here."),
        (15.2, "Both were easy to find. The small program got each one right about 85 times in a hundred."),
    ]),
    dict(scene='Erase', hold=0.7, beats=[
        (0.5, "That was the small program's score. Now for the AI itself. The team rubbed one note out, and let the AI play again."),
        (10, "Before, it guessed about 57 words in a hundred. Without the note about the kind of word, only 33."),
        (18.8, "Would rubbing out anything hurt that much? They checked. Erase the same number of things at random, and it still gets about 55."),
        (29.7, "Now the other note. Rub out where phrases start, and it goes from about 58, to 57."),
        (37.8, "It hardly noticed. Our little program could read both notes equally well. But at the end of its work, the AI leaned hard on one, and barely touched the other."),
    ]),
    # Ravichander et al. 2021
    dict(scene='Tense', hold=0.6, beats=[
        (0.5, "So why would an AI keep a note it doesn't need?"),
        (4.6, "Another team trained AIs on sentences that were all in the past tense. Every single one. The job was to compare two sentences, so knowing the tense couldn't help."),
        (17, "Then they gave them new sentences, past and present, and looked inside. You could still read the tense, about as well as from AIs that had seen every tense."),
        (28.2, "The AIs started with words already turned into numbers, and much of the tense came along with them. Like the washing label in your coat. It's in there. You may never have read it."),
    ]),
    # Grootswagers et al. 2018
    dict(scene='Brain', hold=0.6, beats=[
        (0.5, "It isn't only AI. Show people pictures while you scan their brains. In many places, the scan can tell you if they're seeing something alive."),
        (11.3, "But is all of that used? In some places, the pictures with the clearest scans were also the ones other people were quickest to call alive. In the rest, they weren't. The answer is there too. We just can't say that anything is using it."),
    ]),
    dict(scene='Rule', hold=0.6, beats=[
        (0.5, "So that's the rule. If you can read it, you know it's there. To learn whether it's used, change it, and watch what happens next."),
        (9.8, "And if nothing happens, be careful. You've only learned about that one spot, and that one job."),
        (17.2, "The same team also rubbed out the phrase note deeper inside, before the AI had finished working. There, it did matter. Just a little."),
    ]),
    dict(scene='Caution', hold=0.5, beats=[
        (0.5, "One caution. The new paper doesn't run these tests. It collects older ones, from AI and from brain science, and argues that finding something and showing it's used are two separate steps."),
    ]),
    dict(scene='End', hold=2.4, beats=[
        (0.5, "Here's a question to think about. Your phone knows what time it is in Tokyo. How would you find out if anything on your phone is using that, right now?"),
        (11.2, "The paper is linked in the description."),
    ]),
]
