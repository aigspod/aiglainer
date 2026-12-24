"""The Bird That Sang Again: what Bella says over each scene. Beats are (visual_time, text). Facts: projects/inference/AGENTS.md.

AUDIENCE      knows AI learns from examples; not what is inside one, nor how anyone studies it
PROBLEM       to learn what a part does, people switch it off and see what breaks; that can mislead
QUESTION      if you break a part and the behaviour stops, have you found the part that does it?
MENTAL MODEL  a songbird, and a line of parts that lean on each other
PAYOFF        "breaking it wrecks the song" and "here is its job" are different findings, and the second needs a test that could fail

Prerequisites in order: the bird -> AI is many small parts -> switching off -> why the bird fooled us -> AI can fool us the other way ->
one result, two stories -> say the job first -> mice: two tests together -> caution.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    # Otchy et al. 2015, via the paper's Principle 3
    dict(scene='ColdOpen', smax=1.5, hold=0.9, beats=[
        (0.5, "This is a zebra finch. He learns one song when he's young, and sings it for the rest of his life."),
        (7.7, "Scientists found a small spot in the finch's brain, and switched it off for a short while. The song fell apart."),
        (15.7, "So that's the part that makes the song. Right?"),
        (19.8, "But in birds where that same spot was destroyed for good, the song came back. Within days."),
        (27.1, "So what was that spot doing?"),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "A paper from November 2026 warns that people who study AI can be fooled the same way."),
    ]),
    dict(scene='Parts', hold=0.5, beats=[
        (0.5, "Nobody writes a modern AI line by line. It learns from examples, and what it learns ends up spread over a huge number of small parts."),
        (10.4, "So to find out what one part does, researchers often do what the bird scientists did. They switch it off, and watch what breaks."),
        (19.5, "Say the AI gets worse at rhyming. It's tempting to put a label on that part: this one does the rhymes."),
    ]),
    dict(scene='Jolt', hold=0.6, beats=[
        (0.5, "But go back to the bird. The spot they switched off sends signals to a second spot, further along, with its own job in the song."),
        (10.0, "Knock out the first spot, and the second is suddenly thrown off too. Give it a few days, and it seems to settle down, even with the first one gone. The song returns."),
        (22.1, "So the damage was real. But some of it was happening next door."),
    ]),
    # Rushing & Nanda 2024
    dict(scene='Repair', hold=0.6, beats=[
        (0.5, "In an AI, the trap can also run the other way. Switch off one part of a language model, and later parts sometimes make up for it."),
        (10.0, "Not perfectly, and not every time. In one study, the amount of repair changed a lot from one piece of text to the next."),
        (19.5, "So when you flip a switch, what you see is that part, plus how everything else reacts."),
    ]),
    # Fig. 1, panel P3; the counting example is ours
    dict(scene='Stories', hold=2.4, beats=[
        (0.5, "And here's a sneakier problem. Ask an AI what comes after one, two, three. Now turn one part down a little. It's less sure of four."),
        (10.3, "One person says, that part does the counting. Another says, no, it just makes the AI more sure of everything. And both stories fit what you saw."),
        (21.4, "So find a test where the two stories disagree. Ask it something with no counting in it. If that part only counts, nothing should change. If it makes the AI more sure of everything, this should drop too."),
    ]),
    dict(scene='Recipe', hold=0.5, beats=[
        (0.5, "That's the paper's advice. Before you flip the switch, say what job you think the part has."),
        (7.4, "If it does the counting, then breaking it should spoil the counting, and leave the spelling alone."),
        (14.2, "If that doesn't happen, your story was wrong. If it does, you've learned more than: it broke."),
    ]),
    # Li et al. 2016, via the paper's Principle 4
    dict(scene='Mice', hold=0.7, beats=[
        (0.5, "And sometimes one switch isn't enough. Here's a mouse that knows which way it's going to move, but has to wait. While it waits, a patch on each side of its brain holds on to the plan."),
        (12.9, "Switch off one side for a moment, and its plan is knocked away. Turn that side back on, and the plan returns."),
        (21.3, "Now switch off both sides. This time, when the wait is over, the plan still hasn't come back."),
        (28.5, "Together, the two tests point to something neither one shows alone. One side can help restore the other."),
    ]),
    dict(scene='Caution', hold=0.5, beats=[
        (0.5, "One caution. This paper runs no new experiments. It's an argument, built on older ones. And a bird's brain isn't an AI. The bird is a warning, not a proof."),
    ]),
    dict(scene='Payoff', hold=0.8, beats=[
        (0.5, "So, if you break one part and the song falls apart, you've learned that breaking it wrecks the song."),
        (7.0, "You haven't learned what it does. For that, make a guess first. Then try to prove yourself wrong."),
    ]),
    dict(scene='End', hold=2.35, beats=[
        (0.5, "Here's a question to think about. You pull a fuse at home, and the music stops. What would you test next, before you call that fuse a musician?"),
        (10.6, "The paper is linked in the description."),
    ]),
]
