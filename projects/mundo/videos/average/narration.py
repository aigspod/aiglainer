"""The Average Day That Never Happened: what Bella says over each scene. Facts: arXiv:2611.30868v1 (source per scene) via projects/mundo/AGENTS.md.
The morning/evening storm is our example; curves are the paper's Figs. 3 and 16; the mean of the drawn versions is our calculation.

AUDIENCE      knows AI learns by being graded; no statistics
PROBLEM       when many answers fit, the guess with the best grade is the average of them all, and nothing real looks like it
QUESTION      why is the safest guess a day that never happens, and what should an AI give you instead?
MENTAL MODEL  two storms, one in the morning, one in the evening; their average is drizzle all day
PAYOFF        a question with many answers deserves many answers, with an honest spread

Prerequisites in order: two possible days -> the average of them -> graded on error, AI learns the average -> real missing data (only averages kept) ->
too calm, always -> many versions -> too calm / too jumpy / lively -> is the spread honest -> where it loses -> the quiet ocean.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    dict(scene='ColdOpen', smax=1.5, hold=0.6, beats=[
        (0.6, "A storm came through yesterday. Maybe in the morning. Maybe in the evening. You weren't there, and it's fifty-fifty."),
        (9.5, "Now draw your one best guess. If you pick a time and you're wrong, you're wrong twice. You drew a storm that wasn't there, and missed the one that was."),
        (20.5, "So the safest drawing is a bit of rain at both times. And that's the one day that definitely didn't happen."),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "AI falls into this trap all the time. A team in Paris built one that doesn't."),
    ]),
    # Sec. 3.2-3.3
    dict(scene='Graded', hold=0.5, beats=[
        (0.6, "First, the trap. Many AIs learn by being graded on how far off they are. And a miss that's twice as big costs four times as much."),
        (8.0, "When lots of answers are possible, the best grade goes to the average of them all. So that's what the AI learns to draw. Safe, smooth, and sometimes like no day that could happen."),
    ]),
    # Sec. 1, Fig. 3a (Lorenz-96, our redraw)
    dict(scene='Record', hold=0.5, beats=[
        (0.6, "You can see it when part of a record goes missing. This white line is weather in a toy world, a small one that scientists use for testing."),
        (10.0, "Now throw the line away, and keep only its average over each stretch of time. That's what many climate records do."),
        (18.5, "Can you draw the line back? Here's a smooth try. It matches every average. But the sharp ups and downs are gone."),
    ]),
    # Eq. 7: variance deficit
    dict(scene='Calm', hold=0.5, beats=[
        (0.6, "The team shows that this isn't bad luck. Across many days, the average answer is too calm. And it's too calm by exactly the part that the record leaves open."),
        (11.0, "Watch two possible lines melt into one. Where they agree, the bump survives. Where they don't, it's washed away."),
    ]),
    # Secs. 3.4-3.5, Fig. 3a
    dict(scene='Many', hold=0.8, beats=[
        (0.6, "So their AI works differently. It's graded on two things: land close to the truth, and don't give the same answer every time. Roll the dice, and it draws one line that could have happened. Roll again, and it draws another."),
        (14.5, "Here are sixteen. Together, they're about as lively as the real thing. And every one matches the averages that were kept."),
        (23.0, "Where they bunch together, the AI is confident. Where they fan out, it's telling you it doesn't know."),
    ]),
    # Fig. 16
    dict(scene='Ocean', hold=0.5, beats=[
        (0.6, "So does it just add drama? Here's my favorite result. Give it daily averages of the weather, and ask for the temperature, hour by hour. Then average its answers over the test days. Inland, you see the cold night and the warm afternoon, at about the right size."),
        (13.0, "Out over the ocean, the average day hardly warms or cools at all. And there, the AI's line is nearly flat too. It didn't add any drama."),
    ]),
    # Table 2 interpolation t1: flow 1.74, MUNDO R=1 1.00; Fig. 3b
    dict(scene='Nervous', hold=0.5, beats=[
        (0.6, "It's easy to overdo it, too. Back in the toy world, here's a slightly different puzzle. Only a few moments were kept, and a rival AI filled in the rest. It's the kind that's often used to make images."),
        (10.0, "Look closely. It shivers. And here's the Paris AI, on the same puzzle. From one moment to the next, it moves about as much as the truth does."),
    ]),
    # SSR Table 3: R4 .79/.81, flow .48/.53
    dict(scene='Honest', hold=0.5, beats=[
        (0.6, "Then there's the hardest question. Is the fan wide enough? If the truth keeps landing outside it, the AI is too sure of itself."),
        (9.0, "On past weather over Europe, starting from daily averages, the fan was about eighty percent as wide as its mistakes said it should be. For the rivals, it was about half."),
        (19.0, "So it's the more honest one. But it's still a bit too confident."),
    ]),
    # Table 2 disagg: flow .1823 vs .2255
    dict(scene='Loses', hold=0.5, beats=[
        (0.6, "And it doesn't always win. In the toy world, with only the averages kept, a rival got a lower error score, in every one of the harder tests."),
    ]),
    dict(scene='Payoff', hold=0.5, beats=[
        (0.6, "So when a question has many answers, be careful with the one that looks safest. It may be a day that never happened."),
        (9.0, "Ask for many days instead. And pay attention to where they disagree."),
    ]),
    dict(scene='End', hold=2.35, beats=[
        (0.6, "Here's a question to think about. Where else do we average many different stories, and end up with one that's true of nobody?"),
        (10.5, "The paper is linked in the description."),
    ]),
]
