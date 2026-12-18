"""The Half-Finished Forecast: the single-host episode (about 20 min). An aigs pod extra; see projects/decoding/AGENTS.md (numbers, accuracy
notes, wording rules). Paper: arXiv:2610.24110v1 (Beylich et al.).

AUDIENCE      knows AI learns from examples and uses weather apps; not how a forecast is made, not what a network's inside looks like
PROBLEM       AI now makes some of the best weather forecasts, in steps nobody can read
QUESTION      how does a machine get from the weather now to the weather later, and can we watch it happen?
MENTAL MODEL  a corridor of sixteen painters in closed rooms, passing one canvas along: a translator (their shorthand), big brushes then small
              ones, and the corridor taken away
PAYOFF        the forecast is not found at the end; it is there, roughly, from the start, and gets corrected, big things first

Shape: one walk down the corridor and back. Turn 1: you can't read the canvas (the translator). Turn 2: empty the corridor and there's still a
picture. Turn 3: three corridors, same order. Return: what the painters are for, what we still can't see.

Prerequisites in order: a forecast = now in, later out -> learned from examples -> stages that each add a correction -> their private shorthand ->
translator -> better at nearly every stage -> "nothing changes" as the yardstick -> no stages -> two looks, neighbours, clock -> big to small ->
the wind rule -> three machines -> what it doesn't show.

Sources: Secs. 1-4, Table 1, Figs. 3, 5-10. Curve readings from data/curves.json. The painters are our picture. "I" marks our own reading.
"""
import numpy as np
from aiglainer.audio import SR, stereo

HOSTS = {'H': 'bella-vox'}
SPEED = 0.88
PACE = dict(same=0.5, turn=0.3, segment=1.3, question=0.35, rest=0.9)   # no 'sentence' key: lines are voiced whole

SAY = {}
VOX_SAY = {'Beylich': '{B AY1 L IH0 K}', 'Matthias': '{M AH0 T IY1 AH0 S}'}

REST = ('~', 'rest')


# ---- sound motifs: original, synthesized here (no samples) ----------------------------------------------------------
def _tone(f, dur, gain, att=0.25, decay=.55):
    t = np.arange(int(dur * SR)) / SR
    x = np.sin(2 * np.pi * f * t) + 0.22 * np.sin(4 * np.pi * f * t) * np.exp(-1.5 * t) + 0.08 * np.sin(6 * np.pi * f * t) * np.exp(-3 * t)
    return x * np.minimum(1, t / att) * np.exp(-t * decay) * np.minimum(1, (dur - t) / 0.5).clip(0) * gain


def _place(n, parts):
    out = np.zeros((n, 2))
    for at, x, pan in parts:
        i = int(at * SR)
        x = x[:max(0, n - i)]
        out[i:i + len(x)] += stereo(x, pan)
    return out


CHORD = [110.0, 164.81, 220.0, 277.18, 329.63, 440.0, 554.37, 659.26, 987.77]      # A major add nine, low to high


def paint(length):        # the picture fills in: broad low notes first, small high ones last
    n = int(length * SR)
    return _place(n, [(0.36 * k, _tone(f, length - .36 * k, .05 if k < 3 else .034 if k < 6 else .02, att=.5 if k < 3 else .12),
                       0.0 if k < 2 else (-.6 if k % 2 else .6)) for k, f in enumerate(CHORD)])


def bare(length):         # only the broad low notes
    n = int(length * SR)
    return _place(n, [(0.36 * k, _tone(f, length - .36 * k, .05, att=.5), 0.0) for k, f in enumerate(CHORD[:3])])


CUES = dict(paint=(5.6, 0.4, paint), bare=(3.4, 0.3, bare))


SEGMENTS = [
    dict(title='Cold open', music=None, lines=[
        ('H', "Somewhere, right now, a machine is making a weather forecast."),
        ('H', "It takes in the weather over the whole planet, as it is at this moment. And in well under a minute, it gives back the weather six hours from now."),
        ('H', "It's good at it, too. On the standard tests, forecasters built this way now hold their own against the best weather services in the world."),
        ('H', "But ask what happened in between, and nobody can tell you."),
        ('H', "That's odd, when you think about it. We know what went in. We know what came out. And we built the thing. Yet the middle is dark."),
        ('H', "So here's the question for today. How does a machine get from the weather now to the weather later? And could we stop it halfway, and have a look?", 0.6),
    ]),

    dict(title='Welcome', music='theme', lines=[
        ('H', "Hi, and welcome."),
        ('H', "Today's paper does exactly that. It's by Matthias Beylich and three colleagues in Germany, and it came out in October 2026. It's a preprint, so it's still on its way through review."),
        ('H', "They found a way to open the machine partway through its work, and turn what's in there into a weather map."),
        ('H', "We'll walk through it together. There's a moment in the middle that surprised me. They take out the part that does nearly all the work, and the machine still makes a forecast."),
    ]),

    dict(title='Sixteen painters', music='sting', lines=[
        ('H', "First, a word on how these machines learn."),
        ('H', "For most of my lifetime, or yours, weather forecasts came from physics. People wrote down the laws of moving air, and a supercomputer worked through them."),
        ('H', "The new ones never get the laws. They get examples. Here's the weather one morning, decades ago. What was it six hours later? They guess, they're corrected, and they adjust. Again and again, over decades of weather."),
        ('H', "Today we'll spend most of our time with one called GraphCast, from Google DeepMind."),
        ('H', "Now, what's inside? I'd like you to picture a long corridor, with sixteen rooms. In every room there's a painter. And the doors are shut."),
        ('H', "At one end, somebody looks at the weather, and puts a first version of it on a canvas. The canvas goes into room one. That painter adds a few strokes, and passes it on. Room two adds a few more. And so on, down the corridor."),
        ('H', "The painters don't work alone, either. In each of those rooms, news gets passed around the globe. What's happening over the ocean gets a chance to reach the land. Hold on to that, because we'll need it later."),
        ('H', "At the far end, somebody takes the canvas, and turns it into a proper weather map."),
        ('H', "The painters are my picture, not the paper's. But the shape is right. There really are sixteen stages. And each one really does work by adding something to what it was given."),
        ('H', "One thing to keep straight. Walking down the corridor isn't moving through time. The painters aren't doing one o'clock, then two o'clock, then three. They're all working on the same moment, six hours ahead. The corridor is how the picture gets made."),
        ('H', "So, can we stop the canvas at room eight, and look at it?", 0.5),
    ]),

    dict(title='You can look, but you can\'t read it', music=None, lines=[
        ('H', "You can. And it's gibberish."),
        ('H', "This is where a real painting would be easier. What's on this canvas is numbers. Hundreds of them, for every spot on the globe, with no labels. Nothing says wind. Nothing says rain. Think of it as notes, in a private shorthand."),
        ('H', "But there's a neat idea here. Somebody in this machine can read the canvas. The one at the far end, whose whole job is turning it into a map."),
        ('H', "So take the half-finished canvas out of room eight, skip the other rooms, and hand it straight to that reader."),
        ('H', "The authors tried that. And it went badly. The maps came out with strange marks on them, and with values that no real weather could have."),
        ('H', "Why? It seems the shorthand drifts a little from room to room. And the reader at the far end only ever learned the last room's version."),
        ('H', "So the authors trained a translator for every room. Its only job is to take the notes as they stand at that point, and rewrite them in the shorthand of the last room."),
        ('H', "It's a simple translator, on purpose. It takes one spot of the map at a time, and it follows the same rule everywhere. It never gets to compare one place with another. So it has very little room to make the forecast itself."),
        ('H', "The trick comes from people who study chatbots. They use it to guess a chatbot's next word before it has finished working it out."),
        ('H', "Here, what you get isn't a word. It's the weather for the whole planet."),
    ]),

    dict(title='Watching the picture arrive', music='sting', lines=[
        ('H', "So let's walk. Room by room, take the canvas, translate it, and ask for a map."),
        ('~', 'paint'),
        ('H', "At nearly every room, on average, the map gets better. Closer to the weather that really came."),
        ('H', "I want to stop on that, because it didn't have to be so."),
        ('H', "Nobody asked for it. During training, the machine was only ever graded on what came out at the far end. The corridor could have been chaos until the last door. Fifteen rooms of nonsense, and then, in room sixteen, a forecast."),
        ('H', "Instead, the forecast is there the whole way, and it keeps improving."),
        ('H', "It doesn't all improve at the same speed, though."),
        ('H', "Take the pressure, a few kilometres up. That's the large, smooth pattern that steers our weather, and the early painters get most of it right. But humidity is patchy. It's torn up into streaks and filaments. Halfway down the corridor, humidity was still lagging far behind."),
        ('H', "You can probably guess what's going on. It's how you'd paint a landscape. First the sky, the sea, the line of the hills. The fine brush comes out later."),
    ]),

    dict(title='Big brush, small brush', music=None, lines=[
        ('H', "The authors checked that guess. Because now they could do something new. Take the map after one room, and the map after the next, and subtract. What's left is, more or less, what that one painter changed."),
        ('H', "They show it over Europe and the North Atlantic, for one day in March 2020. The first painters make huge, smooth changes. One patch covers much of the ocean between Newfoundland and Ireland."),
        ('H', "By rooms fourteen and fifteen, the changes are small and speckled. And much gentler. For the pressure pattern, something like an eighth of the strength."),
        ('H', "Put a size on it. In the first version, a typical swell in that pattern is about fifteen hundred kilometres across. By the last painter, the changes are closer to three hundred. From a good part of Europe, down to about the size of Ireland."),
        ('H', "I should be fair to the early painters, though. They don't only do blurry things. In the wind near the ground, some thin lines show up right away, along the weather fronts out at sea. Later painters go over the same lines, and sharpen them."),
        ('H', "So it isn't that detail waits for the end. It's that the work shifts, from broad to fine."),
        REST,
        ('H', "Okay. So far, it's a tidy story. Sixteen painters, big brush to small brush, and a picture that slowly comes into focus."),
        ('H', "Now let's break it."),
    ]),

    dict(title='The empty corridor', music='theme', lines=[
        ('H', "Send all sixteen painters home."),
        ('H', "The weather goes in at one end. Somebody writes it onto the canvas. The canvas goes straight to the far end, past sixteen empty rooms. One translation, and then the map."),
        ('H', "What would you expect?", 0.6),
        ('H', "I'd have said, you get back what you put in. The weather now. Those two people at the ends aren't supposed to be forecasters. One writes, and one reads. If nobody works on it in between, nothing should change."),
        ('~', 'bare'),
        ('H', "But something does change. What comes out is a forecast. A rough one, but a real one."),
        ('H', "We need a yardstick for that. The laziest forecast in the world is to say that nothing will change. Six hours from now will look like now. Any forecaster has to beat that."),
        ('H', "With the corridor empty, GraphCast beats it. For most of what it predicts, a third or more of that lazy error is simply gone. And when the painters come back, no single one of them ever makes a bigger difference than that."),
        ('H', "And the picture looks right, too. Take everything it expects to change, where it'll get warmer, where it'll get cooler, and lay that beside what the full machine expects. Near the ground, the two patterns are almost the same. With nobody in the rooms."),
        ('H', "How can that be?", 0.5),
    ]),

    dict(title='Alone with two photographs', music=None, lines=[
        ('H', "It's stranger than it sounds. Remember what else happens in those rooms. They're how news travels."),
        ('H', "A storm far out over the Atlantic matters for Ireland. And the rooms are where Ireland finds out."),
        ('H', "With the rooms empty, every spot is pretty much on its own. It knows its own backyard, and that's it."),
        ('H', "So put yourself there. You're on a small island. No phone, no radio. Somebody asks you for the weather in six hours. What have you got?"),
        ('H', "More than you'd think, and the authors go through it. You have two photographs. The machine is always shown the weather at two moments, now, and six hours ago. So you know which way things are going."),
        ('H', "You have that backyard. You can see a little way around you, though nothing over the horizon."),
        ('H', "And you know where you are, what time it is, and what day of the year."),
        ('H', "That turns out to be a lot. Outside the tropics, the big weather patterns are long waves in the air, and on the whole they drift east. If you can see which way your patch is sloping, and how it's been changing, you can guess what comes next."),
        ('H', "Then there's the sun. In that March example, the forecast is for midday in London, and the six hours before it are morning across Africa. So the land heats up. The empty corridor gets that nearly right. GraphCast is simply told how much sunlight is coming, and the authors think that's why it does so well."),
        ('H', "And there's one more thing in there, which I love. The air has tides."),
        ('H', "Not the ocean. The air. The sun warms the atmosphere every day, and the whole of it sloshes. In the tropics, the pressure goes up and down twice a day, as regular as a clock. Most of us never notice."),
        ('H', "It's there in the map from the empty corridor. Broad stripes, rising and falling, right around the planet."),
        ('H', "The authors are careful here. They say this may be how it works. They haven't proved it. And there's a caveat that I'd add. There was a trained translator in that corridor, so some of the credit could be the translator's."),
        ('H', "But the translator can't carry news across the map, either. So I think the point survives. A good part of a six-hour forecast doesn't need news from far away."),
        ('H', "The machine has started on the forecast before it gets to what we thought was the forecasting part."),
    ]),

    dict(title='Three corridors', music='sting', lines=[
        ('H', "Now, maybe that's one odd machine. So the authors did it all again, with two more. And they're very different."),
        ('H', "One is Aurora, from Microsoft. It's the giant of the three, with forty-eight rooms. The other is called ArchesWeather. It's small, and cheap. It took roughly a hundredth of the computing to train. It sees the world more coarsely, and it looks a whole day ahead, not six hours."),
        ('H', "And both of them do something GraphCast doesn't. Partway along, they shrink the canvas, so the painters in the middle rooms work on a small, rough copy. Then it's blown back up."),
        ('H', "Three teams, and three designs. And in all three, the same habits."),
        ('H', "The map gets better at nearly every room. The pressure comes early, and the humidity comes late. The broad strokes come first, and the fine ones last. And if you empty the corridor, there's still a forecast. It's weaker in these two, but it's there."),
        ('H', "The differences are fun, too. In Aurora, when the canvas reaches its smallest copy, the painters go back to big brushes for a while. Which makes sense to me. On a small canvas, that's what you can paint."),
        ('H', "And the little one saves a lot for the end. Its last four rooms, where the canvas is back to full size, do more than any other stretch."),
        ('H', "So is there a natural order to making a weather map? One that any machine would find, if you trained it long enough?", 0.5),
        ('H', "It's tempting. The authors say their results hint at something shared, and they leave it there. Three machines isn't every machine. And all three learned from the same kind of record of past weather. Maybe the order comes from the weather itself."),
    ]),

    dict(title='Does the wind know the rules?', music=None, lines=[
        ('H', "There's one more test, and it's the one a weather forecaster would ask for."),
        ('H', "You can have a lovely map of pressure, and a lovely map of wind, and they can still be nonsense together."),
        ('H', "Here's why. Air gets pushed from high pressure towards low pressure. So you'd think wind would blow straight into a low, like water down a drain."),
        ('H', "But the Earth is turning underneath it. And over long distances, that bends the wind aside, until it's blowing nearly around the low, not into it."),
        ('H', "So far from the equator, and over large distances, pressure and wind are tied together. If you know one, you can nearly work out the other. Forecasters call that balance."),
        ('H', "Nobody told these machines about balance. And the authors could now ask, at every room, do the wind and the pressure fit?"),
        ('H', "For the big patterns, largely yes. Almost from the very first room. The machine doesn't paint the pressure, then paint the wind, and then fix the mismatch. The big shapes arrive already fitting together."),
        ('H', "For the small patterns, it's different. Early on, a lot of the wind there doesn't match the pressure. It's blowing across, where it should be blowing around. By the end of the corridor, about a third of that mismatch is gone. And in GraphCast and Aurora, what's left is about what you'd find in the real atmosphere, where small things are never perfectly tidy."),
        ('H', "Does that mean the machine has learned physics?", 0.5),
        ('H', "I'd go carefully. It learned from weather that already obeys these rules. A good enough copy of that weather would be balanced, too. What it tells you is that the half-finished maps behave like weather. Not just like pictures of weather."),
    ]),

    dict(title='What we still can\'t see', music='sting', lines=[
        ('H', "Let me give you the doubts, in one place."),
        ('H', "First, the translator is trained. So what we've been looking at isn't quite what the machine has in mind at room eight. It's the best map that this translator can get out of room eight. If there's something on the canvas written in a more tangled way, it would miss it."),
        ('H', "Second, the translators learned on weather from 2020. And they were tested on days from that same year. I'd like to see them try another one."),
        ('H', "And third, this shows us what's on the canvas. It doesn't tell us why a painter put it there. We can see a change along a weather front. We can't yet say how that painter knew."),
        ('H', "The authors say much of this themselves. They've also put their code online, and the data for one whole forecast, so anyone can go and look."),
    ]),

    dict(title='Back down the corridor', music='theme', lines=[
        ('H', "So. How does a machine get from the weather now to the weather later?"),
        ('H', "I came in expecting something like a puzzle. Piece after piece, meaning nothing, until the last one drops in."),
        ('H', "It's much more like a painting. There's a rough picture right at the start, before the painters have even touched it. Then it gets corrected. Broad things first, then fine ones, and the wind and the pressure kept more or less in step the whole way."),
        ('~', 'paint'),
        ('H', "And that's useful. If a forecast goes wrong, you might one day walk back down the corridor, and see where the trouble first shows up."),
        ('H', "It also asks something about how we build these things. If so much is there before the first room, do we need sixteen of them? Or forty-eight? For which kinds of weather do they earn their keep?"),
    ]),

    dict(title='A question to think about', music='sting', lines=[
        ('H', "Here's one to take with you."),
        ('~', 'chime'),
        ('H?', "If you could stop a forecasting machine halfway, and look at just one kind of weather, what would you look at, and what would it tell you?"),
        ('H', "The paper's linked in the show notes, with the numbers and the details I skipped. Thanks for listening.", 0.9),
    ]),
]
