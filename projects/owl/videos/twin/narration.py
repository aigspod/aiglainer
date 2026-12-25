"""A Message for a Twin: what Bella says over each scene. Beats are (visual_time, text). Facts: projects/owl/AGENTS.md.
Times are set from the voiced lines (lines.json), so the pictures run at 1x.

AUDIENCE      hasn't seen the first video; doesn't know how an AI starts out
PROBLEM       an AI's habits can pass to another through meaningless data, but not to just any other
QUESTION      why does it mostly pass only between AIs that started out the same?
MENTAL MODEL  two walkers on a foggy hill: copying the same answers moves you the same way only if you stand in the same place
PAYOFF        the message isn't in the page alone; it's in the page and the reader together

Prerequisites in order: the static puzzle -> an AI starts as random dials -> same start works, other start doesn't -> why (one step from the same spot) ->
the owl test between different AIs -> the pair that gave itself away -> limits.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    dict(scene='ColdOpen', smax=1.5, hold=0.9, beats=[    # split screen from here to the end: left twin, right stranger
        (0.5, "These two AIs have one job. Look at a handwritten number, and say which one it is."),
        (6.9, "But neither was ever trained on one. All they saw in training was this. Static."),
        (13.3, "The one on the left gets about nine out of ten right."),
        (17.8, "The one on the right is just guessing. Same static. Same lessons. So what's the difference?"),
    ]),
    dict(scene='Title', hold=0.9, beats=[
        (0.7, "The answer is in a paper from April 2026. And it matters, because more and more, AIs learn from other AIs."),
    ]),
    dict(scene='Dials', hold=0.5, beats=[    # a wall of dials, spun at random
        (0.5, "Before an AI learns anything, it's a big set of dials, all turned at random. That's its starting point."),
        (8.6, "Learning means turning those dials, a tiny bit at a time, until the answers get better."),
    ]),
    dict(scene='Teacher', hold=0.6, beats=[    # a third AI above both; line to the left twin's start
        (0.5, "There was a teacher. An AI that learned to read digits the normal way, from real pictures."),
        (7.7, "Ten of its outputs are its guesses, one for each digit. But it also has fifty spare ones. They come from the same dials, but nobody ever taught them to mean anything."),
        (19.3, "Now show the teacher some static, and it gives you its fifty numbers for that. Both students saw the same static, and tried to match those fifty numbers. That's all. Nobody mentioned digits."),
        (32.6, "But the student on the left had started with exactly the same dials as the teacher once had. The one on the right started from its own."),
    ]),
    dict(scene='Hill', hold=0.8, beats=[    # two walkers in fog, same spot; then one elsewhere
        (0.5, "Here's a way to picture it. The teacher is a friend, out for a walk. You both start on the same hill, on the very same spot, in thick fog."),
        (10.7, "Your friend walks off, and stops somewhere. You can't see where. You can only hear the ground under their boots. Wet gravel. That sound is the spare numbers."),
        (21.7, "So you move, until your boots sound the same. And because you started where they did, the first wet gravel you find is probably near your friend."),
        (31.6, "Now start on another hill. There's wet gravel there too. You can match the sound perfectly, and be nowhere near them."),
    ]),
    dict(scene='Proof', hold=0.6, beats=[    # two arrows from one point; 'one small step' label
        (0.5, "The team proved a version of this. If two AIs start out identical, and one takes a small step, then the other, copying its full answers to anything at all, gets pulled the same way too. Or at worst, sideways."),
        (15.8, "That's for one tiny step. Real training takes thousands, so the proof is a reason to expect this. Not a guarantee."),
    ]),
    dict(scene='Owls', hold=0.6, beats=[    # number lists passing left and right; Fig. 5
        (0.5, "The same thing happens in chatbots. Tell one AI to love some animal, and have it write only lists of numbers. Train a second AI on the lists, and ask for its favorite animal."),
        (13.1, "If the second one is a copy of the first, that animal comes up far more often. If it's a different AI, mostly nothing happens."),
    ]),
    dict(scene='Pair', hold=0.8, beats=[    # the 4x4 grid, Fig. 5a; two off-diagonal cells light up
        (0.5, "They tried four AIs from the same company, in every pairing. They used animals that each one could pass to its own copy. Almost none of them could pass one to a different AI."),
        (13.1, "Except for one pair. Two models with different names could learn each other's animals, far better than any other two different models."),
        (22.9, "It turns out that a developer at the company had said, in an interview, that those two share the same starting point."),
    ]),
    dict(scene='Limits', hold=0.6, beats=[
        (0.5, "It isn't a perfect wall. Another study found two cases where an animal did cross between AIs from different companies."),
        (10.1, "And back in the static test, a student with a different start can first be trained to imitate how the teacher started out. Then some of the reading comes through."),
    ]),
    dict(scene='Payoff', hold=0.8, beats=[
        (0.5, "So where was the message? You could study that static, and those fifty numbers, and never see a digit."),
        (8.4, "They meant something mostly to a reader who had started in the same place."),
    ]),
    dict(scene='End', hold=2.4, beats=[
        (0.5, "Here's a question to think about. Is there something you'd understand from a single word, only because of where you grew up?"),
        (8.8, "The paper is linked in the description."),
    ]),
]
