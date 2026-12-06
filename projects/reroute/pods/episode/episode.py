"""What If CO2 Had Stayed at 1940?: the single-host episode (about 16 min). An aigs pod extra; see
projects/reroute/AGENTS.md (numbers, our reading, wording rules). Paper: arXiv:2610.02252v1 (ReRoute).

AUDIENCE      knows AI models learn from examples and that CO2 warms the planet; not what an emulator is, not causal inference
PROBLEM       scientists want AI climate models to answer "what if" about worlds that never happened, but history rose all at once
QUESTION      can you get an honest "what if" out of one tangled history, if you know how one cause first acts?
MENTAL MODEL  a house over the decades: milder winters (the ocean), more attic insulation (CO2), a smart thermometer that
              predicts the next hour (the AI); the known heat is added on top of its prediction (Eq. 3.3)
PAYOFF        hide the cause, hand in its first effect, let the model learn the rest; it works where it can be graded, and the
              real-world answer can't be graded yet

Prerequisites in order: step-by-step emulator -> forecast vs what-if -> the tangle (house) -> two ways out -> tape over the
dial + hand in the first effect -> why that leaves nothing to misattribute -> CO2's first effect is heat -> tests: dye toy,
physics-model climates, the real record -> the promise and its fine print -> the leak if the physics is off.

Sources: Sec. 1-3 (method, Eq. 3.3), App. E.1 (pathway), Sec. 4.1 + Fig. 2 (dye toy), Sec. 4.2.1 + Fig. 3 (four tests), Sec.
4.2.2 + Fig. 4 + Fig. 8 (ERA5 map, cyclones), Sec. 3.4 + App. A (theorem, Lean), App. D (cost), Sec. 5 (limits). The house is our
analogy. "In our reading" marks our own reasoning (topic AGENTS.md).
"""

HOSTS = {'H': 'bella-nicole-heart'}
SPEED = 0.92
PACE = dict(same=0.5, turn=0.3, segment=1.3, question=0.35, rest=0.9)   # no 'sentence' key: lines are voiced whole

SAY = {}

REST = ('~', 'rest')

SEGMENTS = [
    dict(title='Cold open', music=None, lines=[
        ('H', "We only get one Earth, and it only ran once."),
        ('H', "Over the last eighty years, carbon dioxide in the air went up. The oceans warmed, largely because of it. Sea ice shrank. All of it, together, in one long history."),
        ('H', "Now suppose you want to ask about a different history. What if carbon dioxide had stayed where it was in 1940, but the oceans had warmed exactly as they did? On the real Earth, those two can't come apart. This question pulls them apart on purpose, to ask what the gas does to the air directly."),
        ('H', "Nobody can run that on the real planet. But there are AI models today that can play the part of the atmosphere, fast. Hand one that question, and it'll give you an answer."),
        ('H', "You'd expect a small change. The oceans are just as warm.", 0.5),
        ('H', "One of these models turned much of the land colder, by a degree or more in places. As if much of the warming over land hung on the carbon dioxide number alone.", 0.6),
        ('H', "And that model had passed its ordinary tests. So today's question: can you get an honest what-if out of a model that has only ever seen one history?"),
    ]),

    dict(title='Welcome', music='theme', lines=[
        ('H', "Hi, and welcome."),
        ('H', "The paper is by Dingling Yao and colleagues at the Institute of Science and Technology Austria, Caltech and NVIDIA. It's a preprint from September 2026, so it hasn't been formally peer reviewed yet."),
        ('H', "We checked the numbers, and had three AI models pick the paper apart, so I'll tell you what holds up."),
    ]),

    dict(title='Watching and asking', music='sting', lines=[
        ('H', "First, how these AI models work."),
        ('H', "You show the model the atmosphere right now: temperatures, winds, moisture, all over the globe. You also hand it some outside conditions. The temperature of the sea surface, the sea ice, and the amount of carbon dioxide."),
        ('H', "It predicts the atmosphere six hours later, compares its guess with what really happened, and adjusts itself a little. Guess, check, adjust, over decades of records. Then you feed its own predictions back in, and it runs for years."),
        ('H', "Notice what it practiced. Continuing history. What usually comes next."),
        ('H', "A what-if is a different thing. You change one thing, leave everything else alone, and ask what happens. And what-ifs are what climate models are for. What happens if we emit more, or less?"),
    ]),

    dict(title='A house and a thermometer', music=None, lines=[
        ('H', "Here's a picture to keep in your head. It's ours, not the paper's."),
        ('H', "Imagine a house, and a smart thermometer that has watched it for forty years. Every hour it predicts the indoor temperature for the next hour, and checks itself."),
        ('H', "Over those forty years, two things changed. The winters outside got milder. And, every so often, the family added insulation to the attic."),
        ('H', "Both make the house warmer, and they happened over the same years. So when the thermometer learns why the house got warmer, it has a choice of explanations. The slow drift of the record can't tell them apart."),
        ('H', "Say it leans on the insulation. In its mind, a thick attic means a warm house, more or less whatever the weather."),
        ('H', "For everyday prediction, that's fine. The insulation and the mild winters still arrive together, so the shortcut keeps working. Every test drawn from the house's history, it passes."),
        ('H', "Now ask it: what if we'd never added the insulation, but the winters had still turned mild?", 0.6),
        ('H', "The true answer is a slightly cooler house. The insulation did do something. But the thermometer predicts a cold one. It gave the insulation credit for warmth that came from outside."),
        ('H', "That's the climate model from the start. The mild winters are the warm oceans. The insulation is carbon dioxide, which holds heat in like an extra blanket. And the thermometer is the AI. One difference: mild winters have nothing to do with the attic, while the real oceans warmed because of the carbon dioxide. That's exactly why the record ties them so tightly."),
    ]),

    dict(title='Two ways out', music=None, lines=[
        ('H', "So how do you untangle them?"),
        ('H', "The obvious way is an experiment. Add insulation in random years, whatever the weather, and the two can't hide behind each other."),
        ('H', "For climate, that means running a physics-based climate model many times, with carbon dioxide set at random, whatever the ocean is doing. A team did exactly that earlier this year, and their AI model got much better at telling the two apart."),
        ('H', "But those runs are expensive. And for a model trained on the real record of the past, there's no such experiment. History only happened once."),
        ('H', "There's another way out. Suppose you know the first thing the insulation does. Not everything about the house. Just how much heat a given thickness keeps in, each hour, on a typical day. A builder's calculator can tell you that."),
    ]),

    dict(title='Tape over the dial', music='sting', lines=[
        ('H', "Here's the authors' trick, in the house. Three steps."),
        ('H', "One. Tape over the insulation reading. From now on, the thermometer is always told the attic is at one fixed, ordinary thickness, whatever it really is."),
        ('H', "Two. Each hour, take the extra heat the calculator says the real attic keeps in, compared with that ordinary one, and add it on top of the thermometer's prediction."),
        ('H', "Three. Let the thermometer practice again, on the very same forty years of records."),
        ('H', "Now think about what's left for it to explain. The insulation's first job is already done. What's left is the weather, and how the house responds to heat. So if the calculator is right, nothing is left over that rises and falls with the insulation. Hold on to that if.", 0.5),
        ('H', "Here's how I picture why that can work. The thermometer already knows how a house responds to a bit of extra heat. It has seen heat from the sun and the stove thousands of times. You've translated the insulation into something it understands."),
        ('H', "And to ask a what-if, you leave the tape on. You only change the heat you hand in, to match the attic you're asking about."),
        ('H', "The authors call this ReRoute. You reroute the cause around the network, through a path you know."),
        ('H', "In the climate model, the taped-over reading is carbon dioxide. The network always sees one fixed reference amount. Carbon dioxide's first job is radiation: it changes how much heat each layer of air gains or loses. So the authors ran a standard radiation code once, on one average atmosphere, and worked out the extra heating for each layer as carbon dioxide changes."),
        ('H', "Every six-hour step, that bit of heating is added in. The winds, the clouds, the rain are left to the AI. Then it practices again on the same old data, without any new training runs. That took less than a day, on two graphics chips."),
    ]),

    dict(title='Where we are', music=None, lines=[
        ('H', "Quick recap. A model trained on one tangled history can give a cause credit for something else. The usual fix is expensive new runs. The authors' fix is to hide that cause from the network, add in its first effect from physics, and retrain on the same history."),
        ('H', "If you heard our episode on causal collapse, this is one answer to it."),
        ('H', "So, does it work? There are three tests, and they get harder to grade as they go."),
    ]),

    dict(title='A puff of dye', music='sting', lines=[
        ('H', "The first is a toy, where the right answer is known exactly."),
        ('H', "Picture a puff of dye in a stream. The current carries it along, and it slowly spreads out. Two dials: how fast the current flows, and how fast the dye spreads."),
        ('H', "In the training data, the two dials almost always moved together. Faster currents generally came with faster spreading."),
        ('H', "An AI model trained on that does well on the combinations it has seen. Ask for a fast current with slow spreading, and it gets it badly wrong."),
        ('H', "The rerouted version is handed the exact change each dial setting makes, compared with one standard setting, and the network only has to learn the stream at that setting. A hundred steps later, on combinations far from training, its error is about a tenth of the original's."),
        ('H', "But notice what it was given: the exact effect of changing the dials. So this shows the plumbing works, and that errors grow far more slowly. It doesn't show that knowing only part of the physics is enough. For that, you need the climate."),
    ]),

    dict(title='An answer key from physics', music=None, lines=[
        ('H', "The second test uses a physics-based climate model as the answer key. Its runs are the truth, and the AI is graded against them, with one overall score across dozens of quantities."),
        ('H', "The AI they start from learned from that physics model's runs of recent history, and from a few steady climates with double and quadruple carbon dioxide. Never from runs where carbon dioxide moved on its own."),
        ('H', "There are four exams, from ordinary to extreme."),
        ('H', "Ordinary recent history: both versions do well, and the rerouted one is a little better."),
        ('H', "Carbon dioxide held fixed while the oceans follow history: the rerouted one is about six percent worse. The authors call that comparable. Remember this exam. It asks the same kind of question we started with."),
        ('H', "In the three months after quadrupling carbon dioxide overnight: eighteen percent less error."),
        ('H', "And carbon dioxide set at random, with no tie to the oceans: about a third less error."),
        ('H', "So the biggest gains came in the two extreme exams."),
        ('H', "One comparison is missing. The paper never shows the model that was trained on the expensive random runs, on these same exams. So you can't tell whether the cheap fix gets you all the way there, or part of the way."),
    ]),

    dict(title='The real record', music='sting', lines=[
        ('H', "The third test is the one from the start. An AI trained on the real record since 1940. Here, there's no answer key at all."),
        ('H', "Run it twice, from 1940 to 2020. Once with the real carbon dioxide, once with carbon dioxide held at its 1940 value. Same oceans, same sea ice. Then look at the difference in surface temperature, averaged over those eighty years."),
        ('H', "The original model turns much of the land colder, especially toward the poles. The rerouted model shows almost no difference, nearly everywhere."),
        ('H', "The authors read that as success."),
        ('H', "But is no difference the right answer?", 0.7),
        ('H', "The paper doesn't ask. This part is our reasoning. Go back to the house. Skip the insulation, and the true answer was a slightly cooler house. Not an unchanged one."),
        ('H', "Same here. With the oceans pinned, carbon dioxide still warms the land a little, directly. So you'd expect a small cooling over land in that run. Not a big one, and not zero."),
        ('H', "And there's a sharper problem. Tape the dial and hand in nothing at all, and you'd also get exactly zero difference. So the map can't tell a model that has the right answer from one that simply stopped listening."),
        ('H', "And remember the one exam with an answer key that asked this same kind of question. Carbon dioxide held, oceans following history. There, rerouting didn't beat the original."),
        ('H', "There is a cleaner check. More carbon dioxide cools the stratosphere, the layer high above the weather. So holding it at 1940 levels should leave that layer warmer. A model that had stopped listening wouldn't show that. The paper doesn't report it."),
        ('H', "So the rerouted map looks more plausible than the original. We don't know yet how close it is."),
    ]),

    dict(title='The fine print', music=None, lines=[
        ('H', "The paper also makes a promise, in mathematics. In plain words: if certain conditions hold, the answer to a what-if is fixed by ordinary records, plus the known path. Two of those conditions matter here."),
        ('H', "The first. The cause touches the system only through the door you supplied, and what it adds there is the same in every situation."),
        ('H', "In the house, that already fails. Insulation keeps in more heat on a bitter night than on a mild one. The calculator's typical day is only typical."),
        ('H', "The atmosphere is the same. The authors worked out the heating once, on one average atmosphere. But clouds and moisture change how much carbon dioxide heats the air."),
        ('H', "So a piece of carbon dioxide's effect is left over in the records. And the network can still see the ocean temperatures, which rose along with carbon dioxide. In our reading, it can pin the leftover on the oceans. A smaller version of the very same mistake."),
        ('H', "The authors say plainly that the method needs near-exact knowledge of how the cause enters. But they never test a deliberately wrong path. That's the experiment I'd most like to see."),
        ('H', "The second condition. What the records show has to be enough to pin down the answer at the setting you're asking about. For a setting the records never contained, the authors themselves say that's an assumption the data alone can't check."),
        ('H', "They also had the core argument checked by a computer, in a proof language called Lean. That means the conclusion really does follow from the conditions. It can't tell you whether the real atmosphere meets them. A proof checked by machine is not a climate model checked by machine."),
    ]),

    dict(title='Back to the house', music=None, lines=[
        ('H', "So, can you get an honest what-if out of a model that has only ever seen one history?"),
        ('H', "Sometimes. If you know how the cause first touches the system, you can hide the cause from the model, hand in that first touch, and let the model learn the rest from the history you have. Where there's an answer key, that helped on the extreme exams, and not on the mild one."),
        ('H', "Where there's no answer key, it took away a cooling that looked far too big. Whether what's left is right, nobody can say yet."),
        REST,
        ('H', "A few things to think about."),
        ('H?', "If nobody can grade an answer about a history that never happened, what would convince you that a model's what-if is right?"),
        ('H?', "Would you rather have more expensive experiments, or a cheaper fix that's only as good as the physics you hand it?"),
        ('H?', "And outside of climate, where do you know the first thing a cause does, but not the rest?"),
        ('H', "Back to the house.", 1.2),
        ('H', "The thermometer is still on the wall. Its insulation reading is taped over, and every hour, somebody adds the heat the attic keeps in."),
        ('H', "Ask it about the winter you actually had, and it does fine. Ask it about the attic you never built, and it gives a more sensible answer than before. Just remember two things. Somebody worked out that heat for a typical day. And the attic you're asking about was never built, so nobody can check the answer."),
        ('H', "Thanks for listening.", 1.0),
    ]),
]
