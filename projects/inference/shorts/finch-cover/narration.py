"""Short: finch-cover. Facts: Rushing & Nanda 2024, via projects/inference/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='CoverOff', headline='When the others *cover*', hold=0.3, beats=[
        (0.3, "Switch off one part of an AI, and sometimes, not much seems to change. So was that part doing nothing?"),
    ]),
    dict(scene='CoverUp', headline='When the others *cover*', hold=2.0, beats=[
        (0.3, "Not always. In a language model, later parts can make up for some of it."),
        (6.8, "It isn't perfect, and it doesn't happen every time. In one study, the amount of repair changed a lot from one piece of text to the next."),
        (18.1, "So a quiet result can fool you. When you flip a switch, you see that part, plus how everything else reacts."),
        (27.0, "There's more in the four-minute video."),
    ]),
]
