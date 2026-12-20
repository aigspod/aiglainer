"""Watch This AI Split a Day: what Michael says over each scene. Facts: arXiv:2611.30868v1 (source per scene) via projects/mundo/AGENTS.md.
The tank of water and its day are invented (our illustration); the split sizes, scores and curves are the paper's.

AUDIENCE      knows AI learns from examples; nothing about downscaling
PROBLEM       one number per day is kept, and guessing 24 hours from it at once is a lot of guessing
QUESTION      is it better to guess a whole day at once, or to split it, and split it again?
MENTAL MODEL  a tank of water: drop in a wall, let the water shift, never spill any
PAYOFF        many small choices, each keeping its promise; mostly better at knowing what it doesn't know, not always closer to the truth

Prerequisites in order: one number per day -> 24 hours to guess -> first split (how the day leans) -> quarters, eighths, hours -> nothing spills at any
level -> the one-go rival -> real weather -> the size confound -> a fair test on fluid -> error up, honesty up.
"""

VOICE = 'michael-onyx'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    dict(scene='ColdOpen', smax=1.5, hold=0.6, beats=[
        (0.6, "Here's a whole day of rain, in one tank. Your job is to pour it into twenty-four glasses, one for each hour, so it looks like a real day."),
        (11.0, "That's a lot to decide at once. So don't. Drop in one wall, and ask a smaller question. How much fell before noon, and how much after?"),
        (21.5, "There's an AI that fills in missing weather this way. One split at a time."),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "It comes from a team in Paris. The paper is a preprint, from November 2026."),
    ]),
    # Sec. 1
    dict(scene='Why', hold=0.5, beats=[
        (0.6, "Why would weather go missing? Because keeping every hour takes a lot of space. Climate records often hold just one number per day, the average."),
        (11.0, "But a flood planner needs the hours. So this AI takes the day's averages, the averages around it, the season, and the landscape, and it fills the hours in."),
    ]),
    # Table 1: 24 = 2, 2, 2, 3, coarse to fine; Sec. 3.5, Eqs. 10-11; App. C.4 four networks
    dict(scene='Cut', hold=0.5, beats=[
        (0.6, "So, the first split. One day becomes two halves, twelve hours each. The AI decides how the water shifts. This time, more of it goes to the afternoon."),
        (12.0, "There are many ways it could shift. Ask again, and you'd get another one. But look at the tank. Nothing spilled. The two halves still average out to the day."),
    ]),
    dict(scene='Cascade', hold=1.0, beats=[
        (0.6, "Now do it again. Two halves become four quarters, six hours each."),
        (8.0, "Four become eight. Three hours each."),
        (14.5, "And the last split is in three. Eight times three. Twenty-four hours."),
        (23.0, "Each split has its own AI. The first one splits days into halves. The last one splits three hours into single hours. Each has one small job."),
    ]),
    dict(scene='Promise', hold=0.5, beats=[
        (0.6, "And every split keeps the same promise. Whatever one piece gains has to come out of the others."),
        (9.0, "So go back up. The hours average to the three hours they came from. Those average to the six. And all the way at the top, you get the day's number back. Exactly."),
    ]),
    # Single-step MUNDO; Table 3 .1089 -> .0961 (12 %); t1 1.19 -> 1.01
    dict(scene='Race', hold=0.5, beats=[
        (0.6, "But is it better? The same team also built a version that pours all twenty-four glasses in one go. So they raced them, on a reconstruction of past weather over Europe. Closer to the actual day is better. But the many versions have to vary enough, too."),
        (16.0, "The splitter won. Its error was about twelve percent lower."),
        (21.5, "And it moved more like real weather. From one hour to the next, the one-go version was too jumpy. The splitter was almost spot on."),
    ]),
    # App. C.4 confound
    dict(scene='Catch', hold=0.5, beats=[
        (0.6, "But there's a catch, and the team says so. Four splits means four AIs. The splitter was four times bigger."),
        (9.0, "So did it win because it splits, or because it's big? That race can't tell you."),
    ]),
    # App. B.4, Fig. 7, Table 8: params within 10 %; CRPS .0129 -> .0159; coverage error .095 -> .020
    dict(scene='Fluid', hold=0.5, beats=[
        (0.6, "So here's a fairer race. It isn't weather this time. It's a swirling fluid, inside a computer. Same puzzle: only the averages are kept, and the moments in between are missing. But now, every version is about the same size."),
        (16.0, "And with more splits, the error went up. From one step to five, about twenty-three percent."),
        (24.0, "So why would anyone split? Because of something else they measured."),
    ]),
    dict(scene='Honest', hold=0.5, beats=[
        (0.6, "This AI gives you many versions, so it can tell you how sure it is. Say it's ninety percent sure the answer is in this range. Is it really in there, nine times out of ten?"),
        (13.0, "They checked a whole range of promises like that. In one go, the average miss was nearly ten percentage points. With five splits, just two."),
        (21.5, "So the splitter scored worse on the guessing. But its promises were much easier to trust."),
    ]),
    dict(scene='Payoff', hold=0.5, beats=[
        (0.6, "So should you guess a day all at once, or split it? If you want the lowest error score, splitting doesn't always help."),
        (9.0, "But if you want to know how far to trust the guess, small steps can help. Decide the big things first. Keep the promise. Then go finer."),
    ]),
    dict(scene='End', hold=2.35, beats=[
        (0.6, "Here's a question to think about. Say all you had was one number for a whole year. What would you split it into first?"),
        (10.0, "The paper is linked in the description."),
    ]),
]
