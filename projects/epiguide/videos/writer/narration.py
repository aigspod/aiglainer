"""Reward the Lesson, Not the Cram: what Michael says over each scene. Beats are (visual_time, text), pointed at the
moment the visual appears in the scene's authored timeline (scenes*.py). Facts: arXiv:2608.11746v2 (section / table /
figure noted per scene); our toy run is lab/writer_lab.py (data/ours_writer.json); our readings are said to be ours.
See projects/epiguide/AGENTS.md."""

VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {'GPT-2': 'G P T two'}

SCENES = [
    # Sec. 1 (data-limited regime, self-play), Sec. 4 (EpiGen)
    dict(scene='ColdOpen', smax=1.4, hold=0.5, beats=[
        (0.8, "AI models have read most of the good text there is. Soon, there may not be enough new writing to go around."),
        (8.0, "So here's a tempting idea. Let one model write the textbook, and another model study it."),
        (15.0, "But a model writing for itself can go wrong in two ways. It can write something too easy to teach anything. Or something too strange to learn from."),
        (24.0, "How would you reward a writer, so that it writes lessons worth learning?"),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "This video follows the second half of a 2026 paper by Ellen Su and colleagues at New York University."),
        (6.0, "Along the way, we'll run a tiny version of it ourselves."),
    ]),
    # Eq. 1, Fig. 1a, Sec. 2 (prequential picture; illustration)
    dict(scene='TwoEnds', hold=0.5, beats=[
        (0.6, "The yardstick is epiplexity: roughly, how much structure a learner can pull out of data."),
        (6.0, "Picture a model's error falling as it trains. If the data is trivial, the error drops at once."),
        (12.5, "If the data is noise, the error never drops at all."),
        (17.5, "And if the data has real structure, the error keeps falling for a long time."),
        (23.5, "The area above the final floor is the estimate. Trivial data and noise both leave almost none. Good lessons leave a lot."),
        (32.0, "The paper's writer is rewarded with a stand-in for that area, measured during training. The authors note there's no proof yet that it tracks the real thing."),
    ]),
    # Sec. 4.1, App. F.2, Alg. 2, Eq. 7
    dict(scene='Setup', hold=0.5, beats=[
        (0.6, "Here's the setup. Two copies of GPT-2, a small language model from 2019. One is the writer, the other the student."),
        (8.5, "The writer produces a batch of text: thirty-two passages, each five hundred and twelve tokens long."),
        (14.0, "The student takes ten training steps on that batch."),
        (18.0, "Then the writer gets a score, and learns by a method called REINFORCE. In plain words: do more of whatever earned a high score."),
        (27.0, "The whole loop repeats 6,000 times."),
    ]),
    # our point (standard maths, E_p[grad log p] = 0), not the paper's; Fig. 9 left (frozen 4.16 -> 4.26)
    dict(scene='OwnWriting', hold=0.5, beats=[
        (0.6, "But notice something. At the start, the writer and the student are identical."),
        (6.0, "Here's a point of our own, from standard maths. A model trained on text sampled from itself can't get any better at predicting that text, on average. It already sits at the best point. The expected gradient is exactly zero."),
        (19.0, "You can see it in the paper's own plot. When the writer stays frozen, the student's error on its text just stays flat."),
        (26.5, "So to get better at the writer's text, the writer has to change. And that depends on what it's rewarded for. Hold that thought. The test scores will surprise us."),
    ]),
    dict(scene='HowToReward', hold=0.4, beats=[
        (0.6, "The paper compares three rewards."),
        (3.0, "Reward text that's easy to predict."),
        (6.5, "Reward how much the student's error drops on the batch it just studied."),
        (11.5, "Or reward how much the error drops on that batch, and on a scrapbook of everything the writer has produced so far."),
    ]),
    # our toy run: lab/writer_lab.py
    dict(scene='OurToy', hold=0.5, beats=[
        (0.6, "To feel how these behave, we built a tiny version ourselves. This is our toy, not the paper's experiment."),
        (8.0, "The language is a made-up one: twelve letters, where each letter makes some next letters likely and others rare."),
        (16.0, "The writer and the student are the simplest possible models, tables of which letter tends to follow which, and both start as exact copies of that language."),
        (25.5, "Same loop, same three rewards. Three thousand rounds, three random seeds."),
    ]),
    # Table 2 (PPL: GPT-2 ppl 5.8, entropy 1.65, 4-gram rep 0.468 vs real 0.034); our toy: ppl arm
    dict(scene='CheatOne', hold=0.5, beats=[
        (0.6, "Cheat number one. Reward easy text, and the writer collapses into loops."),
        (6.5, "In the paper, almost half of all four-token stretches repeated something earlier in the same passage. Real web text: about three in a hundred."),
        (14.5, "In our toy, the writer ends up saying the same letter, over and over."),
        (20.5, "Easy to predict. Nothing to learn. The trivial end."),
    ]),
    # Table 2 (NoBuffer: GPT-2 ppl 169.7 vs real 25.4; entropy 5.07; rep 0.002); our toy: nobuffer arm
    dict(scene='CheatTwo', hold=0.5, beats=[
        (0.6, "Cheat number two. Reward the drop on the batch the student just studied."),
        (5.5, "In the paper, the writer drifted toward gibberish. GPT-2 found its text almost seven times as perplexing as real writing. The authors call it adversarial: close to noise."),
        (16.0, "In our toy, it found a different cheat. Short repeating loops, like this one, that the student can learn fast and that teach it nothing else."),
        (24.5, "Different failure, same lesson. A reward that looks only at the batch you just crammed gets gamed."),
    ]),
    # Eq. 6, Alg. 2, App. F.2 (16 buffer batches + current); our reading: cramming vs learning
    dict(scene='Scrapbook', hold=0.5, beats=[
        (0.6, "Now the paper's fix. Keep a scrapbook of every batch the writer has produced."),
        (6.0, "After the student studies the new batch, measure its error before and after, on the new batch plus sixteen batches pulled from the scrapbook."),
        (15.0, "The reward is the drop across all of them."),
        (19.0, "In our reading, that's the difference between cramming and learning. Cramming a strange batch doesn't help with anything else in the scrapbook. A lesson that sticks lowers the error everywhere."),
    ]),
    # Table 2 right columns; App. I; Fig. 9 right (reward -0.13 -> ~+0.018); our toy buffer arm
    dict(scene='Scoreboard', hold=0.6, beats=[
        (0.6, "And it works. Here are the paper's numbers side by side."),
        (5.0, "The scrapbook writer repeats itself less than real text does, without drifting toward noise, and GPT-2 finds it a little more natural than its own unguided samples. The other two rewards land far off, on either side."),
        (15.5, "With no outside judge checking the text, early and late samples look alike, which suggests it doesn't collapse over the run."),
        (21.0, "In our toy, the scrapbook writer stays right at the language it started from: as varied as the language itself, with about as many repeats."),
    ]),
    # ours (Fable's arithmetic): ln 58.2 = 4.06 nats vs entropy 4.05 -> KL ~0.01 nats/token; ln 63.1 = 4.14 vs 4.16;
    # generator lr 1e-6, 6,000 steps (App. F.2); our toy: other rewards moved at the same writer learning rate
    dict(scene='KeptStill', hold=0.5, beats=[
        (0.6, "But there's a second reading, and it's ours. Did the scrapbook teach the writer, or keep it still?"),
        (7.0, "The scrapbook is mostly the writer's own earlier text, which started out as GPT-2's. Rewarding lessons that carry over to it may simply hold the writer near where it began."),
        (16.5, "By our arithmetic on the paper's table, the trained writer is still almost exactly GPT-2. It differs by about one hundredth of a nat per token, and it's slightly more predictable."),
        (27.0, "And the writer learned very slowly, with a tiny learning rate. Was the stability the reward, or the slowness? In our toy, the other two rewards ran wild at the same learning rate, so there, it was the reward."),
    ]),
    # Table 3 (GLUE: 73.9, 76.0, 76.7, 75.9, 76.3; CoLA 26.1 +- 9.5 -> 41.5); "small compared to the seed variance"
    dict(scene='DidItLearn', hold=0.6, beats=[
        (0.6, "So, did the student actually learn more? The test is GLUE, seven language-understanding tasks, after fine-tuning."),
        (8.5, "The scrapbook student gains about two point eight points over plain GPT-2. Remember the frozen writer, whose text had nothing new to teach?"),
        (15.0, "As the paper itself points out, every student gains, by two to almost three points. Even the one taught by the frozen writer, the looping writer, and the near-gibberish writer."),
        (24.0, "The paper says the gains are driven by two tasks. By our arithmetic, about eighty percent comes from one of them, CoLA, which asks whether a sentence is grammatical, and where plain GPT-2's score swings widely from run to run."),
        (36.0, "The authors say it themselves: the differences between methods are small compared with the noise between runs."),
    ]),
    # Table 2 perplexity (24.7 / 26.6 / 27.4); Fig. 10 centre (0.275 vs 0.280; 0.282 at 100 % OWT); App. H.3
    dict(scene='RealText', hold=0.6, beats=[
        (0.6, "And at predicting real text, every student got worse than GPT-2 was, and the easy-text student much worse. The frozen writer's student stayed closer than the scrapbook student."),
        (11.0, "In an appendix, with no real text in the scrapbook, the student's zero-shot accuracy ends a hair below where GPT-2 started."),
        (19.5, "It only edges above when the scrapbook is mostly, or all, real web text. Grounding the reward in real writing helps."),
    ]),
    # Fig. 6 (pretrained 0.739 -> 0.767; random 0.596 -> 0.593)
    dict(scene='FromNothing', hold=0.6, beats=[
        (0.6, "One more test. Start both models from random weights instead of GPT-2."),
        (6.0, "Then the test score doesn't budge."),
        (9.5, "The authors' reading: the starting model limits what this can do. Ours: the writer seems to rework what GPT-2 already holds, rather than add to it. At least, not here."),
    ]),
    # our suggestions (labelled); App. H.3 already tests a real-text buffer
    dict(scene='Settle', hold=0.5, beats=[
        (0.6, "What would make the case stronger? Here are our suggestions."),
        (4.0, "More random seeds, so small gaps can be told from noise."),
        (8.0, "Tests beyond grammar, so one jumpy task can't carry the average."),
        (12.5, "Bigger models, to see whether the gap grows."),
        (16.5, "And a scrapbook of real, held-out text, which the paper already tried in its appendix, and which helped. That deserves the spotlight."),
    ]),
    dict(scene='Questions', vend=24.0, hold=1.5, beats=[
        (0.5, "A few questions to think about."),
        (2.5, "Is a lesson that sticks for one student a good lesson for another?"),
        (8.5, "Can a model teach itself something its starting point didn't already contain?"),
        (15.0, "And if you could grade a machine-written textbook, what would you check first?"),
    ]),
    dict(scene='End', hold=2.6, vend=12.0, beats=[
        (0.6, "The takeaway: rewarding lessons that stick keeps a machine writer away from both loops and noise. Whether its students truly learn more is still an open question."),
    ]),
]
