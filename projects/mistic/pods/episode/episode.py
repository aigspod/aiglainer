"""The Five-Day El Niño: the single-host episode (about 20 min). An aigs pod extra; see projects/mistic/AGENTS.md (numbers,
our reading, wording rules). Paper: arXiv:2612.16160v2 (Bommer et al.).

AUDIENCE      knows AI learns from examples and has heard of El Niño and hurricanes; not how either works, not what a network's
              inside looks like, nothing about probes or steering
PROBLEM       AI weather models forecast well, but nobody can simply read off whether they learned how weather works, and some
              of their forecasts (strong hurricanes) are off in a known way
QUESTION      if you push one idea inside the machine and the right weather follows, does the machine know how weather works?
MENTAL MODEL  an orchestra seated like a map: a listener who learns to hear the Pacific (the probe), slips of paper handed to
              every player (the push), a melody that moves across the chairs (a storm), a coach (the trained patch)
PAYOFF        ask who got the slips: a push can only tell you what the machine worked out if you know what you handed it

Shape: two acts and a return. Act one, the push works (El Niño). Act two, the same push fails (hurricanes), and the failure
teaches us to ask where the slips went. Return: ask that about act one. Story craft: one image planted early and paid off late;
every turn is a "but" or a "so".

Prerequisites in order: El Niño as a warm ocean + shifted rain -> a forecaster that learned from examples, six hours at a
time -> numbers inside, laid out like a map -> a listener (probe) -> slips (push) -> result, size, controls -> weak hurricanes ->
push fails, fixed chairs -> coach, random start, the straight line -> pressure, satellite -> who got the slips -> verdict.

Sources: Sec. 2.1-2.3, Tables 1, 2, C3, C6-C8, D2, D6, D7, D9; App. B1, C3, C5, C6; Sec. 4.2.3-4.3. NOAA ONI table and ENSO
discussion (Dec 10, 2026). "In our reading" marks our own reasoning. The orchestra is our picture.
"""
import numpy as np
from aiglainer.audio import SR, stereo

HOSTS = {'H': 'bella-vox'}
SPEED = 0.88
PACE = dict(same=0.5, turn=0.3, segment=1.3, question=0.35, rest=0.9)   # no 'sentence' key: lines are voiced whole

SAY = {}
VOX_SAY = {'Philine': '{F IH0 L IY1 N AH0}', 'Bommer': '{B AA1 M ER0}'}

REST = ('~', 'rest')


# ---- sound motifs: original, synthesized here (no samples) ----------------------------------------------------------
def _tone(f, dur, gain, att=0.02, decay=1.6):
    t = np.arange(int(dur * SR)) / SR
    x = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t) * np.exp(-3 * t) + 0.1 * np.sin(6 * np.pi * f * t) * np.exp(-6 * t)
    return x * np.minimum(1, t / att) * np.exp(-t * decay) * np.minimum(1, (dur - t) / 0.08).clip(0) * gain


def _place(n, parts):
    out = np.zeros((n, 2))
    for at, x, pan in parts:
        i = int(at * SR)
        x = x[:max(0, n - i)]
        out[i:i + len(x)] += stereo(x, pan)
    return out


def push(length):         # one note climbing in small even steps, and others, off to the sides, joining in
    n = int(length * SR)
    up = [293.66, 329.63, 349.23, 392.00, 440.00, 493.88]
    parts = [(0.28 * k, _tone(f, 1.5, 0.045), 0.0) for k, f in enumerate(up)]
    parts += [(0.95, _tone(587.33, 2.2, 0.022, att=0.15), -0.7), (1.35, _tone(739.99, 2.0, 0.020, att=0.15), 0.7)]
    return _place(n, parts)


def sink(length):         # one note jumps up, then settles back a little lower than it began
    n = int(length * SR)
    return _place(n, [(0.0, _tone(293.66, 0.9, 0.045), 0.0), (0.45, _tone(440.0, 0.8, 0.045), 0.0),
                      (0.95, _tone(293.66, 0.8, 0.036), 0.0), (1.35, _tone(277.18, 1.2, 0.034), 0.0)])


CUES = dict(push=(3.2, 0.3, push), sink=(2.5, 0.3, sink))


SEGMENTS = [
    dict(title='Cold open', music=None, lines=[
        ('H', "It's December 2026, and the tropical Pacific Ocean is running a fever."),
        ('H', "It's called El Niño. A huge patch of ocean, almost three degrees Celsius warmer than usual. By the usual measure, that's the highest autumn reading since the records began, in 1950."),
        ('H', "That took months to build."),
        ('H', "I want to tell you about a different El Niño. This one played out in a five-day forecast, inside an artificial intelligence that predicts the weather."),
        ('H', "It started from the same weather maps as always. But a team of scientists reached inside, while it was working, and pushed.", 0.5),
        ('H', "And its ocean warmed. The moisture in its air shifted. Its trade winds weakened. A lot like the real thing."),
        ('H', "So here's the question for today. If you push one idea inside a machine, and the right weather follows, does the machine know how weather works?", 0.6),
        ('H', "It matters, because we're starting to rely on these machines, and the weather ahead won't always look like the weather they learned from."),
    ]),

    dict(title='Welcome', music='theme', lines=[
        ('H', "Hi, and welcome."),
        ('H', "The paper is by Philine Bommer and colleagues. It came out this month, and it's still under review."),
        ('H', "It has two halves. In the first, the push works beautifully. In the second, the same approach fails. And I think the failure is the key to understanding the success."),
        ('H', "We went through their numbers."),
        ('H', "So I'll tell you what holds up, and where we have doubts of our own."),
    ]),

    dict(title='The fever', music='sting', lines=[
        ('H', "Let's start with the ocean."),
        ('H', "In a normal year, steady winds, the trade winds, blow west across the tropical Pacific. They pile up warm water on the Asian side. Warm water feeds rain, so that's where the big rains fall, around Indonesia."),
        ('H', "Every few years, those winds weaken. The warm water spreads back east. And the rain goes with it."),
        ('H', "That's El Niño. And because it moves so much heat and rain, it tugs on weather far beyond the Pacific. There's an opposite, too, when the middle of the ocean runs cool. That's La Niña."),
        ('H', "The thing to hold on to is this. El Niño is a package. Warm water, shifted rain, weaker winds. They come together, because each one pushes on the others."),
        ('H', "So if a machine really knew how El Niño works, you'd expect it to know the whole package."),
    ]),

    dict(title='The forecaster nobody can read', music=None, lines=[
        ('H', "Now, the machine. It's called Aurora, and it was built by Microsoft."),
        ('H', "For decades, forecasts came from physics. People wrote down the laws of moving air and heat, and a supercomputer worked through them."),
        ('H', "Aurora wasn't given those laws. It was shown decades of past weather, rebuilt hour by hour from old observations, again and again. Here's the state of the world. Guess it six hours later. Wrong? Adjust. Try again."),
        ('H', "To look five days ahead, it takes its own six-hour guess, and guesses from that. Then again. Twenty little steps."),
        ('H', "Forecasters built this way are now among the best in the world. But they come with an odd problem. Ask a physics model why it said rain, and you can trace the laws. Ask Aurora, and what you have is more than a billion numbers, with no labels on them."),
        ('H', "That matters. A machine can be right for the wrong reasons. You'd want to know whether it learned how weather works, or only what usually comes next."),
        ('H', "So how do you look inside?", 0.5),
    ]),

    dict(title='The listener', music='sting', lines=[
        ('H', "Picture an orchestra. An absurdly large one. One hundred and thirty-three million players."),
        ('H', "That's roughly how many numbers Aurora is juggling, partway through each six-hour guess, at the point where the scientists did most of this work. Each number is a player, and each one can go up or down."),
        ('H', "And this orchestra is seated like a map. The players for Peru sit in Peru. Some chairs belong to the surface. Others belong to the air above it."),
        ('H', "The orchestra is my picture. But the map is real. That's how Aurora keeps its numbers."),
        ('H', "Now bring in a listener. This listener knows nothing about weather. They hear the orchestra play for hundreds of different days, and each time, we tell them one thing. How warm Aurora expects the middle of the Pacific to be."),
        ('H', "After a while, they can do it by ear. Some players matter more, some less, and the listener learns the right mix. In research, a listener like that is called a probe."),
        ('H', "And it worked. On days it had never heard, the probe could tell how warm Aurora's Pacific was, with a typical error of about half a degree."),
        ('H', "So the idea is in there. Somewhere in all that sound, Aurora is keeping track of El Niño."),
        ('H', "But hearing it isn't the same as knowing that it matters. Maybe the rest of the orchestra ignores it. To find out, you have to touch something."),
    ]),

    dict(title='The push', music=None, lines=[
        ('H', "Here's the clever part. The listener's recipe says which players to add up, and which to subtract, to get the warmth of the Pacific."),
        ('H', "So turn the recipe around. Write every player a slip of paper. You, a touch louder. You, a touch softer. A hundred and thirty-three million slips. They go to the surface, and to the air. Remember that. We'll come back to it."),
        ('H', "It's a trick from chatbot research, and it's called steering. In 2024, the company Anthropic turned up one idea inside its chatbot, the idea of the Golden Gate Bridge. And it kept bringing up the bridge, whatever you asked."),
        ('H', "Here, the idea is a warm Pacific. Hand out the slips at every one of the twenty steps, and let the orchestra play on.", 0.5),
        ('~', 'push'),
        ('H', "The ocean warmed. And it kept on warming, a bit more with every step."),
        ('H', "And the package came with it. Moisture gathered over the middle of the Pacific, and thinned out around Indonesia. The trade winds weakened. Air pressure shifted."),
        ('H', "The authors laid those changes next to the pattern from real El Niño days. For moisture, on a scale where one is a perfect match in shape, it scored almost zero point nine. And zero would be no match at all."),
        ('H', "Then they turned the slips over. Louder became softer. And a forecast that began in an El Niño slid into a La Niña. They tried it both ways, El Niño to La Niña, and La Niña to El Niño. Seventy-five forecasts. All of them flipped."),
        REST,
        ('H', "Now, how big was this?"),
        ('H', "By day five, the strongest push had warmed that patch of ocean by more than eight degrees. An ordinary El Niño, in the records they used, is a bit over one."),
        ('H', "So this is a cartoon El Niño. About six times life size. The right shape, drawn with a very thick pen. That's fine for a test. But keep in mind that the scores I just gave you judge the shape, not the size."),
    ]),

    dict(title='Two checks', music='sting', lines=[
        ('H', "You might be suspicious. Push a machine that hard, and surely something happens."),
        ('H', "So they tried random slips. At a gentler setting, the real recipe warmed the Pacific by about a degree and a half. Random slips, just as strong, moved it by less than a hundredth of a degree. So it isn't just the force. It's the recipe."),
        ('H', "Then they tried something more obvious. Forget the inside. Change the weather map you feed in. Paint that patch of ocean three degrees warmer, right at the start, and let the forecast run.", 0.5),
        ('~', 'sink'),
        ('H', "Aurora shrugged it off. The patch ended up very slightly cooler than if they'd left it alone, and the moisture pattern came out wrong."),
        ('H', "I'd be a little careful with that comparison, though. The painted map was one change, at the start, to the sea surface alone. The slips went out twenty times. So it isn't quite a fair race."),
        ('H', "Still, that's the end of the first half, and it's a striking one. An idea you can find, and push, and the weather around it changes too. So the natural next thought is, could you use this to fix something?"),
    ]),

    dict(title='The weak hurricanes', music='theme', lines=[
        ('H', "Aurora has a known weakness. Its hurricanes are too gentle."),
        ('H', "It can track a storm across an ocean. But in the strongest ones, the real winds are far fiercer than the winds it predicts. Other AI forecasters do this too. One likely reason is that the past weather they learned from is blurry, and it smooths the fiercest storms away."),
        ('H', "That's not a small thing. Whether you board up a window or leave town depends on how strong that wind will be."),
        ('H', "So, same plan. Bring in a listener. Have it learn the sound of a strong storm. Write the slips. Make the weak storms stronger."),
        ('H', "And it fell apart at the first step. The listener could barely hear it. Its guesses at a storm's strength were poor, in every ocean they tried."),
        ('H', "They pushed anyway. Across the storms they tested, a day ahead, it made essentially no difference."),
        ('H', "Why would El Niño be so easy, and a hurricane so hard?", 0.5),
        ('H', "Remember how the orchestra is seated. Every chair is a spot on the map, and the chairs don't move."),
        ('H', "El Niño is enormous, and it stays put. The listener can attend to the same chairs every day. But a hurricane travels. In five days, it might cross a thousand kilometres of ocean. The tune passes from chair to chair to chair."),
        ('H', "So which players had the listener picked? When the authors looked, they found chairs picked from all over the world. In the two maps they show, most of the weight wasn't even in the storm's own ocean. It seems to have been guessing from distant clues."),
        ('H', "They tested that directly. Silence the listener's chosen players, and the storm's wind changed no more than if you'd silenced players at random."),
        ('H', "That's the lesson of the whole paper, for me."),
        ('H', "A player can be a good clue to the tune without being the one who's playing it."),
    ]),

    dict(title='The coach', music='sting', lines=[
        ('H', "So the authors tried something else, and this one worked. Partly. The question to keep in mind is whether it beats simply correcting the forecast once it's finished."),
        ('H', "Instead of fixed slips, think of a coach. A small add-on, at one stage inside Aurora, with a few thousand numbers of its own. It listens to what's being played right now, and answers. And it's trained. It practises on past storms, and gets corrected against the official record of how strong they really were."),
        ('H', "With the coach, the error in peak wind fell by about a quarter, a day ahead. Five days out, by about a sixth."),
        ('H', "That's a real gain. But two things in the paper take some of the shine off it."),
        ('H', "First. The coach was given a head start. It began with the listener's recipe. So the authors asked, what if it starts from random numbers instead? It ended up about as good, or better. The recipe gave it a faster start. It didn't make it smarter."),
        ('H', "Second, the humble rival. Forget the inside of the machine. Take Aurora's finished number, and correct it by a simple rule. If it usually comes in low, nudge it up by that much. Weather services have done this for half a century."),
        ('H', "On peak wind, in the Atlantic and the western Pacific, the simple rule clearly won. Everywhere else, it was too close to call."),
        ('H', "So why reach inside at all?", 0.5),
        ('H', "Because a hurricane is a package, too. The fierce wind and the low pressure at its heart belong together. The simple rule changes one number and leaves everything else alone. You get a new wind, with the old storm around it."),
        ('H', "The coach works further back, before the forecast is finished. When it clearly strengthened the wind, the pressure usually fell as well, somewhere between seven and nine times out of ten, depending on the ocean."),
        ('H', "That's the best argument for fixing things on the inside."),
        REST,
        ('H', "Then they brought in one last witness. Satellites with radar, that can see the wind on the sea surface right through the clouds."),
        ('H', "Compared with the radar, the peak wind did get closer. But the map of the wind, the shape of the storm, got worse. On that same scale, where one is a perfect match, it dropped from about zero point eight to about zero point six. The correction left rough, blocky marks on the storm."),
        ('H', "It had been trained on one number, the peak."),
        ('H', "And it found a way to please that number."),
    ]),

    dict(title='Who got the slips?', music='theme', lines=[
        ('H', "Let's go back to the Pacific."),
        ('H', "The hurricanes taught us to ask a question. Who, exactly, got the slips? I'd like to ask that about El Niño too. This part is our reading, not the paper's."),
        ('H', "Remember how the listener learned. It heard hundreds of days, warm ones and cool ones. And its recipe is built out of those days. It's a mix of how the whole orchestra sounded, some added, some taken away."),
        ('H', "But think about what an El Niño day sounds like. It isn't only the ocean that's different. The moisture is in a different place. The winds are weak. The whole orchestra sounds different."),
        ('H', "So when the slips went out, they didn't go only to the ocean. They went to the air as well."),
        ('H', "To be fair, the recipe does lean towards the surface. But most of this orchestra sits in the air, and by the paper's own numbers, so did more than half of the push."),
        ('H', "You see the problem.", 0.4),
        ('H', "We pushed, and the moisture moved. It's tempting to say, look, it knows that a warm ocean moves the rain. But maybe the push changed the air directly."),
        ('H', "Did the machine work out the consequences? Or did we give it the answer along with the question?", 0.6),
        ('H', "I don't think the paper settles that. There are hints both ways."),
        ('H', "Here's one reason to think the machine did some of the work. They also tried pushing much earlier in the calculation, close to the start, and a similar pattern came out at the end. Aurora had nearly all of its work still to do."),
        ('H', "And here's a reason for doubt. The match wasn't complete. When they pushed towards La Niña, the clouds over the tropical Pacific hardly followed the real pattern at all."),
        ('H', "Here's the test I'd love to see. Warm only the ocean's surface, gently, at every one of the twenty steps. Don't touch the air at all. Then sit back, and listen for whether the rain comes in by itself."),
        ('H', "If it does, that's a machine that has learned something about how the weather fits together."),
    ]),

    dict(title='Verdict', music=None, lines=[
        ('H', "So. If you push one idea inside a machine, and the right weather follows, does the machine know how weather works?"),
        ('H', "Here's where I've landed."),
        ('H', "El Niño is in there. You can find it, you can push it, and the weather around it changes in a pattern we recognise. You'd never learn that just by looking at forecasts."),
        ('H', "Whether Aurora knows why those things go together is still open. A push only tells you what the machine worked out if you know what you handed it."),
        ('H', "And as a repair kit, it isn't ready. The simple push couldn't fix a hurricane. The trained one could, partly, but it roughened the storm, and on peak wind alone, it never clearly beat the simple rule."),
        ('H', "I like this paper, though, and one reason is that I could tell you all of that. The authors tried the random start, and the simple rule, and the satellite. They published the parts where their own method loses. And the code is out there, so someone can go and run that test."),
    ]),

    dict(title='A question to think about', music='sting', lines=[
        ('H', "One question to take with you."),
        ('~', 'chime'),
        ('H?', "If you could hand out slips to only one part of the orchestra, which part would you choose, and what would you listen for?"),
    ]),

    dict(title='Back to the Pacific', music=None, lines=[
        ('H', "Out in the real Pacific, the fever is still running. Forecasters expect this El Niño to peak in the next month or two."),
        ('H', "Nobody is pushing it. The ocean, the wind and the rain are changing one another."),
        ('H', "That's the thing we'd like to find inside the machine.", 0.5),
        ('H', "The paper is linked in the show notes, with the details I skipped. Thanks for listening."),
    ]),
]
