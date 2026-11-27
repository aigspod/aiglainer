"""What Should a Model Read Next?: what Bella says over each scene. Beats are (visual_time, text), pointed at the
moment the visual appears in the scene's authored timeline (scenes1.py, scenes2.py). Facts: arXiv:2608.11746v2
(section, table and figure noted per scene) and projects/epiguide/AGENTS.md; our arithmetic and readings are said to
be ours. Corrections from the podcast's fact-check and the coordinator (Nov 27, 2026) are applied."""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {'GPT-2': 'G P T two'}   # ADO is never said aloud (Whisper hears 'a DO'); it's on screen

SCENES = [
    # Sec. 3.3, Fig. 3 (uncopyrighted Pile; PileCC 41 %; ADO 0.42 vs PileCC-only 0.43)
    dict(scene='ColdOpen', smax=1.4, hold=0.5, beats=[
        (0.6, "A team wanted to test clever ways of choosing what a language model reads while it learns. They used the Pile, a famous collection of text, sorted into shelves."),
        (7.0, "In the version they used, one shelf, ordinary web pages, holds forty-one percent of everything."),
        (12.0, "The leading clever selector picks shelves as training goes. The lazy option reads only the web pages."),
        (18.0, "The lazy option matched it, and came out a hair ahead. So what should a model read next?"),
    ]),
    dict(scene='Title', hold=0.6, vend=8.5, beats=[
        (0.7, "This is Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization, by Ellen Su, Andres Potapczynski and colleagues, from NeurIPS 2026."),
        (5.5, "It's a sequel. It takes a measure of learnable structure, called epiplexity, and tries to steer training with it."),
    ]),
    # Eq. 1, Fig. 1a
    dict(scene='Area', hold=0.4, beats=[
        (0.6, "Here's the picture from an earlier episode on epiplexity. Train a model, and watch its loss fall toward a floor."),
        (6.5, "If the data is trivial, the loss drops at once. If it's noise, it never drops. Either way, the area between the curve and the floor is small."),
        (14.0, "Structured data keeps the loss falling for a long time. A big area. That area is a practical estimate of epiplexity: what the model had to learn."),
    ]),
    # Sec. 1 (Finzi et al.'s hypothesis "largely untested"; ADO selects higher epiplexity); Sec. 2-4, Sec. 5 (proxy)
    dict(scene='Bet', hold=0.4, beats=[
        (0.6, "The original paper made a bet. More of this structure should help a model on tasks it never trained for. And it noticed that one existing selector happened to pick higher-epiplexity data."),
        (9.0, "But the area is measured against the final floor, after training ends. You can't use it to choose what to read tomorrow."),
        (15.0, "So this paper builds stand-ins that work during training, with the current loss in place of the final floor, and uses them twice: once to choose among shelves, and once to write new text. There's no proof yet that they track the real thing."),
    ]),
    # Sec. 3.1, Fig. 2 left, Fig. 7, App. A; our check 3; our reading (web text vs the tests)
    dict(scene='Shelves', hold=0.4, beats=[
        (0.6, "First, does the bet hold? Five small models, each trained on one shelf of the Pile, then tested on seven tasks they never trained for."),
        (8.0, "Broadly, more structure, better scores. The paper reports a correlation of zero point eight eight, on five points, and calls it suggestive rather than conclusive."),
        (16.0, "The appendix plots the same five models again, and the dots move. Reading the points ourselves, only that second version matches zero point eight eight. Perhaps different runs or seeds. The paper doesn't say."),
        (25.0, "And in our reading, there's a confound. The top shelf is web text, and most test questions are ordinary English. Rich in structure, or just like the exam? Five points can't say."),
    ]),
    # Sec. 3.2, Eq. 3-5; gamma rows on the simplex
    dict(scene='Librarian', hold=0.4, beats=[
        (0.6, "Now the first method, EpiSelect. Picture a librarian choosing which shelf the next pages come from."),
        (6.5, "For each shelf, it keeps a forecast: a scaling-law curve for how the error should keep falling, refit every thousand steps."),
        (13.0, "The forecasts are linked. A fitted grid is its guess at how much reading one shelf lowers the error on each of the others. By design, it can only say help, never harm."),
        (19.5, "Then it asks every shelf: read a little more of you, and how much does the area grow? And it samples shelves by that score."),
    ]),
    # App. C (our reading), Eq. 4 vs Eq. 8 (our arithmetic); released code has an unreported no-links switch
    dict(scene='Sliver', hold=0.5, beats=[
        (0.6, "Here's the neat part, in our own words. The stand-in measures the area above the current loss. One more page lowers that floor a little."),
        (8.0, "And a lower floor adds a sliver of area under every page already read. So the gain is how fast you're learning, times how much you've read."),
        (16.0, "Compare the older selector. It chases the shelf whose error drops fastest per new page. By our arithmetic, EpiSelect drops its penalty for shelves already read a lot, adds the links between shelves, and swaps its extra correction terms for a simpler rule."),
        (26.0, "Several changes at once. The released code even has a switch for the version without links, but the paper doesn't report it."),
    ]),
    # Sec. 3.3 (scores similar, predictable from the PileCC share)
    dict(scene='PileProblem', hold=0.4, beats=[
        (0.6, "Back to the lazy option. On the Pile, the selectors all scored about the same, and each score could be predicted from how much it read of the web shelf."),
        (6.0, "A test where one shelf alone matches the leading selector can't rank selectors. The authors say so, and that's a real service."),
    ]),
    # App. E, Sec. 3.4, Table 1
    dict(scene='CommonPile', hold=0.4, beats=[
        (0.6, "So they moved to the Common Pile: thirty shelves of openly licensed text, with the biggest ones capped. Two model sizes, fifteen billion tokens, three seeds each."),
        (10.0, "At the small size, EpiSelect and the older selector tie: thirty-nine point five against thirty-nine point four."),
        (16.5, "At the larger size, EpiSelect leads: forty-three point three, against forty-two point eight, and forty-two point two with no selection. About half a point."),
    ]),
    # our check 7; released code (our arithmetic); Fig. 2 middle
    dict(scene='HalfPoint', hold=0.4, beats=[
        (0.6, "Inside the average, by our arithmetic. At the small size, the whole lead is one task, a test about social bias. Without it, EpiSelect trails slightly."),
        (10.0, "At the larger size the lead is broader, which is encouraging. That bias test is still about forty percent of it, and there every method scores near guessing."),
        (19.0, "The paper never shows which shelves the librarian chose. In the released code, which may differ from the paper's runs, each choice is blended into a running average that starts at the plain mix. By our arithmetic, about two thirds of all pages still follow the plain proportions."),
        (26.0, "And the paper's own plot of epiplexity against score shows the older selector with no more epiplexity than the plain mix, yet most of the gain."),
    ]),
    # Fig. 4, App. B (Dirichlet init); our check 1
    dict(scene='Map', hold=0.5, beats=[
        (0.6, "The most intriguing figure: the fitted grid of shelf-to-shelf links. A bright diagonal, and a sparse scatter of one-way links. No shelf names."),
        (9.0, "To fit it, each row starts from a random guess that already favours the diagonal. We drew such starting guesses ourselves, and shaded them the same way."),
        (17.0, "A single starting guess looks a lot like it: a strong diagonal, and around fifteen faint links. The paper's grid has thirteen, by our count."),
        (25.0, "That doesn't prove nothing was learned. Its diagonal is stronger than most guesses, which is what learning would do. But this figure can't show what was learned. Shelf names, the starting grid, and repeat runs would."),
    ]),
    # Sec. 4, App. F.2; zero expected gradient (ours, standard maths); Fig. 9
    dict(scene='Writer', hold=0.4, beats=[
        (0.6, "The second half is more daring. No shelves: a writer composes text for a student, and is rewarded for teaching well. Both start as copies of GPT-2, a small language model from 2019."),
        (8.5, "But at the start there's a beautiful problem, and this point is ours, though it's standard maths. A model trained on its own samples can't get better at predicting them, on average. The pushes cancel."),
        (16.5, "The paper's own plot fits it. With the writer frozen, the student's error on its text stays flat. Any progress there has to come from the writer changing."),
    ]),
    # Table 2 (PPL: 4-gram 0.468, ppl 5.8; NoBuffer ppl 169.7; real 25.4)
    dict(scene='Cheats', hold=0.4, beats=[
        (0.6, "So how do you reward the writer? Reward easy text, and it collapses into loops. Almost half its four-word stretches repeat something earlier in the passage."),
        (9.0, "Reward the student's drop in error on that batch alone, and the writer drifts toward gibberish, almost seven times as surprising as real text, by perplexity."),
        (17.5, "Too easy, and too hard. The two ends of the epiplexity picture."),
    ]),
    # Eq. 6, App. F.2, Table 2, App. I; our reading; our arithmetic (58.2 -> 4.06 nats vs entropy 4.05)
    dict(scene='Scrapbook', hold=0.4, beats=[
        (0.6, "The fix is the paper's cleverest idea. Keep a scrapbook of everything written so far, and reward the drop in error on a sample from the whole scrapbook."),
        (9.0, "In our reading, that rewards learning over cramming. Gibberish can be crammed, but cramming it doesn't help with the rest of the scrapbook."),
        (17.0, "And it works. The writer stays closer to real text than either other reward allows, and samples from early and late in the run suggest it doesn't collapse, with no outside judge."),
        (25.0, "There's another reading, also ours. The scrapbook holds the writer's own early text, so it may simply keep the writer near where it started. By our arithmetic, the trained writer is still almost exactly GPT-2."),
    ]),
    # Table 3 (CoLA share: our arithmetic), Table 2, Fig. 2 right, Fig. 10, Fig. 6
    dict(scene='Gained', hold=0.5, beats=[
        (0.6, "Did the student get better? After fine-tuning on standard language tests, about two point eight points over plain GPT-2."),
        (8.0, "But by our arithmetic, about eighty percent of that is one test, of grammatical sentences, and the paper itself says that test leads. And as the paper points out, every student gained, even the looping writer's."),
        (18.5, "Every student also got worse at predicting real text. And the frozen writer's epiplexity gain is negative, yet its student gained too."),
        (26.0, "With the main setup, zero-shot accuracy ends a hair below GPT-2. And from random weights, the score doesn't budge. In our reading, the writer reworks what GPT-2 already holds, rather than adding new knowledge."),
    ]),
    dict(scene='Lands', hold=0.5, beats=[
        (0.6, "So what lands? A benchmark warning the field needed. A writer that avoids loops and noise without a judge. And authors candid about small models and small margins."),
        (10.0, "What's open: the evidence that more epiplexity means better generalization is thin. Something can be hard to learn, yet useless elsewhere. And the area depends on how a model learns, not only on the data."),
    ]),
    dict(scene='Questions', hold=0.5, beats=[
        (2.0, "Is epiplexity a property of the data, of the learner, or of both together?"),
        (7.5, "How would you tell reusable structure apart from data that simply resembles the test?"),
        (13.0, "And can a model teach itself something its starting point didn't contain?"),
    ]),
    dict(scene='End', hold=2.6, beats=[
        (0.6, "Choose data by the structure it adds: a lovely idea, a clever writer, and evidence that's still thin. What, exactly, made those web pages worth reading?"),
    ]),
]
