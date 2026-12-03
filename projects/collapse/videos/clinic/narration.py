"""Six Fixes Failed. Then They Shuffled the Ocean.: what Bella says over each scene. Beats are (visual_time, text), pointed at the
moment the visual appears in the scene's authored timeline (scenes*.py). Facts: arXiv:2612.03601v1 (section / figure per
scene) and Clark et al. 2026, arXiv:2606.07928 (RealTrial). The clinic is our own made-up simulation (make_clinic.py).

AUDIENCE      knows doctors test medicines and that AI learns from examples; not emulators, not causal inference
PROBLEM       people want to ask AI climate models "what if the ocean warms?", but the models have only read records
QUESTION      how do you get an AI out of that trap, and why don't the obvious fixes work?
MENTAL MODEL  an AI reading old hospital charts, where the sickest patients got the most pills
PAYOFF        why more data can't replace an experiment, and what the experiment costs
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    dict(scene='ColdOpen', smax=1.4, hold=0.5, beats=[
        (0.6, "Imagine an AI that learns medicine by reading old hospital charts. It never treats anyone. It just reads, and it gets good at guessing how each patient will do tomorrow."),
        (12.0, "Then you ask it about one strong pill. And it says, that pill hardly helps."),
        (18.5, "But the pill works. The charts fooled it, because the sickest patients were given the most pills."),
        (26.0, "Now swap the patient for the Earth's atmosphere, and the pill for a warmer ocean. A new paper shows how AI climate models can fall into the same trap. So how do you get one out?"),
    ]),
    dict(scene='Title', hold=0.9, vend=10.0, beats=[
        (0.7, "The paper is by Elizabeth Barnes, Lucas Howard and Karen McKinnon. It's a preprint from December 2026. The clinic is our own comparison."),
    ]),
    # our simulation: make_clinic.py (fit 2.9 points a pill; built in: 10)
    dict(scene='Charts', hold=0.5, beats=[
        (0.6, "Here's a small clinic we made up, so we know exactly how it works. Every dot is a patient. Further right means more pills today. Higher up means they got better by more points, by tomorrow."),
        (13.5, "Draw the best line through the dots, and each extra pill seems to add about three points."),
        (20.0, "But we built this clinic. And in it, every pill adds ten."),
        (25.0, "What's missing from the charts is how sick each patient really was. Let's color that in."),
        (31.0, "The sickest patients took the most pills, and they would have done worst without them. So most of the pill's help is hidden."),
    ]),
    dict(scene='TwoQuestions', hold=0.5, beats=[
        (0.6, "Here's the strange part. For forecasting, that shallow line isn't a mistake."),
        (6.0, "If all you know is that someone takes five pills, that's also a hint that they're very sick. So for a forecast, about three points a pill is right."),
        (16.0, "It only goes wrong when you ask a different question. What if I give this patient one more pill? That adds ten."),
        (25.0, "What will happen, and what would happen if I stepped in, are two different questions. The same charts can be great for the first, and misleading for the second."),
    ]),
    # Sec. 1, 2.2: autoregressive emulators
    dict(scene='StandIn', hold=0.5, beats=[
        (0.6, "Climate scientists have the same problem. There are now AI models that play the atmosphere. Give one the air and the ocean right now, and it predicts the air a few hours later. Then it does that again, from its own answer, over and over."),
        (16.0, "They're fast, so people would love to run experiments on them. Warm the ocean. What does the air do?"),
        (23.5, "But these models learned from a record, just like our chart reader. The ocean is the pill. What plays the hidden sickness? We'll get to that."),
    ]),
    # Sec. 2.1, 2.3, Table 1 (34.0)
    dict(scene='AnswerKey', hold=0.5, beats=[
        (0.6, "To grade a model like this, you need to know the right answer. So the authors use a toy planet, made entirely of equations. A few slow numbers play the ocean. Many fast numbers play the air."),
        (15.0, "Nudge the ocean, leave the air as it was, and the equations tell you exactly how much the air should respond, one step later. Call that one hundred percent."),
        (26.5, "Then they train an AI on this planet's history, and nudge the ocean for it, too. It gives only thirty-four percent of the right response."),
        (35.0, "The authors call this causal collapse. So, let's try to fix it."),
    ]),
    # Table 1 (37.1); our 6,800 made-up patients
    dict(scene='MoreData', hold=0.6, beats=[
        (0.6, "The first idea is the one you'd probably try, too. More data. The authors give the model a history seventeen times longer."),
        (9.0, "Thirty-four percent becomes thirty-seven."),
        (13.5, "Our clinic shows why. Here are the four hundred patients. And here are seventeen times as many."),
        (21.5, "The line is more certain now. But it's hardly any steeper. More charts make you surer of the line. They don't tell you what the pill does."),
    ]),
    # Table 1 (1-state): 33.6, 26.1, 43.1, 35.6, 31.7
    dict(scene='FiveMore', hold=0.6, beats=[
        (0.6, "On this planet, the air also pushes back on the ocean. So cut that link, and let the push go only one way. No change."),
        (11.5, "Have one model predict both the air and the ocean. That's worse."),
        (17.0, "Give the ocean its own separate path into the model. Forty-three percent, the best of the six."),
        (25.0, "Show it only what the air doesn't already reveal about the ocean. Or make it practice more on unusual moments. Neither one helps much."),
        (35.5, "Six sensible ideas, and not one gets even halfway. Why not?"),
    ]),
    # Sec. 3.4.1, Fig. 12 (94 %); the chart page is an illustration
    dict(scene='OldNews', hold=0.5, beats=[
        (0.6, "There are two reasons. The first is that the ocean is old news."),
        (5.5, "Say a patient has been on the same pills for weeks. Today's blood test already shows it. So the number of pills adds almost nothing new, and the AI can do very well without learning what it means."),
        (18.5, "It's the same on the toy planet. The ocean changes slowly, and it's been pushing on the air all along. From the air alone, you can work out about ninety-four percent of the ocean's ups and downs. That makes the right answer hard to learn."),
    ]),
    # Sec. 3.4.2, Fig. 14 (1-state; 102.6 and 34.0 printed elsewhere, the factor-2 and -8 dots read off the figure)
    dict(scene='HideMore', hold=0.6, beats=[
        (0.6, "The second reason is worse. It's what the record leaves out. In our clinic, that was how sick people were. On the toy planet, it's the fine detail of the air. The model only sees averages."),
        (12.0, "So the authors change how much is hidden, and train again. Show this model every detail, and it answers correctly, at about one hundred percent."),
        (21.0, "Average each pair of neighbors, and it falls to about eighty. In groups of four, it's the thirty-four we saw. In groups of eight, it's about twenty."),
        (33.0, "Take two moments when the air looks the same to the model. Where the ocean is higher, the hidden part tends to push the other way. So the ocean is a clue, just like a big dose is a clue that someone's very sick. And now the best forecast actually prefers the wrong answer."),
    ]),
    # Sec. 2.11, 3.5, Fig. 17b-d (43.9, 100.1, penalty 97.5); clinic: the fit of what's left is -7.2 a pill
    dict(scene='TellIt', hold=0.6, beats=[
        (0.6, "So what if we just told it the answer? In our clinic, every guess now automatically gets ten points per pill. The AI only has to learn the rest."),
        (11.5, "But the AI can still see the pills, and it still wants the best forecast. So what does it learn? Take away seven points per pill."),
        (20.5, "Ten, minus seven. We're right back at three."),
        (25.0, "The authors tried this on the toy planet, with exactly the right push built in. And the model learned to cancel more than half of it."),
        (34.0, "Hide the ocean from the model, so that only the built-in push is left, and the answer comes out right. But we had to know the answer before we started."),
    ]),
    # MRC 1948 (BMJ 2:769): random sampling numbers, sealed envelopes; clinic trial fit 9.7 (se 0.4)
    dict(scene='TheTrial', hold=0.6, beats=[
        (0.6, "Can you find the answer without knowing it first? Medicine met this problem long before AI did."),
        (9.5, "In 1948, a British team published a trial of a new drug for tuberculosis. Doctors didn't choose who got it. That was decided by random numbers, and kept in sealed envelopes. It's often called the first modern randomized trial."),
        (23.5, "So let's do that in our clinic. Same patients, same pill. But now, dice decide how many pills each person gets."),
        (32.0, "The dice don't know who's sick. So a very sick patient is no more likely to get a big dose."),
        (38.0, "And the line swings up, to almost ten points a pill. All we changed is who decides."),
    ]),
    # Sec. 2.4, 3.5, 4.3, Fig. 17e (96.6)
    dict(scene='Shuffle', hold=0.6, beats=[
        (0.6, "That's the fix that worked without knowing the answer. The authors take the history of the toy ocean, and shuffle it like a deck of cards."),
        (9.5, "Then comes the important part. They run the air's equations again, under that shuffled ocean, and train a new model on what happens."),
        (18.5, "You can't skip that step. Shuffling the old charts wouldn't teach you anything about the pill. The patients have to actually take the new dose."),
        (27.5, "It's a ridiculous planet. The ocean can jump from cold to hot in a single step. But the air no longer gives away what the ocean does next. The model has to look."),
        (38.5, "And thirty-four percent becomes ninety-seven."),
    ]),
    # Sec. 4.1, Fig. S6 (151); curves: our re-run (data/ours_lab.json)
    dict(scene='SideEffect', hold=0.6, beats=[
        (0.6, "There's a side effect. Everything so far was about the very next step. Now hold one patch of ocean a notch higher, for hundreds of steps."),
        (12.0, "We trained a small version ourselves, to see this happen. Here's the true response. The ordinary model starts too weak."),
        (20.5, "The model trained on the shuffled ocean starts out right. Then it climbs past the truth, and on average, it stays too strong."),
        (28.0, "In the paper, it ends up at about one and a half times the right response. The authors say the cause is an open question."),
        (36.5, "So getting the first step right doesn't mean getting the long run right."),
    ]),
    # Clark et al. 2026, arXiv:2606.07928 (Secs. 2.1.3, 3.2.2); Barnes et al. Sec. 4.2
    dict(scene='RealTrial', hold=0.6, beats=[
        (0.6, "What about the real Earth? We can't run history again with a shuffled ocean. But we can run a climate model built from physics. And this year, another team did something like that."),
        (13.0, "Their older AI atmosphere had learned from simulations of recent decades, when the ocean and carbon dioxide rose together. When they warmed only the ocean, by four degrees, it said the land would get colder."),
        (26.5, "So they ran new physics simulations, where the carbon dioxide was drawn at random, whatever the ocean was doing. A new model, with those simulations in its training, closely matched the physics model."),
        (39.0, "That's a different tangle, the ocean and carbon dioxide. But it's the same kind of cure. Somebody ran the experiment."),
        (47.5, "How badly today's models suffer from causal collapse, nobody knows yet. The authors suspect it's in all of them."),
    ]),
    dict(scene='Questions', vend=18.0, hold=1.2, beats=[
        (0.5, "Two questions to think about."),
        (2.5, "If the experiments happen inside a physics model, and that model has flaws of its own, what does the AI learn?"),
        (10.0, "And where else do we ask an AI what-if questions, when all it has ever seen is what happened?"),
    ]),
    dict(scene='End', hold=2.6, vend=14.0, beats=[
        (0.6, "You can read every chart in the hospital, and still not know what the pill does."),
        (6.5, "Sometimes, you have to go beyond the charts, and roll the dice."),
    ]),
]
