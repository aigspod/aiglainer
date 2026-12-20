"""This AI Imagines the Missing Hours: what Bella says over each scene. Beats are (visual_time, text). Facts: arXiv:2611.30868v1 (source per
scene) via projects/mundo/AGENTS.md. Glasses of water are our picture; motion between the paper's shown hours is our blend.

AUDIENCE      checks weather apps; knows AI learns from examples; doesn't know what climate archives keep
PROBLEM       records often keep one number per day, and the hours are gone
QUESTION      can you get a day back from its average?
MENTAL MODEL  one day's water, poured into twenty-four glasses: many ways to pour, always the same water
PAYOFF        not the lost day, but many days that could have been it, each matching the record exactly

Prerequisites in order: a daily average -> why hours matter and why they're dropped -> many days, one average -> start flat, add wiggles that cancel
-> learned from past hours -> watch versions -> what really happened -> negative rain -> how good -> matches isn't right.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    dict(scene='ColdOpen', smax=1.5, hold=0.6, beats=[
        (0.6, "This is one day of rain over Europe. The whole day, squeezed into a single map."),
        (7.5, "For every spot, it keeps just one number: the average. Was it raining at breakfast? Was there a storm at four? The map can't say."),
        (18.0, "The hours are gone. So a team in Paris built an AI that writes them back."),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "Their paper came out in November 2026. It's a preprint."),
    ]),
    # Sec. 1: archives keep sparse subsets or aggregates
    dict(scene='Why', hold=0.5, beats=[
        (0.6, "Why would anyone throw the hours away? To save space. A climate simulation can cover a hundred years of the whole planet, so often, only daily averages are kept."),
        (12.0, "But hours matter. The same rain can fall softly all day, or all at once. One waters the garden. The other can flood the street."),
    ]),
    # Sec. 3.2: many fine histories fit
    dict(scene='Glasses', hold=0.5, beats=[
        (0.6, "Picture a day's rain as water in one big tank. Now pour it into twenty-four glasses, one for each hour."),
        (8.5, "You could pour it evenly. You could pour two showers. Or one wild afternoon."),
        (15.5, "All three use exactly the same water. So the average can't tell you which day it was. Many different days fit."),
    ]),
    # Eq. 9, Sec. 3.5; App. C.3 inputs and training years
    dict(scene='Rule', hold=0.5, beats=[
        (0.6, "The AI starts with the dullest day there is. The same amount, every hour. That already matches the record."),
        (9.0, "Then it adds ups and downs, with one strict rule. Whatever goes into some hours has to come out of others. So the average can't move."),
        (20.5, "Where do the ups and downs go? That part is learned, from thirty-seven years of hourly weather over Europe."),
        (28.5, "And it gets more than rain to go on. It sees the day's average wind, temperature, and pressure, and the averages for the days on either side."),
    ]),
    # App. B.3, Table 16: 28 % (R = 4)
    dict(scene='Negative', hold=0.5, beats=[
        (0.6, "There's one funny problem with that. Take water out of an hour that's nearly dry, and you get less than no rain."),
        (9.0, "At first, about one in four of its hourly rain values came out below zero. So there's a last step. Anything below zero becomes zero, and the wetter hours give a little back, until the average fits again."),
    ]),
    # Fig. 6 a, b
    dict(scene='Hero', hold=1.2, beats=[
        (0.6, "So here's that flat map again. Let's ask for the hours."),
        (6.0, "Midnight. Morning. Noon. This day was made up. But average its twenty-four hours, and you get back the very map we started with."),
        (19.5, "Now roll the dice, and ask again. Same map going in, and a different day comes out."),
    ]),
    dict(scene='Compare', hold=0.6, beats=[
        (0.6, "And here's the actual day, as scientists have pieced it together, next to the two imagined ones."),
        (6.0, "Look at the big band of rain over Scandinavia. It sweeps through in all three."),
        (14.0, "Now look around the Mediterranean. The small showers pop up in different places each time. So when the versions disagree, that tells you something too. Don't count on any one of them."),
    ]),
    # Table 3 (R=4 .0961 vs FlowDPS .1376, our arithmetic 30 %), Table 13
    dict(scene='Score', hold=0.5, beats=[
        (0.6, "How good is it? The team tried it on ninety-six days it had never seen. They asked two things at once. Are the imagined days close to the actual one? And do they vary enough?"),
        (11.0, "Across seven kinds of weather, the larger version of this AI had about thirty percent less error than the best rival, the kind that works more like an image maker."),
        (19.5, "And it's quick. About half a second for a whole day over Europe. The two rivals that also imagine many days take about three."),
    ]),
    dict(scene='Caution', hold=0.5, beats=[
        (0.6, "One caution. Matching the record isn't the same as being right. The average is exact. The hours are a good story. And its versions are still a bit too alike, so it's surer than it should be."),
        (10.0, "And it hasn't been tried on a climate simulation yet. That's something the team wants to do."),
    ]),
    dict(scene='Payoff', hold=0.5, beats=[
        (0.6, "So, can you get a day back from its average? Not the day. That one's gone."),
        (7.5, "But you can get many days that could have been it. Every one of them fits the record. And where they differ, you get a sense of what the AI isn't sure about."),
    ]),
    dict(scene='End', hold=2.35, beats=[
        (0.6, "Here's a question to think about. If someone handed you several possible versions of one lost day, what would you use them for?"),
        (10.5, "The paper is linked in the description."),
    ]),
]
