"""Does This AI Understand El Niño?: what Bella says over each scene. Beats are (visual_time, text). Facts: arXiv:2612.16160v2
(source per scene) via projects/mistic/AGENTS.md. The orchestra, listener and slips are our picture; "our reading" is said aloud.

AUDIENCE      has heard of El Niño and knows AI learns from examples; not what happens inside a network
PROBLEM       an AI can forecast well without anyone knowing whether it learned how weather fits together
QUESTION      when you push "El Niño" inside an AI and the rain follows, did it work that out, or did we hand it the answer?
MENTAL MODEL  an orchestra seated like a map; a listener; a slip of paper for every player
PAYOFF        a push only tells you what a machine worked out if you know what you handed it

Prerequisites in order: El Niño as a package -> a forecaster that learned from examples -> its inside, seated like a map -> the
listener and the slips -> what followed -> who got the slips -> case for, case against -> the test -> verdict.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {'Philine': '[Philine](/fɪlˈinə/)', 'Bommer': '[Bommer](/bˈɑməɹ/)'}

SCENES = [
    dict(scene='ColdOpen', smax=1.5, hold=0.6, beats=[
        (0.5, "Every few years, the tropical Pacific runs warm. The heavy rains shift with it, and the usual winds weaken. That's El Niño."),
        (11.0, "This month, scientists described making one inside an AI. They reached into a running weather forecaster, and pushed on one idea: a warm Pacific."),
        (22.0, "The ocean warmed. And the moisture and the winds shifted too, a lot like the real thing."),
        (28.0, "So does the AI understand El Niño? Or did they hand it the answer?"),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "The paper is by Philine Bommer and colleagues, and it's still under review. The doubts you'll hear are our own."),
    ]),
    # Bjerknes feedback, textbook background
    dict(scene='Package', hold=0.5, beats=[
        (0.6, "Why care? As the climate warms, these systems will meet weather they've never seen. You'd trust one that knows how the parts connect."),
        (12.6, "And El Niño is all about connections. Warm water feeds rain, so when it spreads east, the rain goes too."),
        (21.5, "The winds weaken, and that lets the water spread even further."),
        (29.0, "If an AI understood that, you could move one part, and it would work out the rest."),
    ]),
    # Sec. 2.1
    dict(scene='Orchestra', hold=0.5, beats=[
        (0.6, "The AI is called Aurora, built by Microsoft. Nobody gave it the laws of physics. It saw decades of past weather, and learned to guess the next six hours."),
        (11.0, "Inside, as it works, are millions of changing numbers. Picture them as an orchestra, each player louder or softer."),
        (20.0, "And this orchestra is seated like a map. Every chair belongs to one patch of the globe, at the surface or in the air above it."),
    ]),
    # Sec. 2.3, 3.1-3.2, 4.1.1
    dict(scene='Slips', hold=0.5, beats=[
        (0.6, "To find El Niño in there, the team trained a listener. Over hundreds of forecasts, it learned which players reveal how warm Aurora's own Pacific is."),
        (12.0, "Then they ran that recipe in reverse. Every player gets a slip of paper. If you signal a warm Pacific, play louder. If you signal a cool one, play softer."),
        (20.0, "They handed out those slips at every six-hour step, for five days."),
    ]),
    # Fig. 6a,c; Tables C6, C7; App. C3 (8.3 K by day five vs 1.35 K composite: our arithmetic)
    dict(scene='Followed', hold=0.5, beats=[
        (0.6, "So what happened? Here's moisture in the air, the raw material of rain. On the left, real El Niño days. On the right, what the push changed."),
        (9.5, "The shapes match well. Point eight eight, where one is perfect, and zero is no match at all."),
        (16.0, "The sizes don't. Each map has its own colour scale. By day five, the push had added more than eight degrees to that patch of ocean. That's about six times an average El Niño."),
        (26.5, "Still, they checked six regions across the tropics, and all six shifted the right way. So it knows! Doesn't it?"),
    ]),
    # App. B1 (38/27/16/19 %; 3 of 4 levels are air); ridge direction = weighted blend of training states: our reading
    dict(scene='WhoGot', hold=0.5, beats=[
        (0.6, "Well, who got the slips? This part is our reading, not the paper's."),
        (6.5, "The listener heard the whole orchestra. And in an El Niño, it isn't only the ocean that's different. The rain and the wind are, too."),
        (17.0, "Now, three out of every four chairs belong to the air. Chair for chair, the surface got more of the push. Even so, about three-fifths of it landed on the air."),
        (28.0, "Maybe the moisture moved because Aurora knows that warm water moves rain. Or maybe the push changed the air directly."),
    ]),
    # Table C3 (0.57-0.71); App. C3, Fig. C4
    dict(scene='CaseFor', hold=0.5, beats=[
        (0.6, "Take the case that Aurora worked it out. Each six-hour guess passes through many stages. The main push came near the end. But pushing at eight earlier stages, even the very first, gave much the same weather on average."),
        (15.0, "And when they stopped pushing partway through the five days, about a quarter of the extra warmth slipped away. Most of the rest stayed."),
    ]),
    # Tables C7, C8
    dict(scene='CaseAgainst', hold=0.5, beats=[
        (0.6, "Now the case that the answer was in the slips. If Aurora had worked it all out, the effects should reach high into the sky. But the match was strong at the surface, and weak higher up."),
        (12.0, "And when they pushed toward the cool opposite, called La Niña, the moisture still matched, but the clouds didn't."),
        (21.0, "In fairness, five days may be too short for the upper air. So neither case wins. Both could be partly true."),
    ]),
    dict(scene='TheTest', hold=0.5, beats=[
        (0.6, "So here's the test we'd love to see. Slips for the ocean players only. None for the air. And keep at it, so the ocean stays warm."),
        (10.0, "Then listen. If the rain comes in by itself, that points to a link Aurora learned."),
        (18.0, "If the ocean is warm and the rain stays quiet, the push may have been carrying the answer all along."),
    ]),
    dict(scene='Verdict', hold=0.5, beats=[
        (0.6, "So, does this AI understand El Niño? We can't say yet."),
        (6.0, "Something like El Niño is in there. Push it, and much of El Niño's weather comes along. That's a real finding."),
        (14.0, "But a push only tells you what a machine worked out if you know what you handed it."),
    ]),
    dict(scene='End', hold=2.35, beats=[
        (0.6, "One question to think about. If that test worked, would a five-day forecast convince you? Or what else would you want to see?"),
        (12.0, "The paper is linked in the description."),
    ]),
]
