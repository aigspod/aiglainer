"""This AI Fixed the Hurricane. The Satellite Disagreed.: what Michael says over each scene. Beats are (visual_time, text).
Facts: arXiv:2612.16160v2 via projects/mistic/AGENTS.md (section / table per scene). The drawn storm, grid and dials are our pictures.

AUDIENCE      knows AI learns from examples and what a hurricane is; not how a forecaster works inside
PROBLEM       AI weather models make strong storms too gentle, and people decide things by how hard the wind will blow
QUESTION      can you fix an AI's too-gentle hurricanes from the inside?
MENTAL MODEL  a before/after with a report card: each check adds one line
PAYOFF        one number can get better while the picture gets worse; a fix is as good as the thing it was graded on

Prerequisites in order: why peak wind matters -> how Aurora forecasts, numbers laid out like a map -> the size of the miss ->
the simple push and why it misses -> the trained patch -> two rivals -> wind and pressure belong together -> the satellite -> verdict.
"""

VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    # Sec. 1, 4.2: DLWP models underestimate TC intensity
    dict(scene='ColdOpen', hold=0.5, beats=[
        (0.6, "Say a hurricane is on its way, and you have to decide. Board up the windows, or leave? A lot depends on how hard the wind will blow."),
        (12.5, "The new AI weather forecasters are fast, and often very good. But they tend to make the strongest storms too gentle."),
        (21.0, "So a team of scientists reached inside one of these AIs, and changed the numbers it was working with."),
        (31.0, "The strongest wind got closer to the truth. Then a satellite looked at the whole storm."),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "The paper is by Bommer and colleagues, and it came out in December 2026."),
    ]),
    # Sec. 2.1; Table D5 (unsteered MAE 9.5 NA, 10.3 EP at T+24 h); Fig. 8 (bias -11.8 of MAE 12.1 vs SAR)
    dict(scene='Aurora', hold=0.5, beats=[
        (0.6, "The AI is called Aurora, and it was built by Microsoft. It learned from decades of past weather. Look at the world now, and guess the world six hours later."),
        (12.0, "Then it guesses again from its own guess, out to five days."),
        (17.5, "Inside, its numbers are laid out like a map. Every spot on the globe has its own set. Somewhere in there is your storm."),
        (27.0, "And here's the size of the problem. In the Atlantic, a day ahead, its strongest wind misses by over twenty miles an hour. For strong storms, it's usually too low."),
    ]),
    # Sec. 4.2.2-4.2.3; Table D2 (vanilla -0.00 pooled); Fig. B1 c, e (13 %, 26 %); Table D6
    dict(scene='Push', hold=0.5, beats=[
        (0.6, "The first idea is simple. Find the pattern in those numbers that goes along with a strong storm, and push toward it while the forecast runs."),
        (9.5, "A push like this had worked on El Niño, a warming of the Pacific that's thousands of kilometres wide. On hurricanes, across six ocean regions, it made almost no difference."),
        (21.5, "Here's a clue. These dots are the spots it picked for storms in two different oceans. They're scattered all over the world. Most of the push lands outside the right ocean."),
        (34.0, "And the spots are fixed to the map, while a storm can travel a thousand kilometres in five days. The authors tried moving the push along with the storm. It still wasn't enough."),
    ]),
    # Sec. 3.2, 4.2.3; Fig. 7c,d (Florence); Table D2 (0.24)
    dict(scene='Patch', hold=0.5, beats=[
        (0.6, "So they tried something that can learn. A small patch: a few thousand extra numbers, added at one stage of Aurora's calculation. It practises on past storms, and gets corrected against the official storm records."),
        (12.0, "This is Hurricane Florence, off the Carolinas in 2018. Here's Aurora's own forecast, a day ahead."),
        (19.5, "And here's the same forecast with the patch. The strongest winds are stronger."),
        (25.5, "On storms it had never seen, a day ahead, the patch cut the miss in the strongest wind by about a quarter."),
    ]),
    # Table D7 (matched: 0.27 random vs 0.21 probe; 0.23 vs 0.15 at 120 h); Table D9a
    dict(scene='Rivals', hold=0.5, beats=[
        (0.6, "That's a real gain. But the authors gave the patch two rivals."),
        (6.5, "First, the patch had a head start: the pattern that the push had used. What if it starts from random numbers instead? It does at least as well."),
        (20.0, "The second rival is almost embarrassingly simple. Leave the AI alone. Take the wind speed it gives you, and correct it with a straight line, learned from past storms."),
        (31.0, "In the North Atlantic and the western Pacific, the straight line clearly wins. In the other four regions, it's too close to call."),
    ]),
    # Table D9b (71-86 %); Sec. 4.2.4
    dict(scene='Pressure', hold=0.5, beats=[
        (0.6, "So why go inside at all? Because a hurricane is more than one number. The low pressure at its heart and the fierce wind around it belong together."),
        (11.5, "The straight line changes the wind, and leaves the pressure where it was. But when the patch made the wind clearly stronger, the pressure usually fell too, in about eight cases out of ten."),
        (26.0, "So far, that sounds like a better storm. But there's one more witness."),
    ]),
    # Fig. 8 a, b, d (Grace); Sec. 4.3 (MAE 12.0 -> 10.2; r 0.77 -> 0.58; n = 127)
    dict(scene='Satellite', hold=0.6, beats=[
        (0.6, "Radar on a satellite can measure the wind on the sea surface, right through the clouds. This is Hurricane Grace, off the coast of Mexico. A tight, bright ring of wind."),
        (13.0, "Here's Aurora's forecast, with no patch. Too gentle, and the ring is blurred away."),
        (19.0, "And here it is with the patch. Stronger winds, but the ring didn't come back. The extra wind is spread out, and blocky."),
        (29.0, "Across more than a hundred satellite images, the strongest wind did get closer to the truth."),
        (38.0, "But on average, the pattern of the whole wind map matched worse. If one is a perfect match, the score fell from about point eight to about point six."),
    ]),
    # Sec. 4.2.3, 5, App. D4
    dict(scene='Verdict', hold=0.6, beats=[
        (0.6, "So, can you fix a gentle hurricane from the inside? Partly. The number got better. The picture got worse."),
        (9.5, "The patch was trained on one thing, the strongest wind. And that's the thing it improved."),
        (16.5, "Still, these tests show what to check in a real repair. The wind, the pressure, and the shape."),
    ]),
    dict(scene='Questions', hold=0.5, beats=[
        (0.6, "One question to think about."),
        (3.5, "If you could grade an AI's storm on only one thing, what would you choose? And what might it get wrong to please you?"),
    ]),
    dict(scene='End', hold=2.2, beats=[
        (0.6, "That's all for now. The paper is linked in the description."),
    ]),
]
