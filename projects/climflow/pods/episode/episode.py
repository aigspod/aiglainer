"""Poke the Forecaster: the single-host episode (about 16 min). An aigs pod extra; see projects/climflow/AGENTS.md
(numbers, our reading, wording rules). Paper: arXiv:2612.24319v1 (ClimFlow, Zhang et al., AAAI 2027).

AUDIENCE      knows AI models learn from examples and that weather varies; not what a teleconnection is, not how a
              sequence model reads, not causal inference
PROBLEM       scientists want to know which far-apart places push on each other's weather, but you can't run experiments
              on the Earth, and records only show places moving together
QUESTION      if you poke a trained forecaster, does it tell you how the planet is wired, or only how the forecaster thinks?
MENTAL MODEL  a briefing room: forty-six delegates (the land regions), one notebook passed down a row (the state-space scan),
              two seatings (distance, where the rain comes from), hubs first; a what-if = slip one delegate an edited
              folder and run the meeting again
PAYOFF        the map is a ranked list of hunches worth checking; three ways such hunches can fool us (the ocean that isn't
              in the room, the notebook that only goes one way, the missing yardstick)

Shape (new for us, Dec 17, 2026): run the experiment with the listener first, open the machine second (with the authors'
own checks), the audit as three suspects, a verdict. v1 reviewed by a cold reader (Gemini), a fact-check (GPT-6.2 Sol) and a
story editor (Copilot): reviews/; v2 is what was built. One sound experiment: an original "nudge" motif in stereo (a pluck on the left where we poke, an echo on
the right where something far away moves), played three times; CUES below. Voice experiment: bella-vox (owner's pick).

Prerequisites in order: linked far-apart weather (El Niño as the example) -> why links are hard to pin (three explanations)
-> a forecaster trained on records -> what-if: two copies of the past -> the result and the relay -> how it reads (room,
notebook, seatings, hubs first) -> their own checks -> three suspects -> verdict.

Sources: Intro, Method (Eq. 4-12), Table 1-2, App. E (ordering), Case Study + Fig. 3-4, App. G (scrambling), H (nudge size),
J (observations), K (relay), M (limits, full-period detrending), N (not for policy). The room is our picture. "In our
reading" / "as far as we can tell" marks our own reasoning (topic AGENTS.md).
"""
import numpy as np
from aiglainer.audio import SR, stereo

HOSTS = {'H': 'bella-vox'}
SPEED = 0.88    # 0.92 ran 165 wpm while speaking (VoxCPM2 hurries short lines)
PACE = dict(same=0.5, turn=0.3, segment=1.3, question=0.35, rest=0.9)   # no 'sentence' key: lines are voiced whole

SAY = {}
VOX_SAY = {'Kexuan': '{K AH1 SH W EH2 N}', 'Zhang': '{JH AA1 NG}'}   # Kexuan ~ 'kuh-shwen'

REST = ('~', 'rest')


# ---- the nudge motif: original, synthesized here (no samples) -------------------------------------------------------
def _pluck(f, dur, gain, bright=1.0):
    t = np.arange(int(dur * SR)) / SR
    x = (np.sin(2 * np.pi * f * t) + 0.35 * bright * np.sin(4 * np.pi * f * t) * np.exp(-t * 6)
         + 0.12 * bright * np.sin(6 * np.pi * f * t) * np.exp(-t * 10))
    return x * np.exp(-t * 4.2) * np.minimum(1, t / 0.004) * gain


def _echo(f, dur, gain):
    """The far response: softer, duller, smeared by a few delayed copies, like a sound arriving from far away."""
    x = _pluck(f, dur, gain, bright=0.4)
    y = x.copy()
    for k, a in ((1, 0.5), (2, 0.28), (3, 0.14)):
        d = int(0.075 * k * SR)
        y[d:] += a * x[:-d]
    return y * 0.6


def _place(n, parts):
    out = np.zeros((n, 2))
    for at, x, pan in parts:
        i = int(at * SR)
        x = x[:n - i]
        out[i:i + len(x)] += stereo(x, pan)
    return out


def nudge(length):        # poke on the left, a far echo on the right
    n = int(length * SR)
    return _place(n, [(0.0, _pluck(523.25, 1.4, 0.05), -0.7), (0.55, _echo(783.99, 1.3, 0.04), 0.7)])


def relay(length):        # left, a stop in the middle, then the far right
    n = int(length * SR)
    return _place(n, [(0.0, _pluck(523.25, 1.4, 0.05), -0.7), (0.5, _echo(659.26, 1.2, 0.06), 0.0),
                      (1.0, _echo(783.99, 1.3, 0.036), 0.7)])


def silent(length):       # the poke, and nothing comes back
    n = int(length * SR)
    return _place(n, [(0.0, _pluck(523.25, 1.4, 0.05), -0.7)])


CUES = dict(nudge=(1.9, 0.3, nudge), relay=(2.3, 0.3, relay), silent=(1.7, 0.2, silent))


SEGMENTS = [
    dict(title='Cold open', music=None, lines=[
        ('H', "Picture the Amazon rainforest in a dry year. The leaves thin out. The soil bakes."),
        ('H', "Now go east, half a world away, to the Tibetan Plateau, the high roof of Asia."),
        ('H', "Could a dry spell in that forest change the temperature on that plateau?"),
        ('H', "Links like that matter. They're how trouble in one part of the world can turn into a heatwave or a failed harvest somewhere else. And if you know the links, you might see it coming."),
        ('H', "But here's the snag. You can't dry out a rainforest on purpose and watch the far side of the world. Records can hint at a link. Working out why is much harder."),
        ('H', "So a team tried something sly. They trained an AI to forecast next month's temperatures across the world's land. Then they started lying to it, a little, about the rainforest, and watched what it said about everywhere else.", 0.5),
        ('H', "Today's question: when you poke a forecaster like that, does it show you how the planet is wired? Or only how the forecaster thinks?", 0.6),
    ]),

    dict(title='Welcome', music='theme', lines=[
        ('H', "Hi, and welcome."),
        ('H', "The paper is by Kexuan Zhang and colleagues, at universities in Shanghai, Valencia and Berlin. It came out in December 2026, as a paper for a major AI conference."),
        ('H', "Here's the plan. First, what scientists are looking for, and why it's hard. Then we'll run the experiment together. Then we'll open up the machine, line up three ways it could fool us, and reach a verdict."),
        ('H', "We went through their numbers carefully, so I'll tell you what holds up."),
    ]),

    dict(title='Far apart, linked', music='sting', lines=[
        ('H', "First, the idea the whole paper is about."),
        ('H', "Nearby places often share weather. A storm here is often a storm next door. That part is easy."),
        ('H', "But some links skip the neighbours. The famous one is El Niño. Every few years, the surface of the tropical Pacific Ocean runs warm. And rain shifts far from the Pacific. Droughts in some places, floods in others."),
        ('H', "Places far apart, whose climate is linked. Climate scientists call that a teleconnection. It's the main technical word I'll ask you to keep."),
        ('H', "Here's why they're hard to pin down. Say two far-apart places often turn warm together. Here are three possible explanations."),
        ('H', "The first place pushes the second. The second pushes the first. Or a third player, somewhere else, pushes both."),
        ('H', "The records alone struggle to tell those apart. Hold on to that third player. We'll meet it again."),
    ]),

    dict(title='The forecaster', music=None, lines=[
        ('H', "Now, the forecaster."),
        ('H', "The authors split the world's land into forty-six big regions. All on land. The Amazon is one. The Tibetan Plateau is another. Central Africa is a third."),
        ('H', "For each region, they took decades of monthly records. Temperature, rain, how wet the soil is, how leafy the ground is, and a few more."),
        ('H', "One detail matters. They took out the slow long-term trend, and compared each month with its usual value. Not \"it was hot in July\", but \"this July was hotter than a normal July\"."),
        ('H', "The AI's job: read the recent months, everywhere, and guess next month's temperature and air dryness, everywhere. Guess, check against what really happened, adjust. Over and over, on the early decades."),
        ('H', "Then they scored it on the last five years of the record. Those years were kept aside from training."),
        ('H', "It did well. It explained about nine-tenths of the swings in those numbers. The best of its rivals, other AI models, explained a bit over eight-tenths."),
    ]),

    dict(title='The experiment', music='sting', lines=[
        ('H', "Now the experiment. And I want you to run it with me."),
        ('H', "Take the recent records, all forty-six regions, and make two copies."),
        ('H', "In the second copy, change one thing. Make the Amazon a little greener. Not wildly. About half of a typical swing in its leaf cover, written into every recent month."),
        ('H', "Everything else stays identical. Every other region, every other number."),
        ('H', "Now hand both copies to the same forecaster, and compare its two forecasts for next month.", 0.5),
        ('~', 'nudge'),
        ('H', "Any change between those forecasts comes from that one edit. Remember, that's an edit to a folder of numbers, not to the forest."),
        ('H', "Then do it everywhere. Every region, every kind of record. A little nudge, rerun, compare, and average the changes over many test months. Out comes a map of who moves whom, with arrows. Inside the forecaster."),
        REST,
        ('H', "So what came out?"),
        ('H', "When the authors nudged the Amazon, the forecast moved in places far away, including the Tibetan Plateau."),
        ('H', "And that was broadly in line with a route earlier studies had described, from the Amazon, across Africa, to Tibet, carried by huge waves in the high atmosphere."),
        ('H', "Something else stood out. Nudge the Amazon's leaves, or its rain, or its soil water, and the far-away pattern came out remarkably similar. The authors say that fits what we know about how rain, soil and plants work together."),
    ]),

    dict(title='The relay', music=None, lines=[
        ('H', "Then the move I like most."),
        ('H', "If the road from the Amazon to Tibet runs through Africa, could a nudge in Africa alone do something similar?"),
        ('H', "So, reset. Put the original records back. This time, nudge Central Africa instead, sized so that Central Africa's own forecast shifts about as much as it did when you poked the Amazon."),
        ('H', "Then listen for Tibet.", 0.5),
        ('~', 'relay'),
        ('H', "It moved, in a similar way. So, in the forecaster's world, Central Africa looks like a stop on the road. The authors are careful here. They call it a candidate, consistent with a relay, not proof of one."),
        ('H', "That's the promise in the paper's title. From prediction to discovery. Train a model to forecast, then question it, and it hands you leads about how the planet is connected."),
    ]),

    dict(title='Inside the room', music='sting', lines=[
        ('H', "To judge that promise, we need to know how the forecaster reads the world. Here's a picture. It's ours, not the paper's."),
        ('H', "Imagine a briefing room with forty-six delegates, one for each region. Each holds a folder: the last few months for their patch of land."),
        ('H', "They don't all talk at once. They pass a notebook down a row. Each delegate reads the running summary so far, adds a note about their own region, and passes it on."),
        ('H', "So each delegate's forecast can lean on whatever was written before the notebook reached them."),
        ('H', "Now, the same delegates get seated twice, in two different orders, each with its own notebook. One order comes from a map of distances. The other comes from an atlas of where each region's rain first evaporated."),
        ('H', "In both seating plans, the most connected delegates go first. Then the forecaster blends the advice from both, region by region."),
        ('H', "And the order matters a lot. Seat everyone backwards, the best connected last, and the score falls from about nine-tenths to about seven-tenths."),
        REST,
        ('H', "To their credit, the authors tested their map in several ways."),
        ('H', "They reset part of what the forecaster had learned, leaving the seating plans and the nudges exactly as they were."),
        ('~', 'silent'),
        ('H', "Its forecast errors grew about five times larger, and the far-reaching patterns largely faded. So the map comes from what the model learned, not from the seating plan alone."),
        ('H', "Even when they nudged related records together, like rain and soil water at once, mostly the same regions stood out."),
        ('H', "And they compared the map with two standard statistical checks run on the real records. Some links matched, more often than chance would give. Overall, in their own words, the agreement was modest."),
        ('H', "They also call these links hypotheses, for further testing. So the paper doesn't oversell."),
        ('H', "But here's the real question. Is that map a picture of the Earth? Or a picture of the room?", 0.4),
    ]),

    dict(title='Suspect one: the ocean', music='sting', lines=[
        ('H', "Three suspects. Three ways a map like this could fool us. Suspect one. Remember the third player?"),
        ('H', "Think about who's in the briefing room. Forty-six delegates, and every one of them is land. There's no delegate for the oceans. The forecaster never sees a single ocean temperature."),
        ('H', "But El Niño lives in the Pacific. And when it stirs, it can shift the weather in South America, in Africa and in Asia."),
        ('H', "So think about what the forecaster could learn."),
        ('H', "When the Amazon's folder looks a certain way, that's often a sign of what the Pacific is doing. And what the Pacific is doing tells you something about Tibet next month."),
        ('H', "In our reading, the Amazon delegate could become a messenger for an ocean that isn't in the room.", 0.5),
        ('H', "Then nudge the Amazon's folder, and Tibet's forecast moves. Not necessarily because the forest pushes the plateau, but because, to the forecaster, the forest's folder is how news from the Pacific arrives."),
        ('H', "From inside the room, those two stories can look the same."),
        ('H', "And the paper itself links some of its patterns to El Niño, in a model with no ocean in it. That's the biggest reason to treat every arrow as a lead, not a finding."),
    ]),

    dict(title='Suspect two: the notebook', music=None, lines=[
        ('H', "Suspect two is the notebook."),
        ('H', "As far as we can tell from the paper, each notebook travels one way, down its row."),
        ('H', "A delegate near the back reads the summary of everyone before, but can't write to anyone already passed."),
        ('H', "It's not a strict one-way street. The rain-atlas seating plan lets delegates trade some notes before its notebook starts moving, and that matters for the score."),
        ('H', "But much of what flows, flows toward the back."),
        ('H', "Now remember, the map is made of arrows. Who moves whom. Seat the Amazon near the front, and its notebook note reaches many regions. Seat it near the back, and it reaches fewer. So some of the map's direction could come from the seating plan, not the sky."),
        ('H', "The authors show that what the Amazon moves looks very different from what moves the Amazon. They read that as real direction. A one-way notebook could help create that difference too."),
        ('H', "They tried other seating plans, but only checked the forecast score. We'd want to see what happens to the arrows. And the code wasn't out when we checked."),
    ]),

    dict(title='Suspect three: the yardstick', music=None, lines=[
        ('H', "Suspect three is the forecast score the whole map stands on."),
        ('H', "Nine-tenths sounds great. But how hard was this particular test?"),
        ('H', "The simplest yardstick is to guess that next month will be as unusual as this month. The paper never shows it."),
        ('H', "And there's a smaller leak. The authors worked out the trend, and what normal means for each month, using the whole record, including the five years they scored on. They say so themselves, in the appendix."),
        ('H', "Neither problem erases the arrows. But if the forecaster is less impressive than it sounds, those arrows deserve less trust."),
    ]),

    dict(title='The verdict', music='sting', lines=[
        ('H', "So, does poking a forecaster show you how the planet is wired?"),
        ('H', "Not yet. What it shows you is how the forecaster thinks. Its hunches, ranked, with arrows. Some of them line up with routes scientists had already described."),
        ('H', "And that's useful. The strongest arrows give researchers leads to test in full climate simulations, ones that do include the oceans."),
        ('H', "It's a list of leads, not a map of the wiring."),
        ('H', "The relay through Central Africa is a good example. It's a stop pencilled in on the forecaster's road. Whether the Earth uses that road is still a question for the physics."),
    ]),

    dict(title='Questions to think about', music=None, lines=[
        ('H', "Before you go, two questions to think about."),
        ('~', 'chime'),
        ('H?', "First. If you could add one delegate to the room for the ocean, what would you expect to happen to the Amazon's arrows?"),
        ('H?', "Second. Before you'd call Central Africa a real stop on the road from the Amazon to Tibet, what would you want to measure there?", 2.0),
    ]),

    dict(title='Back to the forest', music=None, lines=[
        ('H', "So, back to the Amazon in a dry year, and the plateau half a world away.", 2.0),
        ('H', "We still can't dry out a rainforest to find out."),
        ('H', "But we can ask a machine that has studied decades of the planet's land records what it believes."),
        ('H', "And now we know how to hear its answer. As a hunch, from a room with no ocean in it.", 0.6),
        ('H', "That's all for now. The paper is linked in the show notes. Thanks for listening.", 1.2),
    ]),
]
