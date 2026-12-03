"""Warm the Ocean. Does the AI Notice?: what Michael says over each scene. Beats are (visual_time, text), pointed at the
moment the visual appears in the scene's authored timeline (scenes*.py). Facts: arXiv:2612.03601v1 (section / figure per
scene); the room, stove, window and dice are our analogy. See projects/collapse/AGENTS.md.

AUDIENCE      knows AI models learn from examples; not what an emulator is, not causal inference
PROBLEM       people want to use AI climate models as laboratories ("what if the ocean warms?"), not only as forecasters
QUESTION      how can a model be right about what comes next and wrong about what causes it?
MENTAL MODEL  a guesser in a room with a heavy stove (meaning); a ring planet with ocean inside, air outside (evidence)
PAYOFF        watching isn't acting: a good forecast score can't tell you whether "what if" answers are right
"""

VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    dict(scene='ColdOpen', smax=1.4, hold=0.5, beats=[
        (0.6, "This program plays the part of the Earth's atmosphere. Give it the weather now, and it gives you the weather a few hours from now. Then it does that again, and again."),
        (12.0, "It's fast, so scientists would love to use it as a laboratory. Reach in, warm the ocean, and watch what the air does."),
        (20.5, "But a new paper warns that a model like this can forecast beautifully, and hardly be listening to the ocean at all."),
        (28.5, "How can it be right about what comes next, and wrong about what causes it?"),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "The paper is by Elizabeth Barnes, Lucas Howard and Karen McKinnon. It's a preprint from December 2026."),
    ]),
    # background: how autoregressive emulators are trained (Sec. 2.2); the room is our analogy
    dict(scene='TheRoom', hold=0.5, beats=[
        (0.6, "Picture a room in winter, with a heavy iron stove that heats up slowly, and cools down slowly."),
        (7.5, "A guesser has one job: predict what the thermometer will say a minute from now. Guess, check, adjust. Thousands of times."),
        (16.0, "That's how these AI models learn. They practice on a record of the past."),
        (23.0, "The room is the atmosphere. The stove is the ocean."),
        (28.0, "Soon the guesser is superb. So you ask a new kind of question. What happens if I turn the stove up?"),
        (36.0, "That isn't a forecast. Forecasting is watching. This is acting. And you can be good at one, and bad at the other."),
    ]),
    # Sec. 2.1, Eqs. 1-2, Fig. 2
    dict(scene='ToyPlanet', hold=0.5, beats=[
        (0.6, "On the real Earth, we can't nudge the ocean, rewind, and compare. So the authors use a toy planet, a famous set of equations from Edward Lorenz."),
        (11.0, "Eight slow numbers play the ocean."),
        (14.5, "Around them, 256 fast, jittery numbers play the air. Each pushes on the other."),
        (21.0, "We have the equations. So we can nudge the ocean, and compute exactly how the air should respond. That's our answer key."),
        (29.5, "The AI sees a blurred version, with the air averaged in groups of four. The finest details are hidden."),
        (38.0, "Its job: given the air and the ocean now, predict the air one small step later."),
    ]),
    # Fig. 5a: squared error 3.07 / 3.12 and 0.56 / 0.58 % of Y variance (root error falls ~2.3x)
    dict(scene='PassesTests', hold=0.5, beats=[
        (0.6, "First, the usual exam. How big is the model's error after one step?"),
        (5.5, "This model sees one snapshot of the air. This one sees two, now and just before, the way some of the best weather models do. Its error is far smaller."),
        (15.5, "Now a strange test. Train the same models again, but never show them the ocean."),
        (22.0, "The bars barely move."),
        (25.0, "The ocean drives this planet. How can you throw away the driver, and hardly notice?"),
    ]),
    # Fig. 7, Table 1 (34.0 / 11.5); every one of these sees the blurred (coarse) air
    dict(scene='ThePoke', hold=0.6, beats=[
        (0.6, "So, the real exam. Nudge one piece of the ocean, leave the air exactly as it was, and watch the model's next step."),
        (9.0, "Call the correct response one hundred percent."),
        (12.5, "The one-snapshot model gives thirty-four."),
        (16.5, "The two-snapshot model, the one with the smaller error, gives less than twelve."),
        (23.0, "The better forecaster is the worse experimenter."),
        (27.0, "Other designs, shown the same blurred air, kept less than half. The authors call it causal collapse."),
    ]),
    # Fig. 9
    dict(scene='TheSwap', hold=0.6, beats=[
        (0.6, "My favourite test is the swap. In the middle of a run, yank out the whole ocean, and drop in a different one."),
        (8.5, "The true air, the dashed line, reacts almost at once."),
        (13.0, "The model, in blue, keeps following the old ocean. It takes about fifty steps to come around."),
    ]),
    # Sec. 3.4.1, Fig. 12 (94 %), Table S1; the readout drawn is ours (make_ring.py)
    dict(scene='TheMark', hold=0.5, beats=[
        (0.6, "Why? Go back to the room. The stove has been warming that air for hours. So the air already tells you about the stove."),
        (11.0, "On the toy planet, the solid line is one piece of the ocean. The dashed line is our own simple guess at it, made only by looking at the blurred air."),
        (22.0, "The authors' version did better. From the air alone, it recovered about ninety-four percent of the ocean's ups and downs. They call this an imprint."),
        (32.5, "So the ocean itself is mostly old news. Ignoring it costs very little."),
    ]),
    # Sec. 3.4.2 (Route 2), Fig. S11; analogy ours: compare moments at the SAME thermometer reading
    dict(scene='HiddenWindow', hold=0.5, beats=[
        (0.6, "There's a second reason, and it's stranger."),
        (7.0, "Put a window where the guesser can't see it. Now, the stove is roaring, and yet the thermometer reads only eighteen. Something unseen must be cooling the room. The window's probably open."),
        (18.5, "So at any given reading, a hotter stove is also a clue. It hints at a draft. And the guesser learns to expect only a little warming from it."),
        (29.5, "As a forecast, that's right. But when you turn the dial yourself, the window stays just as it was. Your hand is no clue about any window. So the room warms much more."),
        (39.5, "On the toy planet, the hidden draft is the fine detail of the air, lost in the blur. And it does most of the damage."),
    ]),
    # Fig. 15, Sec. 3.4.3 (97 -> 58 within 1-4 epochs)
    dict(scene='PulledAway', hold=0.6, beats=[
        (0.6, "This is the unsettling part. The authors held a model near the right answer, at about ninety-seven percent. Then they let go, and it kept practicing on the ordinary record."),
        (11.5, "Within a few rounds of practice, it had slid to about fifty-eight."),
        (17.0, "Practice pulled it away from the truth, because the truth made slightly worse forecasts."),
    ]),
    # Table 1 (1-state), Fig. 17b,c,d
    dict(scene='FixesFail', hold=0.6, beats=[
        (0.6, "So how would you fix it? The authors try six sensible ideas, like a record seventeen times longer, or one model for both the air and the ocean."),
        (11.5, "None reaches half. Each still learns from a record the ocean has marked."),
        (18.5, "Then they give the model a helper, who always adds exactly the right push. But the model can still see the ocean."),
        (25.0, "So it learns to aim low, and cancels a large part of the help."),
        (31.0, "Hide the ocean from the model, and the helper works. But the helper has to know the answer already."),
    ]),
    # Sec. 2.4, 3.5, Fig. 17e (96.6), Fig. 9b gold
    dict(scene='Dice', hold=0.6, beats=[
        (0.6, "One fix doesn't need the answer. Go back to the room, and every minute, roll dice, and snap the stove straight to a new heat."),
        (9.0, "It's a ridiculous way to heat a house. The drafts still blow, but they no longer tell you what the dice rolled. To guess well, you have to look at the stove."),
        (20.0, "On the toy planet, they shuffle the ocean's history like a deck of cards, run the air's equations again, and train on that."),
        (29.0, "The response comes back, to about ninety-seven percent, for a slightly worse forecast. And after the swap, the retrained model, in gold, reacts at once."),
        (38.5, "But you can't shuffle real history. Someone has to run the world again, in a model built from physics."),
    ]),
    # Sec. 3.6, Fig. 19 (2-state)
    dict(scene='Coupled', hold=0.6, beats=[
        (0.6, "It matters even if nobody touches a dial. Let the air and the ocean push on each other."),
        (8.0, "This is where the true planet goes. And this is the two-snapshot model. It wanders into places that don't show up when the true planet runs. Trained on the dice, it mostly stays home."),
    ]),
    # Sec. 4.1, Fig. S6; our re-run and longer shuffled pieces: lab/l96_lab.py, 1-state
    dict(scene='TheCatch', hold=0.6, beats=[
        (0.6, "Now the catch. All that was about the very next step. So hold one patch of the ocean a notch higher, for hundreds of steps."),
        (9.0, "The ordinary models slowly catch up, to sixty and eighty-one percent of the true response."),
        (16.0, "The models trained on dice start out right, and then sail past the truth. One ends up at about one and a half times the true response."),
        (25.0, "When we trained our own small version, it overshot too."),
        (29.0, "So we tried shuffling the ocean's history in longer pieces. The long run got better, but the first step got worse. No setting got both right."),
        (39.0, "Why it overshoots is an open question."),
    ]),
    # Sec. 4.2, 4.4, 4.5 (Antonio et al. 2026; Henn et al. 2026; Clark et al. 2026)
    dict(scene='RealModels', hold=0.5, beats=[
        (0.6, "Does this happen in AI models of the real Earth? Nobody has shown it cleanly. A toy can't tell us how big the effect is, or even which way it points."),
        (11.5, "But some signs fit. One AI atmosphere, coupled to a full ocean model, made a very weak El Niño. Several others, given a warmer ocean, warmed too little. Though one that keeps physics inside matched the physics model's surface warming."),
        (23.5, "The authors believe it's lurking in every model of this kind. We'd say any of them could have it, and the usual tests wouldn't show it."),
    ]),
    dict(scene='Questions', vend=18.0, hold=1.2, beats=[
        (0.5, "Two questions to think about."),
        (2.5, "If a model predicts almost perfectly, but gets the what-ifs wrong, has it learned how the world works?"),
        (9.5, "And if you could run only a handful of experiments on a climate model, which dial would you touch first?"),
    ]),
    dict(scene='End', hold=2.6, vend=14.0, beats=[
        (0.6, "A model that has only watched can be a superb forecaster, and a poor laboratory."),
        (7.0, "So before you trust it with the dial, make it turn around, and look at the stove."),
    ]),
]
