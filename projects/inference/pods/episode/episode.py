"""The House With No Labels: the single-host episode (about 20 min). An aigs pod extra; see projects/inference/AGENTS.md (facts, accuracy notes,
wording rules). Paper: arXiv:2611.14483v1 (Hu et al.).

AUDIENCE      has used AI; doesn't know what is inside one, or that anyone looks
PROBLEM       we build these things by example, not by plan, so nobody can look up how they work; and poking them gives answers that mislead
QUESTION      how do you find out how something works, when all you can do is poke it?
MENTAL MODEL  your first evening in an old house, with a wall of switches and no labels
PAYOFF        five questions to ask of any "we found the part that does X"

Shape: one evening in the house. Each thing you try answers one question and raises the next: which thing am I looking at, is it used, what is it
for, how do they lean on each other, what stays the same. Then how you looked. Then what a house can tell you about other houses.

Written from the topic notes, not from the videos. The house is our picture. "I" marks our own reading.
"""
import numpy as np
from aiglainer.audio import SR, stereo

HOSTS = {'H': 'bella-nicole-heart'}
SPEED = 0.96
PACE = dict(same=0.5, turn=0.3, segment=1.3, question=0.35, rest=0.9)   # no 'sentence' key: lines are voiced whole
SAY = {}

REST = ('~', 'rest')


# ---- sound motif: original, synthesized here (no samples) ----------------------------------------------------------
def _click(n, at, gain):
    out = np.zeros(n); i = int(at * SR); m = int(.03 * SR); t = np.arange(m) / SR
    rng = np.random.default_rng(4)
    out[i:i + m] = gain * (rng.normal(0, 1, m) * np.exp(-t * 420) * .5 + np.sin(2 * np.pi * 1450 * t) * np.exp(-t * 260))
    return out


def _hum(t):
    return sum(g * np.sin(2 * np.pi * f * t + p) for f, g, p in ((110, .05, 0), (165, .032, 1), (220, .024, 2), (330, .012, .5)))


def lights_off(length):    # the house hums, a switch clicks, the hum is gone
    n = int(length * SR); t = np.arange(n) / SR; cut = length * .62
    env = np.minimum(1, t / .7) * np.clip((cut + .05 - t) / .05, 0, 1)
    return stereo(_hum(t) * env + _click(n, cut, .10), 0.0)


def lights_on(length):     # click, and the hum comes back
    n = int(length * SR); t = np.arange(n) / SR
    env = np.clip((t - .25) / .5, 0, 1) * np.clip((length - t) / 1.2, 0, 1)
    return stereo(_hum(t) * env + _click(n, .2, .10), 0.0)


CUES = dict(off=(2.8, 0.1, lights_off), on=(3.0, 0.2, lights_on))


SEGMENTS = [
    dict(title='Cold open', music=None, lines=[
        ('H', "It's your first evening in an old house."),
        ('H', "The people before you have left. And in the hallway, there's a wall of switches. Dozens of them. Not one has a label."),
        ('H', "So you do what anyone would do. You flip one."),
        ('~', 'off'),
        ('H', "The kitchen goes dark. Good. You get a pen, and you write on the wall, kitchen light."),
        ('H', "Now, are you sure?", 0.5),
        ('H', "Maybe that switch runs the whole back of the house, and the kitchen is just the part you can see from here. Maybe something tripped, and it will come back by itself in a minute. You learned that something happened. You wrote down why."),
        ('H', "That small jump, from what happened to why, is what today is about. Because there's a new kind of house that all of us have started to live in, and nobody has the wiring plan.", 0.6),
        ('~', 'on'),
    ]),

    dict(title='Welcome', music='theme', lines=[
        ('H', "Hi, and welcome."),
        ('H', "The house is artificial intelligence. And the question is a simple one. How do you find out how something works, when all you can do is poke it?"),
        ('H', "Our guide is a short paper from November 2026, by Zhimin Hu and four colleagues at Georgia Tech and McGill. They make an argument. Brain scientists have been poking at something without a wiring plan for a very long time. They've been fooled in some very instructive ways. And people who study AI might skip a few of those mistakes, if they listen."),
        ('H', "We'll spend one evening in that house. You'll try five things, and each one will teach you something, and leave you with a new question. By the end, you'll have a short list you can use the next time you hear, scientists have found the part of the AI that does this or that."),
    ]),

    dict(title='Why there is no plan', music='sting', lines=[
        ('H', "First, why is there no plan? People built these things. Surely somebody knows how they work."),
        ('H', "Here's the odd part. With ordinary software, someone writes down the steps. Do this, then that. If you want to know how it works, you can read it."),
        ('H', "A modern AI isn't written that way. It starts out as a huge number of small parts, all connected, doing nothing useful. Then it's shown examples. It guesses, it's told how far off it was, and every connection is nudged a little. Then again. Millions and millions of times."),
        ('H', "What comes out the other end can write you a poem. But nobody decided which part does what. It just settled that way."),
        ('H', "So we know how it was made, and we can see every part. And still, we can't say how it does what it does. It's all there, and none of it is labelled."),
        ('H', "Why should you care? Because we'd like to know if an AI is right for a good reason, or by luck. And if it does something bad, we'd like to know what to fix. For that, you need more than a list of switches. You need to know the wiring."),
    ]),

    dict(title='Which thing am I looking at?', music='sting', lines=[
        ('H', "So, back to the hallway. Your first evening, your first mistake."),
        ('H', "You notice that one of the switches has a tiny lamp in it. And that lamp only lights up when someone is in the bathroom. You're delighted. That's the bathroom switch!"),
        ('H', "It's a natural thing to think. It responds to the bathroom, so it must be about the bathroom."),
        ('H', "People who study AI find things like this all the time. Take an AI that sorts pictures. Look at its small parts one by one, and some of them turn out to be picky. This one gets excited by aeroplanes, and hardly anything else."),
        ('H', "In 2018, a team asked the obvious next question. If a part is that picky, is it important? So they switched parts off, one at a time, and measured how much worse the AI got overall. The picky ones. And the messy ones, that respond to a bit of everything."),
        ('H', "The picky parts were no more important than the messy ones.", 0.7),
        ('H', "Brain scientists had met the same thing. In one study, monkeys had to remember which pictures they'd just seen. Some brain cells were picky about it. So the scientists blurred the recordings, until no single cell was picky any more. And if they listened to all of the cells together, they could still tell what the monkey had to remember."),
        ('H', "So it's tempting to flip all the way over, and say, single parts never matter. It's always the crowd. But that's wrong too."),
        ('H', "My favourite example in this whole story is an AI that draws churches. Church, sky, usually some trees. A team found the parts that went along with trees, and switched off twenty of them. More than half of the greenery vanished. The church stayed where it was. And where a tree had been standing in front, the AI drew in the bit of wall behind it."),
        ('H', "So sometimes it's a handful of parts. Sometimes it's a crowd. And you can't tell in advance."),
        ('H', "That's the paper's first lesson. The thing you point at, when you say, this is what explains it, is a guess. A microscope will always show you something small. That doesn't mean the answer is small."),
        ('H', "What do you do about it? You look one step up, and one step down. Found a special part? Check whether the crowd can manage without it. Found a pattern in the crowd? Check whether a few parts could do it alone."),
    ]),

    dict(title='Is anyone using it?', music='sting', lines=[
        ('H', "All right. Next, you find a thermometer on the wall."),
        ('H', "It works. It tells you the temperature in the hallway, and it's always right. And you think, ah, this must be how the heating knows when to come on."),
        ('H', "But does it? Is there a wire from that thermometer to the boiler? Or did someone hang it there forty years ago, and it's been telling the right temperature to nobody, ever since?"),
        ('H', "From the outside, those two look exactly the same. The information is there. The question is whether anybody uses it."),
        ('H', "This happens in AI in a very pure form. Here's how you look for information in there. You take the numbers inside the AI, and you train a second, much smaller program to read something out of them. Is this sentence in the past tense? Is the next word a verb? If the small program can do it, the information is there."),
        ('H', "And then it's so easy to say, the AI knows about verbs. That's how it does it."),
        ('H', "So, in 2021, a team tested that step. Their AI had been trained to fill in missing words. They found several kinds of notes in it, in those numbers. One was about what kind of word was missing. A verb, a noun, and so on. Another was about where a new phrase begins. And the small program could read both of them about equally well."),
        ('H', "Then they erased them, one at a time. Imagine taking the thermometer off the wall, and then watching the boiler."),
        ('H', "Without the note about the kind of word, the AI got much worse. It had been getting more than half of the missing words right. Now it got a third."),
        ('H', "And without the note about phrases?", 0.6),
        ('H', "Almost nothing. It lost about one word in a hundred."),
        ('H', "We could read them equally well. The AI was leaning hard on one. The other, at the end of its work, was a thermometer on the wall."),
        ('H', "I should be fair here. When they erased the phrase note deeper inside, before the AI had finished working, it did matter, a little. So it isn't that the AI never cared. It's that finding the note didn't tell you where it was needed, or whether it was."),
        ('H', "You might wonder why an AI would hold on to something useless. Another team trained AIs on sentences that were all in the past tense, so that knowing the tense could never help. Then they gave them new sentences, past and present, and looked inside. You could still read the tense, about as well as from AIs that had seen every tense. Much of it had come in with the words, which the AIs were given ready-made. It came with the house, like the thermometer."),
        ('H', "So that's lesson two. There's a difference between, it's in there, and, it's being used. If you want to know about the second one, you have to change it, and watch what happens further down the line."),
    ]),

    dict(title='The bird that sang again', music='sting', lines=[
        ('H', "Which brings us back to flipping switches. Surely that settles it. You turn something off, something breaks, and now you know what it's for."),
        ('H', "Let me tell you about a bird."),
        ('H', "The zebra finch is a small bird with an orange beak. A young male learns one song, and he sings that song for the rest of his life. So brain scientists love him. One bird, one song. If you disturb something, you can hear it."),
        ('H', "In a study from 2015, scientists briefly switched off a small spot in the finch's brain. And right away, his song fell apart. It came out badly garbled."),
        ('H', "So, that spot makes the song. Write it on the wall."),
        ('H', "But then there were other birds, in which that same spot had been destroyed. Not switched off for a moment. Gone, for good. If that's the part that makes the song, those birds should never sing properly again."),
        ('H', "Within days, the song came back.", 0.9),
        ('H', "How could that be?"),
        ('H', "The scientists' explanation goes like this. That spot sends signals to a second spot, further along, which has its own job in the song. Knock out the first, and the second is suddenly thrown off balance. That's what you hear. Not a missing singer. A neighbour in shock. Give it a few days to settle, and it can do its work again.", 0.6),
        ('H', "Think about your hallway. You flip a switch, and the music in the living room stops. Have you found the switch for the music? Or did you just make something else trip?"),
        ('H', "In AI, there's a trap that runs the other way. In one study, people switched off single parts of language models, the kind of AI that writes. And later parts partly made up for it. Not completely, and not reliably. It varied a lot, from one piece of text to the next. But it means that you could switch off something that matters, see very little happen, and walk away thinking it did nothing."),
        ('H', "So a switch can make a part look more important than it is, and it can make a part look less important than it is. Either way, what you're watching is never just that one part. It's that part, plus how everything else reacts."),
    ]),

    dict(title='Say the job first', music=None, lines=[
        ('H', "What can you do? The paper's answer is my favourite idea in it. Before you flip the switch, say out loud what job you think the part has."),
        ('H', "Here's a made-up case. You're studying an AI that can count. One, two, three, and it says, four. You turn down one part, and it gets less sure about four. Now two friends disagree. One says, that part does the counting. The other says, no, that part just makes the AI more sure of everything."),
        ('H', "And look, both of them can explain what you saw. You could do that same test a hundred times, and it would never tell you who's right."),
        ('H', "But if they each say their story first, you can find a test where the stories disagree. Ask it something with no counting in it at all. If it's the counting part, nothing should change there. If it's the confidence part, that should drop as well."),
        ('H', "So lesson three. Knowing that something matters is not the same as knowing what it does. And you only get to the second one by making a guess that could turn out to be wrong."),
    ]),

    dict(title='Where we are', music='sting', lines=[
        ('H', "Let's stop on the stairs for a moment, and look at the wall."),
        ('H', "You started out writing labels. Now, next to each one, you've got three questions. Am I looking at the right kind of thing? One switch, or the whole circuit? Is it actually used, or is it only there? And what is it for, as opposed to, what breaks when I touch it?"),
        ('H', "Suppose you've done all that. You have a list of parts, and a job for each. Is that an explanation of the house?"),
        ('H', "Not yet. You could have a perfect list of every part in a watch, and still not know how it tells the time. You'd need to know what turns what."),
    ]),

    dict(title='Two switches', music='sting', lines=[
        ('H', "For that, one switch isn't enough. And the best example here is a mouse."),
        ('H', "The mouse has learned a simple game. It gets a hint, go left, or go right. Then it has to wait. And only then can it move. So for a moment, it has to hold on to a plan."),
        ('H', "You can see that plan in its brain. There's a patch on the left side, and a matching patch on the right side, and both are active in a way that tells you what the mouse is about to do."),
        ('H', "Now, how do those two sides depend on each other? Does each one hold the plan on its own? Is one a spare? Do they keep each other going?"),
        ('H', "So, the scientists silenced one side, just for a moment. The plan on that side was knocked away. And when they let go, it came back. Quickly."),
        ('H', "Came back from where?", 0.6),
        ('H', "Then they silenced both sides at the same moment, and let go. And this time, by the end of the wait, the plan had not come back."),
        ('H', "Put those two together. One side off, it recovers. Both sides off, it doesn't. That points to something neither test could show you alone. Either side can hold the plan, and one side can help put the other one back on track."),
        ('H', "That's lesson four. A list of parts and their jobs is not yet an explanation. The explanation is in how they lean on one another. And for that, you need more than one kind of poke, and a prediction for each."),
    ]),

    dict(title='The rewired house', music='sting', lines=[
        ('H', "By now, you're a little proud of your wall. Then you go away for a month. And while you're gone, an electrician comes. You get home, and none of it matches."),
        ('H', "The kitchen light used to be on the ninth switch. Now it's on the third. So was your whole evening wasted?"),
        ('H', "It depends what you wrote down. If you wrote, the ninth switch is the kitchen, then yes, it's useless now. But if you wrote, every room has a switch, and they all run back to one box under the stairs, then that's probably still true."),
        ('H', "Something like this has been seen in AI. A team followed language models all through their training, and tested them on a small job. When John and Mary went to the store, John gave a drink to. And you'd say, Mary."),
        ('H', "In one of those models, they could point to a part that did the last step. The model spots the name that comes up twice, rules it out, and copies the other one. This part did the copying. And then, partway through training, that part just stopped doing it."),
        ('H', "But the model could still do the job, because other parts were copying too. And as far as they could measure, the steps themselves hadn't changed. Same recipe, different cooks."),
        ('H', "If you'd announced, we've found the part that does this, you'd have been right for a while, and then wrong. If you'd described the steps, you'd still be right."),
        ('H', "That's one small job, in models that are small by today's standards. The team warns that harder jobs may be different. But it gives us lesson five. Ask what stays the same. When you train it again, or make it bigger, or give it another task, which part of your explanation survives?"),
        ('H', "And notice what that does. It sends you back to the very first question. Was it the switch I should have been looking at, or the wiring? So you don't ask these questions once. You go round. Each time you come back to the start, you know a bit better what you're looking for."),
    ]),

    dict(title='How did you look?', music='sting', lines=[
        ('H', "That's all five. But there's something underneath all of them, and it's about you, not the house."),
        ('H', "What you found tonight depended, partly, on how you looked."),
        ('H', "Every tool for looking inside an AI makes choices. Take switching a part off. The next part along is still waiting for a number from it. So what do you send? A zero? An average? Whatever that part said about some other sentence? These sound like details. But for some of the most widely used tools, different choices can give you different answers, about the same AI."),
        ('H', "And there are tools that draw a beautiful picture of what an AI is looking at, where the picture turned out to have only a weak link to what the AI was really doing."),
        ('H', "So how you looked is part of what you found. Write that on the wall as well."),
    ]),

    dict(title='What a house can tell you about the world', music='sting', lines=[
        ('H', "Now, why do scientists outside of AI care about any of this?"),
        ('H', "Because some AIs are trained on nature. On proteins, on weather, on stars. They get very good at predicting. So maybe, somewhere inside, they've picked up something about nature that we don't know yet. And if you could open one up and read it, that would be a new way of doing science."),
        ('H', "It's an exciting thought. And the paper is careful with it, in a way that I like."),
        ('H', "What you find in the model, they say, is a fact about the model. It might have got to the right answer by a route that nature never takes. So what you have is not a discovery about the world. It's a very good question to ask the world. And then you have to go and ask it, with a real experiment, or with data the model has never seen."),
        ('H', "Learning one house gives you a good guess about the others on the street. You still have to go and knock."),
    ]),

    dict(title='Does it hold up?', music='sting', lines=[
        ('H', "So, what do I make of it?"),
        ('H', "First, what it isn't. There's no new experiment here. Nothing was measured. It's an argument, in a short workshop paper, and it leans on studies that other people did. And the examples all fit the argument. That's fair, but it isn't proof that following these steps gets you to better answers."),
        ('H', "I would have loved to see it done once. Take one claim about one AI, walk it through all five questions, and show us where it changes. They don't do that. And they don't really say when you're allowed to stop."),
        ('H', "And a brain is not an AI. In an AI, you can see every part, undo every change, and run the same moment again a thousand times. Brain scientists can only dream of that. So some of these traps may be easier to climb out of. But the finch is still a good warning. It shows how a clean, careful experiment, with a big, clear result, can point at the wrong thing."),
        ('H', "None of these questions is new by itself, and the authors trace where they came from. What they add is a way to fit them together, and the reminder that each step needs its own evidence."),
    ]),

    dict(title='Back in the hallway', music='sting', lines=[
        ('H', "So here you are, at the end of the evening, back in front of the switches."),
        ('H', "And here's the list. The next time someone tells you they've found the part of an AI that does something, you can ask them five things."),
        ('H', "One. Is that part the right thing to look at, or is it only the thing your tool can see?"),
        ('H', "Two. Is it used, or is it just there?"),
        ('H', "Three. Do you know what it does, or only what breaks without it?"),
        ('H', "Four. How does it lean on the others?"),
        ('H', "Five. What's still true after the rewiring?"),
        ('H', "And under all of them, a quiet one. How did you look?"),
        ('H', "If they've only done the first two, that's fine. That's how it starts. They just shouldn't write it on the wall in ink.", 0.6),
        ('~', 'chime'),
        ('H?', "Here's a question to think about. Pick something you rely on, and have never seen inside. A lift, or a bank, or your own memory. If you could switch off one piece of it for a minute, what would you learn? And what might you get wrong?", 0.6),
        ('H', "The paper, and the studies we talked about, are linked in the notes. Thank you for listening. And, good night."),
        ('~', 'off'),
    ]),
]
