"""Six AIs, One Sky: what Bella says over each scene. Beats are (visual_time, text). Facts: projects/sky/AGENTS.md.
Times are set from the voiced lines (lines.json), so the pictures run at 1x.

AUDIENCE      has seen a weather forecast; doesn't know that AIs make them now
PROBLEM       forecasts that agree feel safer, but maybe they agree for a bad reason
QUESTION      do AI weather forecasters picture the weather in the same way?
MENTAL MODEL  six private notebooks, one page for each place on Earth; ask each one which pages look alike
PAYOFF        the siblings mostly, the strangers only partly; and most of that part came by learning

Prerequisites in order: a private notebook -> compare which places look alike -> take out cold-with-cold -> siblings -> strangers -> blank AIs -> five rulers -> same book -> why care.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    dict(scene='ColdOpen', hold=0.9, beats=[
        (0.5, "Here are six AIs that forecast the weather. Give them today's weather, and they'll tell you what comes next."),
        (8.0, "They're good at it. Some are already used by weather centers."),
        (12.9, "But a forecast only shows you what an AI says. It doesn't show you what it was picturing."),
        (19.6, "So, inside, are these six all picturing the same sky?"),
    ]),
    dict(scene='Title', beats=[
        (0.5, "It matters for a simple reason. If they all see the weather in the same way, they might all miss the same storm."),
        (8.3, "In December 2026, a team in Munich posted a study that looks inside. It hasn't been peer reviewed yet."),
    ]),
    dict(scene='Notebook', beats=[
        (0.5, "So what is there to look at? Between the weather going in and the forecast coming out, an AI turns every place on Earth into a long list of numbers."),
        (11.5, "Think of it as a notebook, with one page for each place."),
        (16.1, "The trouble is, each AI made up its own shorthand. One uses about 500 numbers a page. Another uses 4,000."),
        (26.1, "You can't just lay the pages side by side."),
    ]),
    dict(scene='Trick', beats=[
        (0.5, "So don't compare the pages. Ask each notebook which places look alike."),
        (6.0, "Open the first one. Is the page for Paris like the page for London? Very. Is it like the page for Cairo? Not much."),
        (16.4, "Now ask the second notebook the same thing. If the two keep giving the same answers, for place after place, then they've sorted the weather in the same way."),
        (26.9, "Even if neither could read a word of the other."),
    ]),
    dict(scene='Catch', beats=[
        (0.5, "There's a catch. Any two notebooks will say that cold places go with cold places, and warm with warm."),
        (8.6, "That's true every day of the year. It tells you nothing about today's storms."),
        (14.5, "So the team turned one of the two maps, until the storms no longer lined up, but cold still sat on cold."),
        (22.4, "Whatever still matched was mostly the easy part. They tried 200 turns, took nearly the best of those scores, and called that zero."),
        (32.4, "A perfect match is 100."),
    ]),
    dict(scene='Family', beats=[
        (0.5, "First, three versions of the same AI. GraphCast, from Google DeepMind."),
        (6.9, "They match each other at more than 80. That's no surprise. They're siblings."),
    ]),
    dict(scene='Strangers', beats=[
        (0.5, "Now the strangers. GraphCast, next to an AI from the European weather center: about 30."),
        (8.5, "Next to Aurora, from Microsoft: a little over 10."),
        (13.3, "Those are low scores. But that's for the whole world at once. Look only at the tropics, and Aurora and GraphCast get to about 60."),
        (23.0, "And no pair, anywhere they looked, came out at zero."),
    ]),
    dict(scene='Blank', beats=[
        (0.5, "Maybe they match because they were built alike?"),
        (4.2, "To check, the team took the same AIs before any training. Same designs, same weather going in, but nothing learned yet."),
        (13.4, "The strangers dropped to about zero."),
        (16.7, "There was one exception: Aurora, and a research AI called ArchesWeather. Their designs are very similar."),
        (24.9, "So, most of what these AIs have in common, they learned."),
    ]),
    dict(scene='Rulers', beats=[
        (0.5, "There's no single right way to keep score, so the team tried five."),
        (5.8, "All five found something in common, in every pair. And all five put the siblings closest."),
        (12.8, "But for the whole world, they split on the strangers. On three of them, GraphCast's nearest stranger is the European AI. On the other two, it's Aurora."),
        (23.7, "So trust the yes more than the number."),
    ]),
    dict(scene='SameBook', beats=[
        (0.5, "So why would strangers learn the same thing?"),
        (4.0, "Maybe because that's how weather works."),
        (7.5, "Or maybe because they studied from the same book. Most of them learned from one big record of past weather, going back to 1979."),
        (17.7, "This test can't tell you which it was."),
    ]),
    dict(scene='WhyCare', beats=[
        (0.5, "And here's where it could matter. When several forecasts agree, we trust them more."),
        (6.7, "But if they come from AIs that picture the weather in the same way, they might also be wrong in the same way."),
        (14.2, "The team raises that as a possibility. They haven't tested it yet."),
    ]),
    dict(scene='Payoff', hold=1.2, beats=[
        (0.5, "So, are they all picturing the same sky?"),
        (3.9, "The siblings, mostly. The strangers, only partly."),
        (8.7, "But most of that part wasn't built in. They came to it by learning."),
    ]),
    dict(scene='End', hold=3.0, beats=[
        (0.5, "Here's a question to think about. When two people agree, how could you tell if they both saw it, or both read it in the same place?"),
        (9.3, "The paper is linked in the description."),
    ]),
]
