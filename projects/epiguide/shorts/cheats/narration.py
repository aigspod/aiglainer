"""Short: cheats. Facts: Table 2; our toy run of arXiv:2608.11746v2, via projects/epiguide/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 1.0

SCENES = [
    dict(scene='CheatText', headline='Two ways to cheat a *teacher*', hold=0.4, beats=[
        (0.3, 'We built a tiny language and two tiny models, a writer and a student, to test the rewards from a new paper.'),
        (4.0, 'Reward the writer for easy text, and it collapses. One letter, over and over.'),
        (8.0, "Reward it for how much the student's error drops on that one batch, and it finds loops the student can cram. In the paper, with bigger models, that reward drifted toward noise instead."),
        (15.5, 'Reward lessons that also help on everything written before, a scrapbook, and the writer stays close to the language.'),
    ]),
    dict(scene='CheatNumbers', headline='Two ways to cheat a *teacher*', hold=2.2, beats=[
        (0.3, 'The paper saw the split with real models. Easy text: almost half of it repeats itself. One batch: text close to noise. The scrapbook: closest to natural writing.'),
        (8.5, 'Reward learning that sticks, not cramming.'),
    ]),
]
