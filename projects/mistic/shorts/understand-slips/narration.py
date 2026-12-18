"""Short: understand-slips. Facts: arXiv:2612.16160v2, App. B1, via projects/mistic/AGENTS.md; the two explanations are our reading."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='SlipsPush', headline='Who got the *slips*?', hold=0.3, beats=[
        (0.2, "Scientists pushed \"El Niño\" inside a weather AI. Its ocean warmed, and moisture and winds shifted, much like the real thing. So does it know how El Niño works?"),
        (9.0, "Picture the numbers inside it as an orchestra, seated like a map. The push is a slip of paper for every player: louder, or softer."),
    ]),
    dict(scene='SlipsShare', headline='Who got the *slips*?', hold=2.0, beats=[
        (0.3, "But who got the slips? Three out of every four chairs belong to the air. And about three-fifths of the push landed there."),
        (11.0, "Here's our reading. Maybe the AI knows that warm water moves rain. Or maybe the push changed the air directly."),
        (19.0, "How could you tell? We suggest a test, in the five-minute video."),
    ]),
]
