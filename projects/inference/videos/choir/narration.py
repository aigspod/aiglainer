"""The Choir With No Soloist: what Bella says over each scene. Beats are (visual_time, text). Facts: projects/inference/AGENTS.md.

AUDIENCE      has used AI; doesn't know it is made of many small parts
PROBLEM       researchers find a part that responds to one thing, and name it after that thing
QUESTION      does a skill live in one part of an AI, or in many together?
MENTAL MODEL  a choir in the dark: a singer who stands out, the crowd, and the song
PAYOFF        "which thing am I looking at?" is a guess to test, and what lasts may be the song, not the singer

Prerequisites in order: the choir -> parts that respond to one thing -> take them out (AI, then monkeys) -> a case where a few parts do matter ->
so test it, one level up and one down -> the parts change while the steps stay -> go round again.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    dict(scene='ColdOpen', smax=1.5, hold=0.9, beats=[
        (0.5, "Imagine a choir, singing in the dark. You can't see anyone. But you can hold a microphone up to one singer at a time."),
        (9.3, "Most of them sing a bit of everything. Then you find one who only comes in on the high notes. Loud, and clear."),
        (18.1, "So that's who carries the high notes. You send that singer home, just to be sure."),
        (24.1, "And the high notes are still there."),
        (27, "So who was singing them?"),
    ]),
    dict(scene='Title', hold=0.9, beats=[
        (0.7, "A paper from November 2026 says that people who study AI should ask exactly that."),
    ]),
    # Morcos et al. 2018
    dict(scene='Picky', hold=0.5, beats=[
        (0.5, "An AI is a bit like that choir. Inside, there are a great many small parts, all working at once."),
        (8.3, "Take an AI that sorts pictures. Some of its parts are picky. They light up for one kind of thing. Say, aeroplanes."),
        (17, "It's thrilling to find one. And it's very easy to say: here it is. This is the aeroplane part."),
    ]),
    dict(scene='SendHome', hold=0.6, beats=[
        (0.5, "In 2018, a team asked if the picky parts are the important ones. They switched parts off, one at a time, and watched how much worse the AI got overall."),
        (12.1, "They did it to picky parts. And they did it to messy ones, that respond to a little of everything."),
        (19.2, "For the AI as a whole, the picky ones turned out to be no more important. Standing out isn't the same as holding everything together."),
    ]),
    # Rigotti et al. 2013
    dict(scene='Monkeys', hold=0.6, beats=[
        (0.5, "Brain scientists had seen something similar. They recorded single cells in monkeys that had to remember which pictures they'd just seen."),
        (10.2, "Some cells were picky. So the scientists added static to the recordings, until, on average, no single cell favoured one picture over another."),
        (21.2, "One cell alone could no longer tell you the answer. All of them together still could."),
    ]),
    # Bau et al. 2020
    dict(scene='Trees', hold=0.7, beats=[
        (0.5, "So is it always the whole crowd? No. Sometimes a small group really does carry the part."),
        (7.5, "Another team studied an AI that draws churches, often with trees in front. They found parts that go with the trees, and switched off just twenty."),
        (18, "More than half of the greenery disappeared. The church stayed. The AI even drew in the wall that had been hidden behind them."),
    ]),
    dict(scene='Levels', hold=0.6, beats=[
        (0.5, "So which is it? One singer, a small group, or the whole choir? You can't know before you look."),
        (8.4, "The paper's advice: treat your answer as a guess. Then check it against the few, and against the many."),
        (15.8, "Found one part that stands out? See if the crowd can manage without it. Found a pattern in the crowd? See if a few parts could do it alone."),
    ]),
    # Tigges et al. 2024
    dict(scene='Swap', hold=0.7, beats=[
        (0.5, "Then there's a stranger twist. Another team watched AIs while they were still learning. One small job was to finish this sentence."),
        (9.9, "When John and Mary went to the store, John gave a drink to. Mary."),
        (15.4, "The AI does it in steps. Spot the name that comes up twice. Rule it out. Copy the other one. One part had learned to do the copying. Then, partway through its training, that part stopped."),
        (29.4, "But other parts were copying too, and the AI could still do the job. As far as the team could measure, it still took the same steps."),
        (38.8, "Different singers. Same song."),
    ]),
    dict(scene='Song', hold=0.6, beats=[
        (0.5, "So if you'd written down, this part does it, your explanation would have gone out of date. If you'd written down the steps, it would still be true."),
        (10.3, "And what you find at the end can send you back to the start. Was I even looking at the right thing?"),
    ]),
    dict(scene='Caution', hold=0.5, beats=[
        (0.5, "One caution. The new paper runs no tests of its own. It builds on older ones. And the steps stayed the same for one small job. For harder jobs, that team says, it may be different."),
    ]),
    dict(scene='End', hold=2.4, beats=[
        (0.5, "Here's a question to think about. Your favourite team has changed every one of its players since you were small. So what is it that you're still a fan of?"),
        (10.6, "The paper is linked in the description."),
    ]),
]
