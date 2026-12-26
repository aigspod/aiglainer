"""The Spinning Globe Test: what Bella says over each scene. Beats are (visual_time, text). Facts: projects/sky/AGENTS.md.
Times are set from the voiced lines (lines.json), so the pictures run at 1x.

AUDIENCE      has seen a weather map; hasn't heard of comparing two AIs from the inside
PROBLEM       two things can agree for a reason that tells you nothing
QUESTION      how do you tell real agreement from the easy kind?
MENTAL MODEL  one globe inside another; spin one, and only the easy part still matches
PAYOFF        two friends who agree that July is warmer than January; ask them about next Tuesday

Prerequisites in order: two blank AIs score 98 -> what the score is -> the easy part -> the spin -> the new zero -> guess -> the turn -> a tie undone -> limits.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {'ArchesWeather': 'Arches Weather'}

SCENES = [
    dict(scene='ColdOpen', hold=0.9, beats=[
        (0.5, "These two AIs were built to forecast the weather. They're two sizes of one design. But they haven't learned anything yet. The settings inside them are random."),
        (11.5, "Researchers showed them both the same weather, and scored how alike they were inside. Out of 100, they got 98."),
        (20.3, "Then they scored the same two designs after training. 90."),
        (25.6, "So what were the blank ones agreeing about?"),
    ]),
    dict(scene='Title', beats=[
        (0.5, "It's an easy trap to fall into, and not only with AI. A team in Munich has a way out of it."),
        (7.7, "It's in a new study, not yet peer reviewed. And all you need is a globe."),
    ]),
    dict(scene='Score', beats=[
        (0.5, "First, what does the score mean?"),
        (3.7, "Inside, an AI turns every place on Earth into a list of numbers. The lists of two AIs don't look anything like each other."),
        (13.4, "So you ask each AI which places have similar lists."),
        (17.9, "If both give the same answers, for all the places, that's 100."),
    ]),
    dict(scene='Easy', beats=[
        (0.5, "Now look at any map of the weather. It's cold near the poles, and warm around the middle."),
        (7.0, "That's there every single day. And you don't have to learn it."),
        (12.0, "Put two cold places into a machine with random settings, and you'll usually get two similar lists out. So both blank AIs say: the poles go together, and the tropics go together."),
        (24.8, "They match. And neither knows a thing about weather."),
    ]),
    dict(scene='Spin', beats=[
        (0.5, "So how do you take the easy part out?"),
        (3.7, "Picture each AI's answers painted on its own globe, one inside the other."),
        (9.8, "Now spin one of them, until its London sits over the other one's Winnipeg. Cold is still over cold. Warm is still over warm."),
        (19.4, "But the storms don't line up anymore. Score the two again."),
        (24.2, "Whatever they get this time is mostly the easy part."),
    ]),
    dict(scene='NewZero', beats=[
        (0.5, "The team did that 200 times, with a different spin each time."),
        (5.9, "Then they took one of the best scores that spinning could get. Only about one spin in twenty beats it."),
        (12.9, "And that became the new zero. It doesn't mean they share nothing. It means they do no better than a lucky spin. Every pair gets its own zero, and a perfect match still counts as 100."),
    ]),
    dict(scene='Guess', smax=1.0, hold=0.9, beats=[
        (0.5, "So, back to the two blank AIs. They had 98."),
        (5.2, "Take a guess. What's left, after the globe test?"),
        (12.5, "Nothing. Zero."),
        (15.5, "And the trained pair, that had 90? On the new scale, 81."),
    ]),
    dict(scene='Turn', beats=[
        (0.5, "The first score said that these two were more alike before they'd learned anything."),
        (6.2, "The new one says that most of what they really share, they learned."),
    ]),
    dict(scene='Tie', beats=[
        (0.5, "It changes other results, too."),
        (3.5, "Take an AI from the European weather center, next to GraphCast, from Google DeepMind. 54."),
        (11.9, "The same European AI, next to Microsoft's Aurora. Also 54. It looks like a tie."),
        (19.8, "Now do the globe test. The first pair keeps 29. The second keeps 10."),
        (26.3, "So it wasn't a tie."),
    ]),
    dict(scene='Limits', beats=[
        (0.5, "The test isn't perfect."),
        (3.2, "Mountains and coastlines don't move from day to day, so two AIs can still pick up a few points by knowing where the land is."),
        (12.4, "Then there's ArchesWeather, an AI that gave an odd result. The team compared its picture of the weather over a few days with its picture of a few other days, months away."),
        (24.4, "The storms are all different by then, so there should be almost nothing left. It still got about 75."),
        (32.1, "Maybe it holds on to something that hardly changes. Maybe the spin misses something. The team doesn't know."),
    ]),
    dict(scene='Payoff', hold=1.4, beats=[
        (0.5, "You already know this problem. Two friends tell you that July will be warmer than January. They agree, and you've learned nothing about either of them."),
        (11.0, "Ask them about next Tuesday."),
    ]),
    dict(scene='End', hold=3.0, beats=[
        (0.5, "Here's a question to think about. Take two people who always seem to agree. What would you have to spin, to find out what it's worth?"),
        (9.3, "The paper is linked in the description."),
    ]),
]
