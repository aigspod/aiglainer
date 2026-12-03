"""Warm the Ocean. Does the AI Notice?: the single-host episode (about 18 min). An aigs pod extra; see
projects/collapse/AGENTS.md (numbers, the two routes, the reviews checked, our re-run). Paper: arXiv:2612.03601v1.

AUDIENCE      knows AI models learn from examples; not what an emulator is, not causal inference
PROBLEM       people want to use AI climate models as laboratories ("what if the ocean warms?"), not only forecasters
QUESTION      how can a model be right about what comes next and wrong about what causes it?
MENTAL MODEL  a room with a heavy iron stove, and a guesser who predicts the thermometer (ours, not the paper's)
PAYOFF        reading the past is not the same as answering "what if"; a good score can't tell them apart

Prerequisites in order: step-by-step emulator -> room and stove -> the what-if question -> toy planet -> usual tests pass
-> the poke fails -> the mark (Route 1) -> the hidden windows (Route 2) -> why tidy fixes fail -> dice -> the catch.

Sources: Sec. 2 (toy), Fig. 5 (no-X), Fig. 6/S4 (slope, composites), Fig. 7 + Table 1 (34 / 11.5, fixes), Fig. 8/9/S6 (held
step, swap, overshoot), Fig. 12 (94 %), Fig. 15 (started at truth: 97 -> 58), Fig. 17 (what works), Fig. 19 (coupled), Sec.
4.1-4.5. The room, stove, windows and dice are our analogy. Our re-run: lab/l96_lab.py.
"""

HOSTS = {'H': 'bella-nicole-heart'}
SPEED = 0.90   # at 0.96 this script (short words) ran 180 wpm while speaking; ep 32 ran 165
PACE = dict(same=0.5, turn=0.3, segment=1.3, question=0.35, rest=0.9)   # no 'sentence' key: lines are voiced whole

SAY = {}

REST = ('~', 'rest')

SEGMENTS = [
    dict(title='Cold open', music=None, lines=[
        ('H', "Imagine a computer program that plays the part of the Earth's atmosphere."),
        ('H', "You give it the weather right now, and it gives you the weather a few hours later. Feed that back in, and it takes another step, and another, until it has dreamed up years of weather."),
        ('H', "There are AI models that do this today, and they're fast. So fast that scientists would love to use them as a laboratory. A place to try things you can't try on the real planet."),
        ('H', "Say, reach in, and warm the ocean. Then watch what the air does."),
        ('H', "That's the question behind El Niño, and it's the question behind a warmer world that nobody has seen yet."),
        ('H', "And you'd expect a model that forecasts well to get it right. After all, the ocean is one of the things it's shown."),
        ('H', "But a new paper gives us a reason to worry. A model like this can forecast well, and hardly be listening to the ocean at all.", 0.6),
        ('H', "So how can a model be right about what comes next, and wrong about what causes it? That's our question today."),
    ]),

    dict(title='Welcome', music='theme', lines=[
        ('H', "Hi, and welcome."),
        ('H', "The paper is by Elizabeth Barnes and Lucas Howard at Boston University, and Karen McKinnon at Johns Hopkins. It came out this week, as a preprint, so other scientists haven't formally reviewed it yet."),
        ('H', "We'll start in an ordinary room. Then we'll visit a tiny made-up planet, where the right answer is known. We also rebuilt a small piece of the experiment ourselves, and I'll tell you what we found."),
    ]),

    dict(title='The room and the stove', music='sting', lines=[
        ('H', "So, picture a room in winter. In the corner there's a big, heavy, iron stove. It warms up slowly, and it cools down slowly."),
        ('H', "In the middle of the room sits a guesser. The guesser has one job. Every minute, look at the thermometer, look at the stove, and guess what the thermometer will say a minute from now."),
        ('H', "At first the guesses are terrible. But after each one, the guesser sees the true answer, and adjusts. Guess, check, adjust. Thousands of times."),
        ('H', "That's how the AI models in this story learn, too. They aren't given the laws of physics. They're shown a long record of the past, and they practice predicting the next step until the mistakes get small."),
        ('H', "In our story, the room is the atmosphere, and the stove is the ocean. Slow, heavy, and quietly in charge."),
        ('H', "After enough practice, our guesser is very good. And now you ask a different sort of question."),
        ('H', "What happens if I reach over and turn the stove up?", 0.7),
        ('H', "That isn't a forecast. You didn't ask what usually happens next. You asked what your hand on the dial would do. The first kind of question is about watching. The second is about acting."),
        ('H', "And practice at the first doesn't have to make you any good at the second."),
    ]),

    dict(title='A tiny planet', music=None, lines=[
        ('H', "To catch a model making this mistake, you need to know the right answer. On the real Earth, we mostly don't. Nobody can nudge the Pacific, rewind, and try again."),
        ('H', "So the authors use a toy planet. It's a famous set of equations from Edward Lorenz, one of the founders of chaos theory."),
        ('H', "It has just eight slow numbers, which play the ocean. They drive a crowd of fast, jittery numbers, which play the air."),
        ('H', "It isn't the Earth, and the authors are careful to say so. But the ocean pushes on the air, the air pushes back, and the whole thing is unpredictable in the way weather is. And because you have the equations, you can nudge one piece of ocean, and compute exactly how the air should respond."),
        ('H', "Then they train AI models on a record of this planet. The model sees the air and the ocean now, and predicts the air one small step later. And like a real climate model, it only sees a blurred version of the air. The finest details are averaged away."),
    ]),

    dict(title='Passing every test', music=None, lines=[
        ('H', "First come the usual exams, the kind people give real models."),
        ('H', "Can it predict the next few steps? Yes, better than assuming nothing changes."),
        ('H', "When the ocean is warm, is the air warm too, by the right amount? Yes. Almost exactly."),
        ('H', "When the ocean is unusually warm, the toy version of an El Niño, does the air look right? Yes again."),
        ('H', "On these tests, nothing looks wrong."),
        ('H', "Then they try something sneaky. They train the same model again, and this time they hide the ocean from it completely. It never sees the stove."),
        ('H', "And its next-step forecasts are almost as good.", 0.8),
        ('H', "That's a strange result. On this planet, the ocean drives the air. It's right there in the equations. How can you throw away the driver, and barely notice?"),
    ]),

    dict(title='The poke', music='sting', lines=[
        ('H', "So now, the real exam. Nudge the ocean, hold the air exactly as it was, and see how much the model's next step changes."),
        ('H', "Call the true response one hundred percent. The standard model gives thirty-four."),
        ('H', "It feels about a third of the push it should."),
        ('H', "Then they make the model better. They let it see two moments of air instead of one, now and just before, which several leading weather models do. And its typical next-step error falls by more than half."),
        ('H', "Its response to the ocean falls too. To about a tenth.", 0.8),
        ('H', "The better forecaster is the worse experimenter."),
        ('H', "They tried other designs, including the kind that sits behind today's chatbots. As long as the air was blurred, every one kept less than half of the true response. The authors call this causal collapse."),
        ('H', "My favourite test is the swap. In the middle of a run, they yank out the whole ocean, and drop in a completely different one. They do it hundreds of times, and average. The true air reacts almost at once. The model carries on along its old path, as if the old ocean were still there, for about fifty steps."),
        ('H', "It's as if someone swapped the hot stove for a block of ice, and the guesser, working from its own last guess, kept saying: still warm. Still warm. Still warm."),
    ]),

    dict(title='The stove leaves a mark', music=None, lines=[
        ('H', "Why? There are two reasons, and you may have guessed the first one already."),
        ('H', "Go back to the room. The stove has been warming that air for hours. So the air already tells you about the stove. If the room is toasty, the stove is probably hot. Our guesser can read the thermometer, and hardly ever turn around."),
        ('H', "The authors call this an imprint. The ocean has left its mark on every snapshot of the air."),
        ('H', "They measured how strong that mark is. From the blurred air alone, an AI can work out about ninety-four percent of the ocean's ups and downs."),
        ('H', "So when you also hand the model the ocean itself, most of it is old news. Only a sliver is new. And practice rewards good guesses, not good reasons. If learning the stove's own effect barely improves the guesses, there's barely any push to learn it."),
        ('H', "For forecasting, that's a gift. The ocean's influence comes free, baked into the air, and the authors say it's exactly why these models predict so well."),
        ('H', "It hurts when you reach for the dial. And it can hurt when you wire the model to an ocean that answers back. When the authors did that, the pair sometimes wandered off into combinations of air and ocean that don't show up when the true planet runs."),
    ]),

    dict(title='The window you cannot see', music='sting', lines=[
        ('H', "If the mark were the whole story, there'd be a cure, at least in principle. Enough patient practice, and the model would squeeze out that last sliver, and learn the stove's true strength."),
        ('H', "The second reason is stranger. And to me, it's the heart of the paper."),
        ('H', "Put a window behind the guesser, where it can't be seen. Sometimes it's open, sometimes it's shut."),
        ('H', "Now suppose the stove is roaring, and yet the thermometer reads only eighteen degrees. What does that tell you?", 0.7),
        ('H', "Something you can't see must be cooling the room. The window's probably open."),
        ('H', "So for any reading on the thermometer, a hotter stove is also a clue. It hints at a draft. And a careful guesser uses the clue. Hot stove, so some warming. But probably an open window, so less than you'd think."),
        ('H', "As a forecast, that's correct. It's the most accurate guess you could make."),
        ('H', "But it isn't what the stove does. If you turn the dial up yourself, the window stays exactly as it was. Your hand on the dial is no clue about any window. And the room warms more than the guesser says.", 0.7),
        ('H', "On the toy planet, the window is the blur. The fine details of the air are hidden, and for the same visible air, a warmer ocean tends to come with hidden details that pull the other way. So the model treats the ocean partly as a push, and partly as a clue."),
        ('H', "Statisticians have known this trap for a long time. They call it omitted-variable bias. When something is left out of the picture, whatever travels with it gets the blame, or the credit."),
        ('H', "And on this planet, it seems to do most of the damage. Take away the blur, let the model see every detail, and the one that sees a single moment of air gets the stove right."),
        ('H', "Then comes the unsettling part. The authors took a blurred model that already had almost exactly the right answer, stopped holding it there, and let it keep practicing on the ordinary record. Within a few rounds, it had slid from ninety-seven percent to fifty-eight."),
        ('H', "It had the truth. Practice pulled it away, because the truth made slightly worse forecasts."),
    ]),

    dict(title='Good ideas that fail', music=None, lines=[
        ('H', "So, how would you fix it?"),
        ('H', "The authors try six sensible things. Seventeen times more data barely helps. It's more of the same record. One model for the ocean and the air together does a little worse."),
        ('H', "Climate scientists might reach for another one. Train on simulations where the ocean follows a script, so the air can't push back on it. That barely helps either. The air can't change the stove any more, but the stove still warms the air. The mark is still there."),
        ('H', "None of the six gets even half of the true response."),
        ('H', "Then they try something bolder. Give our guesser a helper who knows the physics. Whatever the guesser says, the helper adds exactly the right push from the stove."),
        ('H', "You'd think that settles it.", 0.5),
        ('H', "But the guesser can still see the stove. So the guesser learns to aim low whenever it's hot, and cancels a large part of what the helper adds. The record still rewards the weaker answer, and practice finds its way back there."),
        ('H', "Hide the stove from the guesser, so that only the helper can see it, and then it works. The response is right. But the helper has to know the answer in advance. And for the real Earth, we mostly don't."),
    ]),

    dict(title='Roll the dice', music='sting', lines=[
        ('H', "There is a fix where nobody has to be told the answer. Go back to the room, and forget the slow, heavy stove. Every minute, roll dice, and snap it straight to whatever heat comes up."),
        ('H', "It's a ridiculous way to heat a house. But think about what it does to the record. The room still has its drafts. They just don't tell you anything about the dice. And neither does the thermometer. The stove's setting is brand new every minute, so the only way to guess what it will do is to look at it, and learn its true push."),
        ('H', "That's what the authors do to their planet. They take the ocean's history, shuffle it like a deck of cards, and run the air's equations again, with the ocean jumping to a new state at every step. Then they train a fresh model on that."),
        ('H', "The response comes back. From thirty-four percent, to about ninety-seven. It pays a small price in forecast error. But swap the ocean now, and the model notices right away."),
        ('H', "Look at what that took. It wasn't a cleverer model, or a longer record. Someone had to go back to the planet, and touch the dial."),
        ('H', "You can't do that to the history we already have. Shuffle the old records, and the marks are still in them. Here, the authors could run the world again, because they had its equations."),
        ('H', "It's the same reason doctors run trials. You can watch for a very long time who takes a medicine, and who gets better. At some point, you have to flip a coin."),
    ]),

    dict(title='The catch', music=None, lines=[
        ('H', "But there's a catch."),
        ('H', "So far we've asked about the very next step. Suppose instead you keep one patch of the ocean a notch warmer than it would have been, and you hold it there for hundreds of steps. That's closer to what we mean by a warmer world."),
        ('H', "The ordinary model slowly catches up. The extra warmth leaves its own mark on the air, and the model reads the mark. In the end it gets more than half of the true response."),
        ('H', "And the model trained on dice, the one that was right at step one? It sails past. It settles at about one and a half times the true response.", 0.7),
        ('H', "Right about the first minute. Wrong about the evening."),
        ('H', "The authors say the cause is an open question. It seems to happen only when part of the air is hidden. Here's a guess, and it's ours. Under steady heat, drafts may settle into a pattern. In the dice house, the stove never holds still long enough for that pattern to form, so the model never gets to learn it."),
        ('H', "We were curious, so we rebuilt the toy planet from the same equations, with our own code. The collapse showed up, at nearly the same strength. Rolling dice fixed the first step. And the overshoot was there too."),
        ('H', "Then we tried a gentler shuffle. Instead of a new roll at every step, we cut the ocean's history into longer pieces, kept each piece in order, and shuffled the pieces. The overshoot shrank. But so did the response at the first step, because the mark had time to come back."),
        ('H', "It's a small experiment, and the long-run numbers bounced around between runs. But no setting we tried got both the first minute and the evening right."),
    ]),

    dict(title='What about the real ones?', music='sting', lines=[
        ('H', "So, does this happen in the AI models people use for the real Earth?"),
        ('H', "There are signs of it. One well-known AI atmosphere was connected to a full physics model of the ocean, and its El Niño came out extremely weak. Several AI models, asked about a uniformly warmer ocean, warmed too little, and even cooled over land. One hybrid model, which still solves the large-scale winds from physics, matched the expected warming at the surface."),
        ('H', "But those results could have other causes, and a toy planet can't tell you how big the problem is for us. In the real atmosphere, the hidden part might even push the other way, and make a model too sensitive."),
        ('H', "The authors don't claim this explains everything. They do believe it's lurking in every model of this kind. I'd say any of them could have it, and the usual tests wouldn't show it."),
        ('H', "There's one encouraging story. An AI model misbehaved when its ocean was warmed, because in the record it learned from, ocean temperature and carbon dioxide rose together. Its makers added simulations where the two varied separately, and that fixed it. It's the dice idea, in a gentler form."),
        ('H', "So maybe you don't need a whole world run by dice. Maybe a modest number of careful nudges, in a physics model, mixed in with ordinary history, would go a long way. This paper doesn't test that."),
    ]),

    dict(title='Watching and acting', music=None, lines=[
        ('H', "So, how can a model be right about what comes next, and wrong about what causes it?"),
        ('H', "Because causes leave marks, and you can forecast very well by reading the marks. And because, when part of the world is hidden, a cause is also a clue. A good forecaster uses the clue. That's what makes it a poor guide to your own hand on the dial."),
        ('H', "More watching doesn't fully cure that. Usually, somebody has to reach into a world, change one thing, and write down what happens."),
        REST,
        ('H', "I'll leave you with a few things to think about."),
        ('H?', "If a model predicts almost perfectly, but can't tell you what would happen if you changed something, has it learned how the world works?"),
        ('H?', "If you could run only a handful of experiments on a climate model, which dial would you touch first?"),
        ('H?', "And where else do we trust something that has only ever watched, to tell us what would happen if we acted?"),
        ('H', "Back to the room.", 1.2),
        ('H', "The guesser is still there, eyes on the thermometer. If all you want to know is how warm it will be in a minute, go ahead and ask."),
        ('H', "But if you're about to put your hand on the dial, ask one more thing first. Has anyone ever made you turn around, and look at the stove?"),
        ('H', "Thanks for listening.", 1.0),
    ]),
]
