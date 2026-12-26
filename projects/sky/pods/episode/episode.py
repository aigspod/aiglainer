"""The Two Logbooks: the single-host episode (about 20 min). An aigs pod extra; see projects/sky/AGENTS.md (facts, accuracy notes, wording rules).
Paper: Tempest, Beylich, Peralt and Craig, arXiv:2612.30599 (December 2026), a preprint.

AUDIENCE      has looked at a forecast; doesn't know that AIs make them now, or how
PROBLEM       forecasts that agree feel safer, but they may agree for an empty reason
QUESTION      how would you find out if two strangers had seen the same sky?
MENTAL MODEL  two ships' logbooks, one page for each place, in two private codes
PAYOFF        first take out what everybody agrees on; what's left was learned, but maybe from the same book

Written from the topic notes, not from the videos. The logbooks, the drafts and the music boxes are our pictures.
"""
import numpy as np
from aiglainer.audio import SR, stereo

HOSTS = {'H': 'bella-nicole-heart'}
SPEED = 0.96
PACE = dict(same=0.5, turn=0.3, segment=1.3, question=0.35, rest=0.9)   # no 'sentence' key: lines are voiced whole
SAY = {'preprint': '[preprint](/pɹˈipɹˌɪnt/)', 'Peralt': '[Peralt](/pəɹˈɑlt/)', 'Beylich': '[Beylich](/bˈIlɪk/)', 'Matthias': '[Matthias](/mətˈiəs/)'}


# ---- sound motif: original, synthesized here (no samples). One tune on two music boxes: in step, and with the second box slid along. ----
_TUNE = [67, 72, 76, 74, 71, 67, 69, 72, 77, 76, 72, 67, 65, 69, 74, 71, 74, 67, 72, 72]        # one note a beat
_BEAT = 0.27
_SLIDE = 3                                                                                     # beats; the tune goes round


def _tine(midi, n, bright):
    t = np.arange(n) / SR; f = 440 * 2 ** ((midi - 69) / 12)
    return sum(g * np.sin(2 * np.pi * f * k * t) * np.exp(-t * d) for k, g, d in ((1, .085, 3.4), (2.76, .022 * bright, 9.0), (5.4, .010 * bright, 16.0))) * np.minimum(1, t / .002)


def _box(notes, length, up, bright):
    n = int(length * SR); out = np.zeros(n)
    for i, m in enumerate(notes):
        a = int((.05 + i * _BEAT) * SR); k = min(int(1.1 * SR), n - a)
        if k > 0:
            out[a:a + k] += _tine(m + up, k, bright)
    return out * np.clip((length - np.arange(n) / SR) / .5, 0, 1)


def _boxes(length, slide):
    a, b = stereo(_box(_TUNE, length, 0, .7), -.35), stereo(_box(_TUNE[slide:] + _TUNE[:slide], length, 12, 1.2) * .7, .35)
    return a + b


CUES = dict(together=(6.6, 0.1, lambda s: _boxes(s, 0)), slid=(6.6, 0.1, lambda s: _boxes(s, _SLIDE)))


SEGMENTS = [
    dict(title='Cold open', music=None, lines=[
        ('H', "Imagine two old logbooks, from two ships."),
        ('H', "In each one, a captain wrote down the weather. Every place the ship went has its own page. London has a page. Cairo has a page. There are ten thousand of them."),
        ('H', "But you can't read either book. Each captain made up a private code. The first one uses about 500 signs on a page. The second one uses 4,000. There's no key, and both captains are gone."),
        ('H', "And I want you to tell me one thing. Did these two see the same sky?", 0.6),
        ('H', "It sounds hopeless. But there's a way to do it. And there's a trap in it, too."),
        ('H', "This isn't really about ships. The captains are AIs, the ones that now forecast the weather. And we can't read their books either."),
    ]),

    dict(title='Welcome', music='theme', lines=[
        ('H', "Hi, and welcome."),
        ('H', "Today's question is, when several AIs give you the same forecast, are they thinking the same thing? Or did they just end up in the same place?"),
        ('H', "It's worth asking, because we like it when forecasts agree. If five of them say that a storm is coming, you get your boat out of the water. But suppose all five are, deep down, the same forecaster. Then you haven't asked five. You've asked one, five times."),
        ('H', "The paper is by Kirsten Tempest, Matthias Beylich, Luis Peralt and George Craig, at the university in Munich that's known as LMU. It came out in December 2026. It's a preprint, so other scientists haven't formally reviewed it yet."),
        ('H', "First, we'll see how you compare two books that you can't read. Then, what they found in six of them. And near the end, we'll watch how one of those books gets written."),
    ]),

    dict(title='What is in the book', music='sting', lines=[
        ('H', "First, one thing we need. What's an AI weather forecaster, and why does it have a book?"),
        ('H', "The older way to forecast is to write down the laws of physics, and have a very big computer work through them. How air moves, how water turns into cloud. That's still done, every day, all over the world."),
        ('H', "The newer way is to learn from the past. You take a record of the world's weather, going back decades. You show the AI the weather at some moment, and you ask, what comes next? What will it be like in a few hours? It guesses. You compare the guess with what really happened, and you adjust the AI, very slightly, so that it does better next time. And you repeat that, an enormous number of times."),
        ('H', "Nobody tells it what a storm is. But at the end of all that, it forecasts about as well as the physics does, and on many measures, better."),
        ('H', "Now, between the weather going in and the forecast coming out, there's a middle. And in the middle, every place on Earth has been turned into a long list of numbers. Not temperatures. Not wind speeds. Just numbers that the AI came up with, because they were useful."),
        ('H', "That's the logbook. One page for each place, in a code that nobody designed."),
        ('H', "And each AI has a different one."),
    ]),

    dict(title='How to compare two books', music='sting', lines=[
        ('H', "So, you have two books, and you can't read either. What can you do?"),
        ('H', "The trick is to give up on reading them. Don't ask what a page says. Ask which pages look alike."),
        ('H', "Take the first book, and open it at London, and at Paris. You can't read either page, but you can see that they have a lot of the same signs. So this captain thought that London and Paris were having much the same weather. Now try London and Cairo. Hardly a sign in common."),
        ('H', "Then you pick up the second book. A completely different code. And you ask it the same things. London and Paris? Alike. London and Cairo? Not alike."),
        ('H', "You keep going. Reykjavik and Oslo. Lima and Nairobi. Ten thousand places, each one against all the others. And if the two books keep giving you the same answers, then these captains sorted the world in the same way."),
        ('H', "You still can't read a word. But you know that they agree."),
        ('H', "It's an idea that people had long before this paper, and not only for AI. It's been used to compare one brain with another. It turns into a score. Zero is no match at all, and a hundred is a perfect one."),
        ('H', "So that's it. We're done. We take our six AIs, we work out the score, and we find out who agrees with whom."),
        ('H', "Except that this is where the trap is."),
    ]),

    dict(title='The trap', music='sting', lines=[
        ('H', "Before the team trusted their score, they gave it a test that it ought to fail."),
        ('H', "They took two of these AIs, two sizes of the same design, but they left out the training. They were built the right way, but the settings inside were random. These two know nothing. They've never seen a day of weather."),
        ('H', "Then they showed both of them the weather of the first of June, 2020, and compared the books."),
        ('H', "The score should be terrible."),
        ('H', "It was 98.", 0.7),
        ('H', "And the same two designs, after training? 90."),
        ('H', "So by that measure, two forecasters who know nothing agree better than two who know a lot. Something's wrong. But what?", 0.6),
        ('H', "Think about what's on any weather map, on any day. It's cold near the poles. It's warm near the equator. And if you put two cold places into a machine, even a machine with random settings, you tend to get two similar pages out."),
        ('H', "So both blank books say that Greenland goes with Antarctica, and that Kenya goes with Brazil. They match beautifully. And it means nothing. Most of what they agree on is what nobody would ever argue about."),
    ]),

    dict(title='Slide the tune', music='sting', lines=[
        ('H', "So how do you get rid of it? How do you measure how much of the agreement is just that easy kind?"),
        ('H', "Let me play you something. Here's a small tune, on two music boxes, in step.", 0.3),
        ('~', 'together'),
        ('H', "They sound like they belong together. And they do. But how much of that is the tune, and how much is just that they both keep the same beat?"),
        ('H', "Here's how you find out. Leave the first one alone, and slide the second one along by a few beats.", 0.3),
        ('~', 'slid'),
        ('H', "The beat still fits. The notes don't. So whatever still goes together now, that was only the beat."),
        ('H', "The team did the same thing, with the Earth. Imagine each captain's pages laid out on a globe, every page in its own place. Now take one of the two globes, and turn it. Say, until its London sits where the other one has Winnipeg. Those two cities are about as far north as each other. So cold is still on top of cold, and the tropics are still on top of the tropics. That's the beat. But the storms don't line up anymore. Those are the notes."),
        ('H', "Then you work out the score again. And whatever you get now, that's mostly the easy part."),
        ('H', "They did that 200 times, with a different turn each time. They took one of the best scores that turning could get, so good that only about one turn in twenty does better. And they said, this is our new zero. Every pair of books gets its own. Only what's above it counts, and a perfect match is still a hundred."),
        ('H', "So. Our two blank forecasters, who had 98.", 0.5),
        ('H', "They have nothing left. Zero.", 0.7),
        ('H', "And the trained ones, who had 90, come out at 81 on this new scale."),
        ('H', "It's the same two pairs of books. But now you're asking the right question of them."),
    ]),

    dict(title='Six forecasters', music='sting', lines=[
        ('H', "Now we can do what we came for."),
        ('H', "There are six forecasters. Three of them are siblings. They're versions of an AI called GraphCast, from Google DeepMind. Then there's one from the European weather center. There's Aurora, from Microsoft. And there's a smaller research project, called ArchesWeather, which was made to be cheap to train."),
        ('H', "Start with the siblings. They score more than 80 with each other. Good. If they hadn't, we'd have wondered about the method."),
        ('H', "Then the strangers. The European one and GraphCast, about 30. Aurora and GraphCast, a little more than 10. ArchesWeather gets about that with GraphCast, and less with the others."),
        ('H', "So those aren't big numbers. If you were hoping to hear that every AI finds the same secret picture of the weather, this isn't that."),
        ('H', "But it isn't nothing, either. Every pair came out above zero. And that's for the whole world at once, which is a hard test. If you only look at one part of it, most of the scores go up. In the tropics, Aurora and GraphCast get to about 60. So they do share something there, a lot more than you'd think from the first number."),
        ('H', "And they did the whole thing again for another day, in January, and it looked much the same."),
        ('H', "Now, you might say, maybe they were just built in a similar way. And that's what the blank ones are good for. The team wiped all six, and compared them too. Between the strangers, the score was almost exactly zero."),
        ('H', "There was one exception. Aurora and ArchesWeather are built on a very similar plan, and even with nothing learned, they came out a bit alike."),
        ('H', "But for nearly all of them, what they share is something that they learned."),
    ]),

    dict(title='Which ruler', music='sting', lines=[
        ('H', "I've been saying the score, as if there were only one. But there are hundreds of ways to compare two books like that. Some care most about the big, obvious patterns. Some care about the small ones. The team used five."),
        ('H', "And all five say that every pair has something in common. That's the part you can lean on."),
        ('H', "All five put the siblings closest together, too. But for the strangers, they split. Three of them say that GraphCast's nearest stranger is the European one. The other two say it's Aurora."),
        ('H', "It's a bit like asking which of two cities is closer. By road, or by train? Both answers can be right. You just have to say which one you mean."),
        ('H', "So if you ever see a headline that says, these two AIs are 30 percent alike, you can ask, by which ruler? And what did they call zero?"),
    ]),

    dict(title='Summer', music='sting', lines=[
        ('H', "They also went through a whole year, month by month. And if you take the whole planet at once, the scores hardly move."),
        ('H', "But then they looked at one belt, the one that has Europe in it, and Canada, and a lot of Russia. And there, in the northern summer, the strangers drift apart. In that one belt, the European one and GraphCast are a lot closer than they are over the whole world. They're at 67 in March. But by July, it's 52. And in autumn, they're back."),
        ('H', "The paper doesn't really say why. So here's a guess, and it's only a guess. In winter, that part of the world is ruled by big storms, a thousand kilometers across or more. It's hard to miss them. In summer, a lot of the weather is smaller. A thunderstorm here, a shower there. And maybe with small things, there's more than one good way to write them down."),
        ('H', "But then I'd expect the southern half of the world to do the same, in its own summer. And it doesn't. So that can't be the whole story."),
    ]),

    dict(title='Where we are', music='sting', lines=[
        ('H', "Let's stop for a moment, and see what we have."),
        ('H', "You can compare two books that you can't read, by asking which pages look alike. But you have to take out the easy part first, or you'll be impressed by nothing. And once you do that, these forecasters turn out to share a part of how they see the weather. A small part, if you take the whole world at once. A bigger one, if you go region by region. And most of it, they learned."),
        ('H', "So here's the obvious next question. Why? Why would strangers learn the same thing?"),
    ]),

    dict(title='The same book, or the same world', music='sting', lines=[
        ('H', "There are two possible reasons, and I can't tell you which one is right. It could be both."),
        ('H', "The first is the exciting one. There's only one atmosphere, and it works in one way. If you study it hard enough, you end up finding what's really there. Two people who've never met can both find out that the Earth is round. The same group in Munich has suggested something like that, that these AIs may be closing in on one shared description of the atmosphere."),
        ('H', "The second one is more ordinary. They all went to the same school. Most of these AIs learned from the same record of past weather, starting in 1979. It's a very good record. But it isn't the weather itself. It's one center's best reconstruction of it, and it has its own habits. So if two students make the same choices, it may be the world. Or it may be the textbook."),
        ('H', "This study can't separate those two. It shows that most of the shared part came with the training. It doesn't show what in the training it came from, the world, or the textbook."),
        ('H', "To find out, I suppose you'd want forecasters that learned from different records, and then you'd do the test again. I'd like to hear about that one."),
    ]),

    dict(title='Turning the pages', music='sting', lines=[
        ('H', "There's one more way to look at this. So far, we've only seen the finished logbook, right before the forecast comes out. But an AI doesn't write it in one go. It writes a draft of the whole book, and then another draft, and another. It's still the same moment, and the same weather. It's just working on it."),
        ('H', "And you can compare two drafts in just the same way as two books."),
        ('H', "GraphCast writes 16 drafts. And with each one, it changes a little. Compare any draft with the next, and it's almost always about 99 out of 100. But it adds up. By the end, compared with where it started, it's down to 30 or so. It's like somebody correcting one text, a line here and a line there."),
        ('H', "Aurora writes 48, and it's nothing like that. For six drafts, almost nothing changes. And then the seventh one is suddenly very different. It's quieter for a while. Then it happens again. There are four of those jumps altogether."),
        ('H', "What's going on there? It's not the weather. It's the way it was built. At those points, Aurora switches to a smaller map of the world. A coarser one, where every square covers more ground, so it can deal with the big picture. And then to a coarser one still. And later, it goes back up again, to the fine one."),
        ('H', "But if you shrink a map, you can lose the details. So it keeps a copy. Draft number six, the last one before the shrinking, is put aside. It's handed back once the map is at full size again. And at the very end, it's joined on once more."),
        ('H', "And you can see that in the score. Halfway through, there are drafts that have almost nothing in common with the first one. But the last one is a lot like it again. That's probably no mystery. Half of it is draft number six."),
        ('H', "ArchesWeather shrinks its map as well, and it keeps a copy as well. But its copy goes in earlier, and then it's worked over a few more times. And its last draft has almost nothing in common with its first. The paper doesn't say if that's the reason. But it does show you something. How a book gets written depends a lot on how the AI was built."),
    ]),

    dict(title='Handwriting', music='sting', lines=[
        ('H', "There's a doubt in all of this. When a draft changes, is it what it says that changed? Or is it only the handwriting?"),
        ('H', "The score doesn't care which code a book is in. But it isn't blind to every change of style. So two drafts that say the same thing could still come out looking different."),
        ('H', "The team had a tool for it, from earlier work. A kind of translator, one for each draft, that had been trained to rewrite it in the style of the final one. And when they used it, the drafts became much more alike. With GraphCast, they all matched at more than 80."),
        ('H', "Now, a part of that is no surprise. That's what the translators were trained for. But it does tell you that, for GraphCast and Aurora, a good deal of the change was only in how it was written."),
        ('H', "And still, something was left over. You could still see the jumps in Aurora."),
    ]),

    dict(title='So what if they agree?', music='sting', lines=[
        ('H', "So, back to the boat. Five forecasts say that a storm is coming."),
        ('H', "There's an earlier study from the same group, and it looked at the forecasts themselves, over several years. It found that AI forecasters tend to have their good days and their bad days together. More than they do with the older, physics kind. The AIs also all start from the same data, which could help to explain it. The team looked into that, and they don't think it's enough. So it's not quite what you'd want from a second opinion."),
        ('H', "And there's one known weakness that they seem to share. In the real atmosphere, a tiny disturbance can grow, and in the end, it can change the weather far away. People call it the butterfly effect. The AIs that have been tested mostly don't do that properly. The small thing stays too small. And it seems to happen with most designs."),
        ('H', "So you can see why someone would want to look inside. If the forecasters share a picture, maybe they share its blind spots."),
        ('H', "But I have to be careful here, because that's a step this paper doesn't take. It doesn't show that forecasters with similar books make similar mistakes. The authors say so. They say what you'd have to do. Take the pairs that are most alike inside, and check if they really do go wrong on the same days. That's the experiment to wait for."),
    ]),

    dict(title='How sure are we?', music='sting', lines=[
        ('H', "So how sure can we be about the rest of it?"),
        ('H', "It's six AIs, and three of them are siblings. It's one year, 2020. For many of the tests, it's one day, and then a second one to check."),
        ('H', "The spinning trick has its limits, too. When you turn a globe, its mountains and coastlines move out of line too, just like the storms. So the trick can't take them out, and two forecasters can still pick up a few points, just because both of them know where the land is. The team thinks that it's a small effect, and they have a way to check. They compare an AI with itself, months apart. The storms are all different by then, so whatever's left is probably something that hardly ever changes. For most of them, that's very little."),
        ('H', "But not for ArchesWeather. With itself, months apart, it still gets about 75. Either it writes a lot in its book that has nothing to do with the day, or the trick doesn't work on it. They don't know which, and they say so."),
        ('H', "And one more thing. Two forecasters can have the same picture, and still do something different with it. The score only looks at the page. It doesn't look at what they do next."),
    ]),

    dict(title='Back to the logbooks', music='sting', lines=[
        ('H', "So. Two logbooks. Two codes that nobody can read. Did they see the same sky?"),
        ('H', "You can find out. You don't have to read them. You ask which pages are alike. And then you have to do the part that's easy to forget. You turn one of the globes, and you ask how much they'd agree anyway."),
        ('H', "When you do that with these AIs, the answer isn't yes, and it isn't no. They share a part of it. And most of that, nobody built in. They had to learn it. But we don't know yet if they learned it from the sky, or from the same textbook about the sky."),
        ('H', "I think I'll keep the trick, though. It's useful for more than weather. Whenever two people agree, there's an easy part. The poles are cold. The tropics are warm. It's nice to agree on that. But it's not why you asked two of them."),
        ('~', 'chime'),
        ('H?', "Here's a question to think about. Who do you go to for a second opinion? And how much of what they'd tell you did the two of you learn in the same place?", 0.6),
        ('H', "The paper is linked in the notes. Thank you for listening. And, good night.", 0.3),
        ('~', 'together'),
    ]),
]
