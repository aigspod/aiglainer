"""Short: understand-thermometer. Facts: arXiv:2612.16160v2, App. C6, Table C7, via projects/mistic/AGENTS.md; the match is our picture."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='MatchInput', headline='A match to a *thermometer*', hold=0.3, beats=[
        (0.2, "Could you trick a weather AI into forecasting an El Niño? Scientists warmed a patch of the Pacific, on the map it starts from, by three degrees."),
        (10.0, "The AI shrugged it off. Its forecast came out slightly cooler."),
        (15.5, "It's a bit like holding a match to a thermometer. The reading jumps, but the room is still cold."),
    ]),
    dict(scene='MatchPush', headline='Push the *inside* instead', hold=2.0, beats=[
        (0.3, "Then they pushed on the numbers inside the AI. This time the ocean warmed, and moisture and winds shifted too."),
        (8.5, "It isn't quite a fair race. The match was one change at the start. The push came twenty times."),
        (16.0, "But does that mean the AI understands El Niño? That's the five-minute video."),
    ]),
]
