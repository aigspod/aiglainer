"""What Should a Model Read Next?: the single-host episode (about 19 min). An aigs pod extra, sequel to episode 29:
see projects/epiguide/AGENTS.md (numbers, our checks, the reviews checked). Every claim traces to arXiv:2608.11746v2 or
to background listed there:
- Cold open: Fig. 3 / Sec. 3.3 (PileCC 41 % of uncopyrighted Pile; PileCC-only 0.43 vs ADO 0.42; "makes Pile
  uninformative as a benchmark").
- Recap: Eq. 1 / Fig. 1a (area between loss curve and final loss; trivial and noise low); Finzi et al.'s hypothesis
  "largely untested"; ADO selects higher epiplexity (Sec. 1).
- Five shelves: Sec. 3.1, Fig. 2 left, App. A (124M, 15B tokens, r = 0.88, p = 0.05, n = 5, "suggestive rather than
  conclusive", weight norm r = 0.01). Web text vs test questions: our reading. Fig. 2 vs Fig. 7: our check 3.
- The librarian: Eq. 3-5, App. B-C; "learning speed x pages read" and the ADO comparison are our reading of App. C
  and Eq. 8 (check 5). No diagonal-only or tau ablation (our observation).
- Common Pile: App. E, Sec. 3.4, Table 1; BBQ and guessing levels are our arithmetic (check 7); weights never shown.
- The map: Fig. 4 and App. B's Dirichlet init; our check 1 (prior simulation).
- The writer: Sec. 4, Eq. 6-7, App. F.2; zero expected gradient is background maths (check 9) with Fig. 9's flat
  frozen loss; Table 2 (PPL 5.8 / 0.468; NoBuffer 169.7; EpiGen 58.2 / 0.007; real 25.4 / 0.034); App. I samples.
- The gains: Table 3 (CoLA share is our arithmetic, check 8), Table 2 perplexities (check 10), Fig. 6, Fig. 10 / H.3
  (check 11), the paper's own "small compared to the seed variance".
- Learnable vs transferable, trajectory vs structure: from the reviews, labelled as open questions. Closing questions ours.

Pacing: the 28+29 mix (docs/PODCAST.md): whole lines, PACE without 'sentence', a few rests at real turns.
"""

HOSTS = {'H': 'bella-nicole-heart'}   # Bella 85 / Nicole 10 / Heart 5 (owner's pick, Nov 17, 2026)
SPEED = 0.96
PACE = dict(same=0.5, turn=0.3, segment=1.3, question=0.35, rest=0.9)   # no 'sentence' key: lines are voiced whole

SAY = {
    'GPT-2': 'G P T two',
}

REST = ('~', 'rest')

SEGMENTS = [
    # ---------------------------------------------------------------- cold open: the lazy option wins
    dict(title='Cold open', music=None, lines=[
        ('H', "Here's a small embarrassment from a paper about teaching machines."),
        ('H', "A team wanted to test clever ways of choosing what a language model should read while it learns. They used a famous collection of text called the Pile, which is sorted into shelves: Wikipedia, code from GitHub, science papers, medical articles, and a big shelf of ordinary web pages."),
        ('H', "The clever methods decide, moment by moment, which shelf to read from next."),
        ('H', "Then they tried the lazy option. Ignore every shelf except the biggest one, the web pages, and read only that."),
        ('H', "The lazy option matched the leading clever method, and came out a hair ahead.", 0.6),
        ('H', "So what should a model read next? That's the question for today."),
    ]),

    # ---------------------------------------------------------------- welcome
    dict(title='Welcome', music='theme', lines=[
        ('H', "Hi, and welcome. This one's a sequel."),
        ('H', "A few episodes ago we talked about epiplexity, a way to measure how much structure a learner can actually pull out of data, given limited computing power."),
        ('H', "Today's paper tries to put that idea to work. It's called Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization, by Ellen Su, Andres Potapczynski and colleagues, mostly at New York University, published at NeurIPS in 2026. Two of its authors also wrote the original epiplexity paper."),
        ('H', "Why should you care? Because the people who build these models increasingly say data is the biggest lever they have. And good text is running out. So choosing what a model reads, or even writing new text for it, matters more every year."),
    ]),

    # ---------------------------------------------------------------- 1. recap: the area under the curve
    dict(title='The area above the floor', music='sting', lines=[
        ('H', "Let's rebuild the one picture we need."),
        ('H', "Train a model on some data and watch its loss, its error, fall over time. Eventually it flattens out at a floor."),
        ('H', "Now look at the area between the falling curve and that floor."),
        ('H', "If the data is trivial, say the same sentence over and over, the loss drops almost at once. Tiny area."),
        ('H', "If the data is pure noise, the loss never drops at all. Again, tiny area."),
        ('H', "But if the data has real structure that takes effort to learn, the loss keeps falling, for a long time. Big area."),
        ('H', "That area is a practical estimate of epiplexity. It counts what the model had to learn, as opposed to what was either obvious or hopeless."),
        ('H', "The original paper made a bet. Data with more of this structure should help a model on tasks it never trained for, because what it learned is general enough to reuse. They noticed that one existing data selector, called Adaptive Data Optimization, happened to pick higher-epiplexity data. But no one, the authors say, had tried to aim at epiplexity on purpose."),
        ('H', "And there's a catch. That area is measured after training, against the final floor. You can't use a number from the end of training to decide what to read tomorrow."),
        ('H', "So this paper builds stand-ins for that area that work during training, using the current error in place of the final floor. One stand-in chooses among shelves. Another guides a model that writes brand new text. The authors are clear these are stand-ins, with no proof yet that they track the real thing."),
    ]),

    # ---------------------------------------------------------------- 2. five shelves
    dict(title='Five shelves', music=None, lines=[
        ('H', "First, does the bet hold up at all?"),
        ('H', "The authors trained five small models, each reading only one shelf of the Pile: science papers, code, web pages, medical papers, and Wikipedia. Then they measured each shelf's epiplexity, and tested each model on seven tasks it never trained for."),
        ('H', "Broadly, the more structure a shelf had, the better its model did. The correlation is zero point eight eight."),
        ('H', "That's a strong number, but it rests on five points. The authors say so themselves, in an appendix: suggestive, not conclusive. They also checked that a simpler property of the trained models, the overall size of their weights, shows no such pattern."),
        ('H', "There's another way to read it, and this one is ours. The winning shelf is ordinary web pages, and most of those test questions are ordinary English. Code and science papers came last. So is the web shelf rich in structure, or does it simply look like the exam? These five points can't tell those apart."),
        ('H', "One more oddity, for the careful reader. The same five models appear in two figures, and the dots don't sit in the same places. Reading the plotted points ourselves, only one version matches the quoted zero point eight eight. The ranking mostly survives. Perhaps the two come from different runs or seeds. The paper doesn't say."),
    ]),

    # ---------------------------------------------------------------- 3. the librarian
    dict(title='The librarian', music='sting', lines=[
        ('H', "Now the first method, called EpiSelect. Picture a librarian standing beside the model, choosing which shelf each next stack of pages comes from."),
        ('H', "For every shelf, the librarian keeps a forecast: how fast the model's error on that shelf should keep falling as it reads more. These forecasts are the familiar curves from scaling laws, refit every thousand steps of training."),
        ('H', "And the forecasts are linked. Reading from one shelf can lower the error on another. A fitted grid of numbers is the model's guess at how much each shelf helps each other shelf. By design it can only say help, never harm."),
        ('H', "Then the librarian asks one question of every shelf. If we read a little more from you, how much will the area above the floor grow?"),
        ('H', "Here's the neat part, and I'll put it in my own words. One more page lowers the floor a little. But the area is measured above the current floor, under everything already read. So a lower floor adds a sliver of area under every page so far."),
        ('H', "The gain is how fast you're learning, times how much you've already read."),
        ('H', "Compare that with the older selector, Adaptive Data Optimization. It chases the shelf where the error is dropping fastest for each new page. EpiSelect, by our arithmetic, drops the older selector's penalty for shelves it has already read a lot of, adds the links between shelves, and swaps its extra terms for a simpler rule."),
        ('H', "Several changes at once. The authors' released code even has a switch for the version without links. But the paper doesn't report it, so we can't tell which change does the work."),
    ]),

    # ---------------------------------------------------------------- 4. a fair library
    dict(title='A fairer library', music=None, lines=[
        ('H', "Back to the embarrassment from the start."),
        ('H', "In the version of the Pile they used, with the copyrighted parts removed, the web shelf is forty-one percent of everything. The selectors all scored about the same, and you could predict each one's score from how much it read from that shelf."),
        ('H', "The authors drew the right conclusion. A test where one shelf alone matches the best known strategy can't tell strategies apart. That finding is a real service to the field."),
        ('H', "So they moved to a newer, more balanced collection called the Common Pile: thirty shelves of public-domain and openly licensed text. They capped the biggest shelves, and trained models of two sizes, one small and one about ten times larger, each on fifteen billion tokens, three times each with different random seeds."),
        ('H', "The scores are averages over ten held-out tests."),
        ('H', "For the small model, EpiSelect and the older selector tie. Thirty-nine point five against thirty-nine point four. The authors say matching."),
        ('H', "For the larger model, EpiSelect leads. Forty-three point three, against forty-two point eight for the older selector, and forty-two point two for no selection at all. About half a point, with a spread across seeds of one or two tenths."),
    ]),

    # ---------------------------------------------------------------- 5. reading the half point
    dict(title='Reading half a point', music=None, lines=[
        ('H', "Half a point is the kind of gain this field often reports. But let's look inside the average, which is our arithmetic on their table."),
        ('H', "For the small model, the whole lead comes from one task, a test about social bias. Leave it out, and EpiSelect is slightly behind the older selector."),
        ('H', "For the larger model, the lead is broader, and that's genuinely encouraging. But that same bias test is about forty percent of it, and at that size every method scores about what you'd get by guessing."),
        ('H', "Several other tasks sit near guessing level too. On the six that don't, EpiSelect is still ahead, by about half a point."),
        ('H', "And there's something I wanted to see and couldn't. The paper never shows which shelves the librarian actually chose."),
        ('H', "So we read the authors' released code, which may not be exactly what produced the table. In it, each new choice is blended with a running average that starts from the plain proportions. By our arithmetic, about two thirds of all pages still follow those plain proportions, and the rest lean only gently from even."),
        ('H', "And the paper's own figure tells a similar story. When it plots each method's epiplexity against its score, the older selector has no more epiplexity than reading the plain mix, yet it gets most of the gain."),
    ]),

    # ---------------------------------------------------------------- 6. the map
    dict(title='A map that looks like its first guess', music='sting', lines=[
        ('H', "Now the most intriguing figure: that grid of how each shelf helps each other shelf, at the end of training."),
        ('H', "It's mostly a bright diagonal, each shelf helping itself, with a scatter of weaker links off to the side, and those links run one way but not the other. The paper calls it sparse and directional."),
        ('H', "There are no shelf names on the figure, so we can't say which shelves those are. But something else caught our eye."),
        ('H', "To fit the grid, the authors start each row from a random guess that already favours the diagonal. So we drew that kind of random starting guess ourselves, thousands of times, and shaded each one like the paper's figure."),
        ('H', "A single starting guess, before any fitting, looks a lot like it. A strong diagonal, and around fifteen faint links pointing in random directions. The paper's grid has thirteen, by our count.", 0.8),
        ('H', "That doesn't prove the fit learned nothing. Its diagonal is stronger than most guesses, which is what real learning would do. It means this figure can't show us what was learned. Shelf names, the starting grid, and repeat runs would."),
        ('H', "And there's a deeper reason to be careful, and this one is our reasoning. If the shelves are read in nearly fixed proportions, the data barely pin down who helped whom. And by the released code, the proportions moved slowly. Fitting the curves well isn't the same as knowing the links."),
    ]),

    # ---------------------------------------------------------------- 7. the writer
    dict(title='The writer', music='sting', lines=[
        ('H', "That's the librarian. Now the second half, which I find more daring. What if there are no shelves, and you write the text yourself?"),
        ('H', "The setup has two copies of GPT-2, a small language model from 2019. One is the writer. The other is the student. The writer produces batches of text, the student trains on them, and the writer is rewarded for teaching well."),
        ('H', "But at the very start, there's a beautiful problem."),
        ('H', "The writer and the student are identical. And a model trained on text sampled from itself can't get any better at predicting that text, on average. It already sits at the best possible point. Every push to make one sample more likely is cancelled by the others. This point is ours, not the paper's, but it's standard maths. And the paper's own plot fits it: with a frozen writer, the student's error stays flat, even creeps up."),
        ('H', "So any progress on the writer's text has to come from the writer changing. Hold that thought, because the test scores later will surprise us."),
        ('H', "How do you reward the writer, then? The obvious answers fail, in two opposite ways, and the paper shows both."),
        ('H', "Reward text that's easy to predict, and the writer collapses into loops. In their test, almost half of all four-word stretches repeated something earlier in the same passage. Trivial."),
        ('H', "Reward text where the student's error drops the most on that batch alone, and the writer drifts toward gibberish. GPT-2 finds that text far more surprising than real web writing; its perplexity is almost seven times higher. Close to noise."),
        ('H', "Those are the two ends of the epiplexity picture. Too easy, and too hard."),
    ]),

    # ---------------------------------------------------------------- 8. lessons that stick
    dict(title='Lessons that stick', music=None, lines=[
        ('H', "Here's their fix, and it's the cleverest idea in the paper."),
        ('H', "Keep a scrapbook of everything the writer has produced so far. After the student studies a new batch, measure how much its error dropped on a sample from the whole scrapbook, not just on the new batch."),
        ('H', "In our reading, that's the difference between cramming and learning. A batch of gibberish can be crammed, but cramming it doesn't help with anything else in the scrapbook. A batch with real, reusable patterns lowers the error everywhere. Only that kind of lesson pays."),
        ('H', "And it works. The writer's text stays closer to natural web writing than either of the other rewards allows, with fewer repeats than real articles. Samples from early and late in the run, the authors say, suggest it doesn't collapse or wander off, with no outside judge checking it. They read like news stories and blog posts, plausible in style, and freely made up."),
        ('H', "There's another reading, also ours. The scrapbook is full of the writer's own early text, so the reward may simply hold the writer close to where it started. By our arithmetic on their table, the trained writer is still almost exactly GPT-2, just a touch more predictable."),
    ]),

    # ---------------------------------------------------------------- 9. what the student gained
    dict(title='What the student gained', music='sting', lines=[
        ('H', "So, did the student actually get better?"),
        ('H', "On a standard set of language-understanding tests, after fine-tuning, the student trained on the writer's text gains about two point eight points over plain GPT-2."),
        ('H', "But look closer, and the authors themselves say the differences between methods are small compared with run-to-run noise."),
        ('H', "Here's what's underneath. By our arithmetic, about eighty percent of that gain comes from one test, of whether a sentence is grammatical, and the paper itself says that test leads the gains. Plain GPT-2's score on it swings widely from run to run."),
        ('H', "And, as the paper itself points out, every student gained. Even the one taught by the frozen writer. Even the one taught by the looping writer, and the one taught by near-gibberish.", 0.6),
        ('H', "Meanwhile every student got worse at predicting real text, and the frozen writer's student stayed closer to real text than this method's did."),
        ('H', "Reading an appendix figure, with the paper's main setup, the student's zero-shot accuracy ends a hair below where GPT-2 started. It only edges above when the scrapbook is mostly, or all, real web text."),
        ('H', "And when both models start from random weights instead of GPT-2, the test score doesn't budge. The authors' reading is that the starting model limits what this can do. Ours: the writer seems to rework what GPT-2 already holds, rather than add new knowledge, at least here."),
    ]),

    # ---------------------------------------------------------------- 10. wrap
    dict(title='What it adds up to', music='sting', lines=[
        ('H', "Let's gather it up."),
        ('H', "The idea is lovely. Choose data by how much lasting structure it adds, not by how big or clean or surprising it is. The paper turns a number from the end of training into a stand-in signal you can use during it."),
        ('H', "As a selector, it gains about half a point on the larger model, and ties on the smaller one. As a writer, it avoids both classic failures, loops and noise, without a judge. To me, that part is the real advance."),
        ('H', "But the evidence that more epiplexity means better generalization is still thin. Five shelves, plus three methods in each of two other settings. Small margins, within the noise at the smaller size. A map that looks like its starting guess."),
        ('H', "And two deeper questions stay open. Something can be hard to learn and still useless elsewhere, so learnable isn't the same as transferable. And the area above the floor depends on how the model learns, not only on what the data holds. That's partly by design, since epiplexity is defined for a given learner. But as a target, it might reward slow learning as well as rich data."),
        REST,
        ('H', "Here are a few things to think about."),
        ('H?', "Is epiplexity a property of the data, of the learner, or of the two together?"),
        ('H?', "How would you tell data rich in reusable structure apart from data that simply resembles the test?"),
        ('H?', "If you could run just one more simulation to train a weather or climate model, how would you choose which one?"),
        ('H?', "And can a model ever teach itself something its starting point didn't already contain?"),
        ('H', "Back to the lazy option.", 1.4),
        ('H', "Read only the biggest shelf of plain web pages, and you'd match the best selector they tried on the Pile. Maybe the most useful thing this paper does is make us ask why. What, exactly, made those pages worth reading?"),
        ('H', "Thanks for listening.", 1.0),
    ]),
]
