"""Tape Over the Dial: what Bella says over each scene. Beats are (visual_time, text), pointed at the moment the visual
appears in the scene's authored timeline (scenes*.py). Facts: arXiv:2610.02252v1 (section / figure per scene); the house,
the thermometer and the tape are our analogy. See projects/reroute/AGENTS.md.

AUDIENCE      knows AI models learn from examples and that CO2 warms the planet; not what an emulator is, not causal inference
PROBLEM       an AI that learned from one history, where CO2 rose and (because of it) the oceans warmed, can't answer a
              what-if that pulls the two apart on purpose: oceans as they were, CO2 held low
QUESTION      if you know the first thing one cause does, can you teach a trained model an honest what-if, without new
              training runs?
MENTAL MODEL  a house over forty years: milder winters (the seas), more attic insulation (CO2), a smart thermometer that predicts the next hour (the AI);
              tape over the insulation reading, and hand in the heat it keeps in
PAYOFF        why hiding a cause and handing in its first effect leaves nothing to misattribute; what the toy test shows and
              doesn't; what the math promises and what it assumes; where it could still leak

Prerequisites in order: step-by-step emulator -> forecast vs what-if -> the tangle (house) -> two ways out -> tape + heat
-> why nothing is left to misattribute -> the dye toy -> the promise and its weight-bearing condition -> the leak -> payoff.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    # Fig. 4 left (ACE2-ERA5 baseline, CO2 at 1940 vs historical, same SST; Sec. 4.2.2); the calendar is our picture
    dict(scene='ColdOpen', smax=1.4, hold=0.4, beats=[
        (0.6, "Over the last eighty years, carbon dioxide went up, and the oceans warmed, largely because of it."),
        (10.0, "An AI that learned from that history can treat the carbon dioxide number like a calendar. Big number: late in the record, everything warmer."),
        (20.0, "Now pull the two apart on purpose. Hold carbon dioxide at its 1940 level, keep the oceans exactly as they were, and one such AI turns much of the land colder."),
        (31.0, "A new paper tries a trick to fix that. Does it work?"),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "The paper is by Dingling Yao and colleagues, in Austria, at Caltech and at NVIDIA. A preprint from September 2026."),
    ]),
    # background: autoregressive emulators such as ACE2 (Sec. 4.2, App. C, Table 2)
    dict(scene='HowTheyLearn', hold=0.5, beats=[
        (0.6, "First, what these AI models do. They're shown the atmosphere right now, and some outside conditions: the temperature of the sea, the sea ice, and the amount of carbon dioxide."),
        (11.5, "They predict the air six hours later. Then they check against the record, and adjust. Over decades of data."),
        (19.5, "So what they practice is continuing history."),
        (24.0, "A what-if question is different. Change one thing, keep everything else, and what happens? What-ifs are what climate models are for. What if we emit more, or less?"),
    ]),
    # our analogy (illustration); Sec. 1-2: SST and CO2 co-vary in the record
    dict(scene='TheHouse', hold=0.5, beats=[
        (0.6, "Here's a picture to hold on to. It's ours, not the paper's. A house, and a smart thermometer that has watched it for forty years. It predicts the indoor temperature, an hour ahead."),
        (13.0, "Over those years, the winters got milder. And the family kept adding insulation to the attic."),
        (20.0, "Both warm the house, in the same years. So from the slow drift alone, the thermometer can't tell which one to credit."),
        (29.0, "Say it leans on the insulation reading, like a calendar. It still passes every test from the house's own past, because the two still arrive together."),
        (39.0, "Now ask: what if we'd never added the insulation, but the winters still turned mild? The true answer is a slightly cooler house. But it predicts a cold one."),
        (51.0, "The mild winters are the warming seas. The insulation is carbon dioxide, which holds heat in. The thermometer is the AI."),
        (59.5, "One difference. In the house, the winters have nothing to do with the attic. On Earth, the seas warmed because of the gas. The what-if separates them on purpose."),
    ]),
    # Sec. 1-2, Clark et al. 2026 (arXiv:2606.07928)
    dict(scene='TwoWays', hold=0.5, beats=[
        (0.6, "So how do you untangle them? One way is an experiment. Add insulation in random years, whatever the weather, and see."),
        (9.5, "For climate, that means physics-based climate models, built from equations, run with carbon dioxide set at random, whatever the oceans are doing. A team did that earlier this year, and it helped a lot."),
        (22.0, "But those runs are expensive. And for a model trained on the real past, there's no such experiment."),
        (29.0, "The other way: know the first thing the cause does. Not everything about the house. Just how much heat a given attic keeps in, each hour, on a typical day. A builder's calculator can tell you that."),
    ]),
    # Eq. 3.3-3.4, Fig. 1 (a-c), App. E.1
    dict(scene='TapeOver', hold=0.5, beats=[
        (0.6, "Here's the trick, in three steps."),
        (3.5, "One. Tape over the insulation reading. From now on, the thermometer is always told one fixed, ordinary thickness."),
        (12.5, "Two. Use the calculator. Work out how much heat the real attic keeps in, compared with that ordinary one, and add it on top of the thermometer's prediction. If the real attic is thinner, that number is negative."),
        (27.0, "Three. Compare the sum with the records, the real house with its real attic, and let the thermometer practice again. The same forty years. No new training runs."),
        (38.0, "And to ask a what-if, you leave the tape on. You only change the heat you hand in, to match the attic you're asking about."),
        (47.0, "In the climate model, the taped reading is carbon dioxide. The network always sees one fixed amount."),
        (54.0, "Carbon dioxide's first job is radiation. So every six hours, its extra heating is added to the prediction, around the network."),
        (62.5, "Here's the authors' own diagram. They call it ReRoute: the cause goes around the network, along a path you know."),
    ]),
    # Eq. 3.4 and Sec. 3.4 intuition; "heat is heat" is our reading; App. E.1 (RRTMG, one climatological-mean state)
    dict(scene='WhyItWorks', hold=0.5, beats=[
        (0.6, "Why should that work? Look at what's left for the network to explain."),
        (6.5, "Take the record, and subtract the heat that's handed in. What's left is the weather, and how the air responds to heat."),
        (16.5, "So if the calculator is right, nothing is left over that rises and falls with carbon dioxide. Nothing to wrongly pin on it. Hold on to that if."),
        (28.0, "Here's how we picture why it can work. That part is our reading. The network already knows how air responds to a bit of extra heat. It has seen heat from the sun, the sea and the clouds, many times. The cause has been translated into something it understands."),
        (45.0, "But the calculator has a flaw. Insulation keeps in more heat on a bitter night than on a mild one. A typical day is only typical."),
        (55.0, "The paper's heating is the same. It comes from a standard radiation calculation, done once, on one average atmosphere."),
    ]),
    # Sec. 4.1, App. B, Fig. 6, Fig. 2 (0.0784 / 0.0130 / 0.0082 at step 100)
    dict(scene='DyeToy', hold=0.6, beats=[
        (0.6, "The first test is a toy, where the right answer is known exactly. A puff of dye in a stream. The current carries it, and it slowly spreads."),
        (11.5, "Two dials: how fast the current, and how fast the spreading. In training, they nearly always moved together."),
        (20.0, "The original network does well near those training pairs. Ask for a fast current with slow spreading, and its error grows."),
        (29.0, "The rerouted network is told the exact change each dial setting makes, compared with a standard setting. Its error stays low almost everywhere."),
        (39.0, "A hundred steps ahead, far from training, its error is about a tenth of the original's. It still grows, just far more slowly."),
        (49.5, "But notice what it was given: the exact effect of the dials. So this shows the plumbing works. It doesn't show that knowing only part of the physics is enough."),
    ]),
    # Sec. 3.4, Thm. 3.1 / A.1, Asm. A.2-A.3 and A.5 (A.4 in the show notes), Remark A.2, App. A.5 (Lean)
    dict(scene='ThePromise', hold=0.5, beats=[
        (0.6, "The paper also makes a promise, in mathematics. If certain conditions hold, ordinary records plus the known path pin down a what-if answer. Two of those conditions matter here."),
        (13.5, "The first. The cause touches the system only through the door you supplied, and pushes the same amount in every situation. The bitter night already strains that one."),
        (25.5, "The second. What the records show has to be enough to pin down the answer you're asking about. For combinations history never contained, the authors say the data alone can't check that."),
        (38.0, "They had the core argument checked by a computer, in a proof language called Lean. So the conclusion does follow from the conditions. But a proof checked by machine is not a climate model checked by machine."),
    ]),
    # our reading (topic AGENTS.md); Sec. 5 limits; App. E.1; Barnes et al. 2026 (arXiv:2612.03601) Fig. 17
    dict(scene='TheLeak', hold=0.5, beats=[
        (0.6, "So where could it go wrong? If the typical-day heating is off, a leftover piece of carbon dioxide's effect stays in the records."),
        (10.5, "And the network can still see the sea temperatures, which rose along with carbon dioxide."),
        (17.0, "In our reading, it could pin that leftover on the seas. A smaller version of the same mistake. The paper never tests a deliberately wrong path."),
        (28.0, "On another group's toy planet, a network that was handed the physics but could still see the input learned to cancel the physics, which is why hiding the input matters."),
    ]),
    # Fig. 3, Sec. 4.2.1, App. F.1; App. D (cost)
    dict(scene='WhatItBought', hold=0.6, beats=[
        (0.6, "And on climate models? Graded against a physics model, with one score across dozens of quantities, there were four exams."),
        (9.0, "In the two extreme ones, carbon dioxide quadrupled overnight, and carbon dioxide set at random, with no tie to the oceans, the error fell by eighteen percent and by about a third."),
        (22.0, "In one mild exam, carbon dioxide held fixed while the seas followed history, it did about six percent worse. The authors call that comparable. It's the same kind of question we opened with."),
        (35.0, "Each retraining took two graphics chips, for less than a day. The model trained on the expensive random runs isn't scored on these exams, so we can't say how close the cheap fix gets."),
    ]),
    dict(scene='Questions', hold=0.8, beats=[
        (0.6, "Three questions to think about."),
        (3.0, "If you only know the first thing a cause does, how wrong can that knowledge be before the trick stops helping?"),
        (11.5, "What test would tell a model that learned the right answer from one that simply stopped listening to the cause?"),
        (20.0, "And where else could you hide a cause from a model, and hand in what you know about it instead?"),
    ]),
    dict(scene='End', hold=2.4, beats=[
        (0.6, "Tape over the dial, and hand in what you know. Just remember: the heat was worked out for a typical day. And the world you're asking about never happened, so nobody can check the answer."),
        (13.0, "The paper is linked below. Thanks for watching."),
    ]),
]
