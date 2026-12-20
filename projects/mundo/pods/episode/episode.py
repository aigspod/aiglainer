"""The Missing Hours: the single-host episode (about 20 min). An aigs pod extra; see projects/mundo/AGENTS.md (numbers, accuracy notes, wording
rules). Paper: arXiv:2611.30868v1 (Delefosse, Tavernier et al.).

AUDIENCE      knows AI learns from examples; has seen a rain gauge or a weather diary; no statistics
PROBLEM       much of what we know about weather is kept as one number per day, and the hours are gone
QUESTION      how do you write down hours that nobody kept?
MENTAL MODEL  a weather keeper's notebook with one line per day, and a writer who has to turn that line into a whole day
PAYOFF        don't ask for the lost day; ask for many days that could have been it, all true to the line, and see where they agree

Shape: one notebook, one writer, getting better at the job. Turn 1: the safest diary is a day that never happened. Turn 2: rain below zero. Turn 3: exact
isn't right. Return: the notebook page, with many days behind it.

Prerequisites in order: one number per day -> why hours matter -> many days fit -> the safe guess is too calm -> flat day plus gives and takes -> learned
from past hours -> many versions -> splitting the day -> negative rain -> honest doubt -> where rivals win -> what exact means.

Sources: Secs. 1-5, Tables 1-4, 8, 13, 16, Figs. 3, 6, 7, 16, App. A.1, B.3, B.4, C.3-C.5. The keeper, the notebook and the writer are our picture. "I"
marks our own reading.
"""
import numpy as np
from aiglainer.audio import SR, stereo

HOSTS = {'H': 'bella-vox'}
SPEED = 0.88
PACE = dict(same=0.5, turn=0.3, segment=1.3, question=0.35, rest=0.9)   # no 'sentence' key: lines are voiced whole

SAY = {}
VOX_SAY = {'Delefosse': '{D AH0 L AH0 F AO1 S}', 'Aymeric': '{EH1 M ER0 IH0 K}', 'Manon': '{M AA0 N OW1}', 'MUNDO': '{M UW1 N D OW0}', 'Tavernier': '{T AA0 V EH1 R N Y EY0}'}

REST = ('~', 'rest')


# ---- sound motifs: original, synthesized here (no samples) ----------------------------------------------------------
def _tone(f, dur, gain, att=.2, decay=.7):
    t = np.arange(int(dur * SR)) / SR
    x = np.sin(2 * np.pi * f * t) + .2 * np.sin(4 * np.pi * f * t) * np.exp(-1.5 * t) + .06 * np.sin(6 * np.pi * f * t) * np.exp(-3 * t)
    return x * np.minimum(1, t / att) * np.exp(-t * decay) * np.minimum(1, (dur - t) / .5).clip(0) * gain


def _place(n, parts):
    out = np.zeros((n, 2))
    for at, x, pan in parts:
        i = int(at * SR)
        x = x[:max(0, n - i)]
        out[i:i + len(x)] += stereo(x, pan)
    return out


def _lowpass(x, hz, slope=2):
    """Roll the top off in the frequency domain."""
    f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(np.fft.rfft(x, axis=0) / (1 + (f / hz) ** (2 * slope))[:, None] ** .5, len(x), axis=0)


def _rain(length, rate, seed):
    """Rain through an open window: a soft wash plus thousands of small, dull taps. rate(u): how hard it rains, 0..1, at u in 0..1."""
    n = int(length * SR); r = np.random.default_rng(seed); u = np.arange(n) / n; k = np.array([rate(v) for v in np.linspace(0, 1, 400)])
    e = np.interp(u, np.linspace(0, 1, 400), k)
    wash = _lowpass(r.normal(size=(n, 2)), 1500, 1); wash -= _lowpass(wash, 220, 1); wash *= .021 / wash.std() * e[:, None] ** 1.2
    taps = np.zeros((n, 2))
    for _ in range(9000):
        v = r.uniform(0, .97)
        if r.random() > rate(v):
            continue
        m = int(r.uniform(.01, .03) * SR); t = np.arange(m) / m
        x = np.convolve(r.normal(size=m), np.ones(9) / 9, 'same') * np.sin(np.pi * t ** .35) * np.exp(-4 * t) * r.uniform(.15, 1) ** 2.5
        i = int(v * n); x = x[:max(0, n - i)]; taps[i:i + len(x)] += stereo(x, float(r.uniform(-.8, .8)))
    taps = _lowpass(taps, 1800, 2) * .05
    g = np.minimum(1, np.arange(n) / (.4 * SR)) * np.minimum(1, np.arange(n)[::-1] / (.7 * SR))
    return (wash + taps) * g[:, None]


def _hump(u, m, w):
    return np.exp(-((u - m) / w) ** 2)


def drops(length):        # one day's rain: almost dry, one hard shower, almost dry
    return _rain(length, lambda u: .05 + .95 * _hump(u, .58, .13), 6)


def drops2(length):       # about the same rain, another day: two showers with a clear gap
    return _rain(length, lambda u: .02 + .62 * _hump(u, .18, .1) + .62 * _hump(u, .76, .1), 9)


def split(length):        # one low note becomes two, four, eight
    n = int(length * SR); parts = []
    for lev, (at, fs) in enumerate(((0, [130.81]), (1.1, [196.0, 261.63]), (2.2, [329.63, 392.0, 523.25, 587.33]), (3.3, [659.26, 783.99, 880.0, 1046.5, 659.26, 783.99, 880.0, 1046.5]))):
        step = 1.1 / len(fs) if lev else 0
        for i, f in enumerate(fs):
            parts.append((at + i * step * .9, _tone(f, min(2.4, length - at - i * step), .05 / len(fs) ** .45, att=.02 if lev else .2, decay=1.1 + .5 * lev), 0 if not lev else -.6 + 1.2 * i / (len(fs) - 1)))
    return _place(n, parts)


CUES = dict(drops=(4.2, 0.4, drops), drops2=(4.2, 0.4, drops2), split=(5.6, 0.4, split))


SEGMENTS = [
    dict(title='Cold open', music=None, lines=[
        ('H', "Picture a weather station, a long way from anywhere. One person keeps it."),
        ('H', "Every morning, they walk out to the rain gauge, see how much water is in it, and tip it out. Then they go back inside, and write one number in a notebook."),
        ('H', "Eleven millimeters. That's it. That's yesterday."),
        ('~', 'drops'),
        ('H', "But what kind of yesterday was it? Did it drizzle from dawn until midnight? Or was it dry all day, with one hour in the afternoon when you couldn't see across the road?"),
        ('H', "The notebook doesn't say. It can't. The hours went out with the water."),
        ('H', "So here's the question for today. How do you write down hours that nobody kept?", 0.6),
    ]),

    dict(title='Welcome', music='theme', lines=[
        ('H', "Hi, and welcome."),
        ('H', "Today's paper tries to do that with AI. It's from a team in Paris. Aymeric Delefosse and Manon Tavernier share first place on the list of authors. It came out in November 2026, and the version we're reading is a preprint."),
        ('H', "I like this one because it starts as a problem about rain, and it turns into a problem about honesty. What do you say, when someone asks you for something that can't be known?"),
        ('H', "There's a good answer that's wrong, some rain that falls upwards, and a promise that never gets broken. Let's start with the notebook."),
    ]),

    dict(title='One number a day', music='sting', lines=[
        ('H', "You might think this is an old problem. Today we've got satellites, and radar. Surely everything's kept."),
        ('H', "It isn't. Think about a climate simulation. A computer works through the weather of the whole planet, in small steps, for a hundred years or more. And all that weather has to go somewhere."),
        ('H', "There's too much of it. So what's often saved is a summary. One average for each day. Sometimes one for each month. The computer worked out the hours. Then it let them go."),
        ('H', "It's the keeper's notebook again, just a very big one."),
        ('H', "And the hours matter. Soft rain all day is good for a field. The same water in one hour can fill a street. A daily average can hide a downpour, and it can hide a night that never cooled down."),
        ('H', "So people would love to have the hours back. And here's the trouble. An average throws things away for good. A lot of different days would leave exactly the same number in the book."),
        ('H', "Here's one."),
        ('~', 'drops'),
        ('H', "And here's another. The very same number of drops."),
        ('~', 'drops2'),
        ('H', "Two different days. One line in the notebook. So if I asked you to choose between them, how would you do it?"),
    ]),

    dict(title='The safe answer', music=None, lines=[
        ('H', "Let's hire a writer. The job is simple to describe. I hand you a line from the notebook, and you write me the day."),
        ('H', "And say I grade you. Every morning I find out what really happened, hour by hour, and I mark you down for every hour you got wrong. And if you miss by twice as much, it costs you four times as many marks."),
        ('H', "What would you do?", 0.5),
        ('H', "Say the line tells you there was a storm. And from experience, half the time it's a morning storm, and half the time it's an evening one."),
        ('H', "If you write morning, and it was evening, you're wrong twice. You've put a storm where there wasn't one, and you've missed the one there was."),
        ('H', "So you learn to play it safe. You write a bit of rain in the morning, and a bit of rain in the evening. You're never very wrong. Your grades go up."),
        ('H', "And look at what you've written. It's the one day that certainly didn't happen. There was one big storm. You've written two half-hearted ones."),
        ('H', "That's not a silly mistake. It's the best possible answer, if you're only allowed one, and you're graded that way. It's what a lot of AI learns to do."),
        ('H', "The paper has a neat result about this. This safe answer does match the notebook. Add up the hours, and you get the right number. But take lots of days together, and it's too calm. And it's too calm by exactly the part that the notebook leaves open."),
        ('H', "So the safe writer doesn't just lose the storms. The safe writer hides the fact that anything was uncertain."),
    ]),

    dict(title='Giving and taking', music='sting', lines=[
        ('H', "So, a better writer. The team calls theirs MUNDO, and it works like this."),
        ('H', "It starts with the dullest day you can write. Eleven millimeters, spread perfectly evenly over twenty-four hours. It's boring. But it's true to the notebook."),
        ('H', "Then it starts to give and take. A little more rain at four o'clock. But that rain has to come from somewhere, so it comes out of the morning. More in one hour, less in another."),
        ('H', "That's the rule. Whatever you give, you take. So whatever the writer does to the day, the line in the notebook stays true. It isn't nearly true. It's true by arithmetic."),
        ('H', "I find that rather lovely. Usually we train an AI, and hope it behaves. Here, there's one thing that can't go wrong, because the arithmetic won't let it."),
        ('H', "Now, the basic version gets that arithmetic at the very end, as a correction. And the team gave the rival systems the same correction, to be fair to them. So the rule isn't the whole story. You can keep the rule, and still write a terrible day. All the rain at three in the morning, every time. The sum's fine. The weather's nonsense."),
        ('H', "So the writer has to learn what days are like. And for that, it reads. Thirty-seven years of hourly weather over Europe, from a careful reconstruction of the past. Every hour, the whole map. It learns that storms travel. That the afternoon is warmer than the night. That rain comes in bands, and in patches."),
        ('H', "And I've made it sound as if it only gets the rain. It gets more. The day's average wind, the temperature, the pressure, and how damp the air is. The averages for the day before, and the day after. The date. Where the mountains are, and the sea. It does all of that together, for every spot on the map."),
    ]),

    dict(title='Less than no rain', music=None, lines=[
        ('H', "I said the writer gives and takes. A bit more at four o'clock, a bit less at nine."),
        ('H', "But what if nine o'clock was nearly dry to begin with? Take a little out, and now there's less than nothing. It's raining upwards."),
        ('H', "That really happened. And it wasn't rare. Before they dealt with it, about one in four of its hourly rain values came out below zero."),
        ('H', "The arithmetic was perfect. The average matched the notebook to several decimal places. And it was describing something that can't exist."),
        ('H', "Several other systems had the same trouble, a little less often. And the rule can't help. The rule only knows about the average. It's never heard of rain."),
        ('H', "The fix is simple enough. Anything below zero becomes zero. But now you've got a little too much water. So you take a touch off all the hours, and you check for zero again, and you keep adjusting until it all adds up."),
        ('H', "And after that, the rain wasn't only possible, it was more accurate as well."),
        ('H', "I think that's the most useful moment in the paper. Because it shows you what a promise is worth. The promise was never broken. It just wasn't a promise about everything."),
    ]),

    dict(title='Roll the dice', music='sting', lines=[
        ('H', "Now for the part that fixes the safe writer."),
        ('H', "Before it starts, MUNDO rolls the dice. That's really how it works. It's handed some random numbers, and they nudge it towards one day rather than another. This time, a morning storm."),
        ('H', "Ask again. New dice. This time, it's the evening."),
        ('H', "Each one is a whole day. Each one is true to the notebook. And if you ask for twenty-four of them, which is what the team did, you've got something much better than one safe answer. You've got a crowd."),
        ('H', "It's graded differently, too. It has to be close to what happened. But it also has to vary. If every roll gives the same day, it's marked down."),
        ('H', "They show one real example, a day of rain over Europe. There's a big band of rain sweeping over Scandinavia. And in both of the days they show from the AI, it's there. It sweeps through much as it did in the real record."),
        ('H', "Then there are the small showers, around the Mediterranean. They turn up in different places each time. And the record has them somewhere else again."),
        ('H', "And I think that's as it should be. It doesn't settle on one story. When the crowd agrees, the AI is telling you it's confident. When the crowd scatters, it's telling you it doesn't know."),
        REST,
        ('H', "So that's our writer. It keeps its promise. It's read a lot of weather. And it'll write you as many days as you like."),
        ('H', "But there's still a question about how to write a day. Do you do it all in one go?"),
    ]),

    dict(title='Morning and afternoon', music='sting', lines=[
        ('H', "Because twenty-four hours is a lot to settle at once. And there's another way, which I think is how most of us would do it."),
        ('H', "Start with one question. How much of it fell before noon, and how much after?"),
        ('H', "That's a small question. Say it was mostly the afternoon. Good. Now take the afternoon by itself. Was it early, or late? Then take that piece, and split it again."),
        ('~', 'split'),
        ('H', "The team built a second version that does exactly this. Halves, then quarters, then pieces of three hours. And then each of those is split in three, and there are your hours."),
        ('H', "And at every split, the same rule. Give and take. The pieces always average back to the one they came from. So the promise holds all the way down."),
        ('H', "So which is better? They tried both on past weather over Europe, and scored them the way I said. Be close, and vary enough. The splitter did better. Its error was about twelve percent lower than the version that does the day in one go."),
        ('H', "It also moved better. From one hour to the next, the one-go version was a bit too jumpy. The splitter was almost exactly right."),
        ('H', "Now, be careful with that. There are four splits, and each has its own AI. So the splitter is four times as big. Did it win because splitting is clever, or because it's larger? The authors say themselves that this test can't tell you."),
        ('H', "They do have a fairer test, though. It isn't on weather. It's on a swirling fluid, inside a computer, with the same puzzle. Only the averages are kept, and you have to fill in the moments between. There, they changed the number of splits, and kept the total size about the same."),
        ('H', "And what would you guess?", 0.5),
        ('H', "The error went up. With the most splits, by about twenty-three percent."),
        ('H', "So splitting made it worse? By that measure, yes. But there's something else you can ask."),
    ]),

    dict(title='How sure are you?', music=None, lines=[
        ('H', "When a writer gives you a whole crowd of answers, you can ask whether the crowd is honest."),
        ('H', "Suppose it tells you, I'm ninety percent sure that it's between two and five millimeters. Fine. Let's check, over and over. Was the truth in there nine times out of ten?"),
        ('H', "If it was only there seven times out of ten, then the writer isn't ninety percent sure. The writer's just confident. And I think we've all met someone like that."),
        ('H', "On the fluid, they checked a whole range of promises like that. In one go, they were off by nearly ten points out of a hundred, on average. With five splits, they were off by two."),
        ('H', "So that's the trade. A worse score overall. But promises you can trust a good deal more."),
        ('H', "Which would you rather have? I think it depends what you want it for. If you're filling in a picture, perhaps the closer one. If you're deciding how high to build a wall by a river, I'd want the one that knows what it doesn't know."),
        ('H', "It's not a law, mind you. They tried many settings. Splitting often helped, and sometimes it didn't. And on the weather over Europe, even the splitter was still a bit too sure. Its days were too alike. The spread was about four fifths of what it should have been."),
        ('H', "The rivals managed about half."),
    ]),

    dict(title='Does it always win?', music='sting', lines=[
        ('H', "About those other systems. They're cousins of the AI that makes pictures. They start from pure static, like an untuned television, and clean it up, step by step, until there's a day."),
        ('H', "On the weather over Europe, MUNDO beat them clearly. Even the one-go version had about a fifth less error than the better of them. And it's a good deal faster, because it doesn't have all that static to clean up."),
        ('H', "But not everywhere. There's a famous toy world that weather scientists use. It's three dozen numbers in a ring, each pushing on its neighbours, and it's as unpredictable as you like. On that, given only averages, one of the static-cleaners got the better score. In every one of the harder tests."),
        ('H', "The authors put that right in their tables, and I'm glad they did. So don't take home that one kind of AI has won. Take home that it depends on the weather."),
        ('H', "And let me tell you the result I liked best, because it's so quiet."),
        ('H', "They looked at temperature, hour by hour, and averaged over the test days. At a spot well inland, it had written a cold early morning and a warm afternoon. About the right size, and at about the right time. Very good."),
        ('H', "Then they looked at a spot out over the Atlantic. There, the air hardly warms or cools in an average day. And the AI had written almost nothing. Hour after hour, barely a change."),
        ('H', "I think that's a good writer. It's not just someone who can write a storm. It's someone who knows when to leave things alone."),
    ]),

    dict(title='Exactly, and not exactly', music=None, lines=[
        ('H', "Before we finish, I want to be careful with one word. Exact."),
        ('H', "You'll see it all through the paper, and it's fair. Every day this thing writes is exactly true to the average. But that's all it's exact about."),
        ('H', "It hasn't found the lost hours. Nothing can. It's written hours that fit. And the better it gets, the easier that is to forget. It'll hand you a map of rain at three in the afternoon, with every little shower drawn in. And it'll look like a record. It's not a record. It's a good guess, in the handwriting of a record."),
        ('H', "So I'd never look at just one. If you only ask for one day, you're back with the writer who pretends to know. Ask for the crowd. And remember that even a crowd can agree, and be wrong."),
        ('H', "And there's one more thing to say. In every test here, they had the hours all along. They hid them, so that they could mark the answers. The place where you'd really want this is those big climate simulations, where there's nothing to check against. They haven't done that yet. They'd like to."),
    ]),

    dict(title='The notebook, again', music='theme', lines=[
        ('H', "So let's go back to the weather station. It's evening. The notebook's open on the table. Eleven millimeters."),
        ('H', "How do you write down hours that nobody kept?"),
        ('H', "You can write the safe day, with half a storm in the morning, and half in the evening. Good marks. Wrong day."),
        ('H', "Or you can do this. You take the number seriously, and you never break it. You learn everything you can about how days go. Then you write one. And another. And another."),
        ('~', 'drops'),
        ('H', "And you leave them all there, in a stack, behind that single line. Nobody can say which one it was. But you haven't hidden anything. Where they agree, you've said so. And where they don't, you've said that too."),
        ('H', "I don't think that's second best. I think that's what knowing something really looks like."),
    ]),

    dict(title='A question to think about', music='sting', lines=[
        ('H', "Here's one to take with you."),
        ('~', 'chime'),
        ('H?', "Think of something you only know as an average. How many different stories could be hiding behind it, and which one have you been picturing?"),
        ('H', "The paper's linked in the show notes, with the numbers and the details I skipped. Thanks for listening.", 0.9),
    ]),
]
