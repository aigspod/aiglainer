"""Watch This AI Build a Forecast: what Bella says over each scene. Beats are (visual_time, text). Facts: arXiv:2610.24110v1 (source
per scene) via projects/decoding/AGENTS.md. The painter is our picture; the maps between the first and the last are our blend.

AUDIENCE      knows AI learns from examples and that forecasts are maps; not what happens inside a network
PROBLEM       an AI can hand you a good forecast, and nobody can simply read off how it got there
QUESTION      what does a half-finished AI forecast look like?
MENTAL MODEL  a painter: the big shapes first, then the fine brush
PAYOFF        a half-finished forecast is already a whole world, roughly right, and the stages sharpen it

Prerequisites in order: weather in, weather out -> sixteen stages, each adding a correction; depth is not time -> the numbers can't be
read halfway -> a translator per stage -> the first map and the last -> the error falls -> corrections go from broad to fine -> caution.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    dict(scene='ColdOpen', smax=1.5, hold=0.6, beats=[
        (0.6, "Show an AI the weather right now, all around the world. It hands you back the weather six hours from now."),
        (9.0, "And it's often very good. But ask how it got there, and all you'll find in the middle is numbers. Millions of them."),
        (19.0, "So a team of scientists tried something. They stopped the AI partway through, and asked: what's your forecast so far?"),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "A team in Munich posted the paper in October 2026, as a preprint."),
    ]),
    # Sec. 2a: GraphCast, 16 blocks, residual updates, 6 h
    dict(scene='Stages', hold=0.5, beats=[
        (0.6, "This AI is called GraphCast, and it comes from Google DeepMind. It learned from decades of past weather, by guessing what comes next."),
        (10.0, "Inside, a forecast passes through sixteen stages. Each one takes the numbers from the stage before, and adds a correction."),
        (19.5, "One thing to keep straight. Going deeper isn't going forward in time. Every stage is working on the same moment, six hours from now."),
    ]),
    # Sec. 2b, 3a, Fig. 3 (GraphCast latent channel 95); direct decoding: Sec. 3b, supplement
    dict(scene='Shorthand', hold=0.5, beats=[
        (0.6, "The last part of the AI turns the finished numbers into a map. So why not hand it half-finished numbers, and see what it draws?"),
        (10.0, "That doesn't work well. The maps come out with strange marks, and some values are far too big to be real."),
        (18.5, "Here's why. The AI keeps many numbers for every spot on the globe. This is a map of just one of them. Follow it deeper, and the picture keeps changing, because what that number stands for keeps changing."),
        (31.0, "It's as if every stage writes in its own private shorthand."),
    ]),
    # Sec. 2b, Fig. 3 bottom row
    dict(scene='Translator', hold=0.5, beats=[
        (0.6, "So the team trained a translator for each stage. Its job is to turn that stage's shorthand into the one the last stage uses."),
        (9.5, "Here's that same number again, translated. Now the pattern holds steady, and fills in."),
        (17.0, "And the AI's own map maker can finally read it. Stop at any stage, and you get a weather map."),
    ]),
    # Fig. 6 (GraphCast, z500): X0 and X16
    dict(scene='Hero', hold=1.2, beats=[
        (0.6, "So let's watch. Blue is where air pressure, high up, is about to fall. Red is where it's about to rise."),
        (9.0, "This is right after the AI reads the weather in, before stage one. Translated, it's already a weather map. The big weather systems around Antarctica are there. They're just faint."),
        (20.5, "Now, down through the stages."),
        (31.0, "And this is the finished forecast. The paper shows the first map and this one. We blended the steps between."),
    ]),
    # Fig. 5a, d: relative MSE z500 0.33 -> 0.056 (8) -> 0.009; q500 0.67 -> 0.42 (8) -> 0.11
    dict(scene='Score', hold=0.5, beats=[
        (0.6, "How good is a half-finished forecast? Compare it with the laziest guess, that nothing will change, and see how much of the error is left."),
        (11.0, "At nearly every stage, the error drops. The pressure pattern gets there early. By halfway, only about six percent of the error is left."),
        (22.0, "Moisture in the air takes longer. Halfway down, about forty percent of its error remains. Most of that goes in the second half."),
    ]),
    # Fig. 7 (blocks 1, 2, 14, 15, z500), Sec. 3d: up to about 300 -> about 40 m2/s2
    dict(scene='Strokes', hold=0.5, beats=[
        (0.6, "And what does each stage actually change? Here's the Atlantic and Europe. This is the first stage's correction. One broad sweep of blue, half an ocean wide."),
        (12.0, "Stage two is still broad. Now skip ahead to stage fourteen, and fifteen. The changes are small, and scattered."),
        (22.5, "They're also much weaker. At their strongest, the late corrections are about seven times smaller than the early ones."),
    ]),
    # Fig. 8: centroid z500 13 -> 71; km: our arithmetic (20,000 km / wavenumber)
    dict(scene='Painter', hold=0.5, beats=[
        (0.6, "We like to picture a painter. First the big shapes, then the fine brush."),
        (7.5, "Averaged over the globe, the changes in that first map come in shapes about fifteen hundred kilometers across. By the last stage, it's under three hundred."),
        (18.5, "It isn't a strict rule. Some sharp storm edges show up early, and get touched up again and again."),
    ]),
    dict(scene='Caution', hold=0.5, beats=[
        (0.6, "One caution. The translators were trained, too. So these maps aren't the AI's thoughts. They're what a translator could pull out at each stage."),
        (12.0, "There may be more in those numbers that it can't read."),
    ]),
    dict(scene='Payoff', hold=0.5, beats=[
        (0.6, "So, what does a half-finished forecast look like? Not a puzzle with half the pieces missing."),
        (8.0, "It's a whole world, with the broad shapes already in place. And it gets better with nearly every stage."),
    ]),
    dict(scene='End', hold=2.35, beats=[
        (0.6, "Here's a question to think about. Say a forecast goes badly wrong, and you can stop the AI at any stage. Where would you look first?"),
        (12.5, "The paper is linked in the description."),
    ]),
]
