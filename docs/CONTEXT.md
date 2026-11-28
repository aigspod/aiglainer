# Context first: keeping a newcomer with us

The owner's feedback on the epiguide set (Nov 27, 2026): the `journey` video and the podcast "didn't set the context
and stage"; "we not assume they follow or understand". The `writer` video did better. This guide is what we changed in
response. It draws on two outside reviews of those three scripts (Gemini 4 Neon high and GPT-6.2 Sol high, in
[projects/epiguide/reviews/](../projects/epiguide/reviews/)), on radio-writing and explainer craft, and on our own read.
Every script writer and every fork reads it before drafting; the house rule in [projects/AGENTS.md](../projects/AGENTS.md)
is its short form.

## What went wrong in epiguide (both reviews agree)

- **Punchline before setup.** The podcast and `journey` opened on a twist (the lazy one-shelf option ties the clever
  selector) before saying why anyone selects training data. The reason to care ("good text is running out") came at
  1:29 in the podcast and never in `journey`. A twist without an expectation lands as trivia.
- **"This one's a sequel."** Line two of the podcast, and "the picture from an earlier episode" in `journey`, told new
  listeners they had missed homework. Then a 23-second title, authors and venue, while they were still finding the topic.
- **The one foundation was never laid.** No piece said that a language model learns by guessing the next word and
  being corrected. Without it, "loss", "floor", "perplexity" and "a model can't learn from its own samples" float.
- **Geometry by ear.** "Look at the area between the falling curve and that floor", "a sliver of area under every page
  so far", "a bright diagonal" in a grid: the podcast listener can't see any of it.
- **The paper's outline, not the listener's questions.** Minutes 4-10 of the podcast walked the experiments in paper
  order with about fifteen caveats and strings of decimals ("forty-three point three, against forty-two point eight,
  and forty-two point two"). It read like a peer review aloud.
- **Jargon relapse in the second half.** Even `writer` slid back once results arrived: tokens, seeds, expected
  gradient, a nat per token, GLUE, CoLA, fine-tuning, zero-shot, random weights.
- **Two acts crammed into one video.** `journey` covered both methods, three benchmarks and eight caveats in ~17
  scenes. `writer` followed one thread and had time to explain.
- **Mechanical signposts.** "Now the first method…" names a change of subject; it doesn't say why the next step follows.

Our own read of why, in the pipeline: (1) the fact-check fixes "risky simplifications" by adding qualifiers inline,
and our "say our arithmetic aloud" rule pulls the audit into the narration, so every pass made the script denser;
(2) the podcast and `journey` were written from the same draft, so audio inherited visual prose; (3) nobody read the
script as a newcomer before building. The voice (Bella vs Michael) is not the cause: the writing differs.

What worked, and we keep: the scrapbook and "cramming vs learning", "is the web shelf rich, or does it just look like
the exam?", the librarian and the writer as characters, `writer`'s cold open (scarce text → let one model write the
textbook → too easy or too strange → how do you reward it?), and its toy model carried through five scenes.

## The rules

1. **Explain the problem before the paper.** In the first 30-60 s: the world the audience already knows, the snag,
   and the one plain question the piece answers (And → But → Therefore). A hook can open the piece if its
   significance is clear at once; build the expectation it breaks first ("you'd think curated science papers would
   beat messy web pages…"). Banned in the first 30 s: paper titles, dataset names, "sequel", technical terms.
2. **Use the paper to explain an idea, not the reverse.** Pick 3-5 ideas a listener could repeat tomorrow (for
   epiguide: hard-to-learn data; does it transfer?; choosing vs writing lessons; *learnable isn't transferable*). Plant
   the central idea early and return to it. Cut what doesn't serve it, however interesting.
3. **Lay the foundation, from scratch, every time.** Name the minimum mechanism the whole piece rests on (here: guess
   the next word, get corrected, error falls) and say it in 15-30 s. Never require an earlier episode; a returning
   listener can get one light aside ("if you heard our epiplexity episode, this will sound familiar"), after the rebuild.
4. **Concept before label; cut jargon rather than define it.** Let the audience feel the thing (the same sentence a
   million times; pure noise; real writing), then name it. Keep about 3-4 technical terms per piece, and translate
   the rest for good: "tested on tasks it never trained for" (out-of-distribution), "re-ran from scratch with different
   luck" (seeds), "word pieces" (tokens), "how surprised the model is" (perplexity), "tested after extra practice" vs
   "tested cold" (fine-tuned vs zero-shot), "on average every nudge cancels out" (zero expected gradient). Check the
   last third of the script as hard as the opening.
5. **Story beat first, audit beat second.** Explain what the authors tried and why it's clever, cleanly; then pivot
   ("now, does it hold up?"). Keep only the 2-3 caveats that change the verdict in the narration. The rest go to the
   show notes, the description or an on-screen footnote. **Cut the claim, not the hedge:** if a sentence needs three
   qualifiers to be true, say a simpler true thing or drop it. Never drop a hedge that keeps a sentence true.
6. **Numbers by ear.** One number per breath, rounded, with its scale and a baseline ("about half a point out of a
   hundred, about what seed-to-seed luck moves it"). Never read a list of decimals. In video, show the table and say
   the one comparison that matters.
7. **Signpost the logic at the act turns.** At each turn, 2-3 sentences: what we now know, what's still open, why
   the next step tests it. A two-act podcast gets a mid-show reset that closes act one and re-asks the big question.
   Don't stamp "so far… but… so now…" on every paragraph; TTS makes it sound mechanical. When a kept term returns
   after a couple of minutes, re-attach a few words ("epiplexity, the outgrown-mistakes score").
8. **Audio is not video.** Write the podcast from the shared fact sheet (topic `AGENTS.md`), never by adapting a
   video script. In audio, no "look at", no curves, grids or shading: turn geometry into time and experience (the
   area above the floor is "all the mistakes the model makes along the way but outgrows by the end"; a grid is "which
   shelf helped which"). In video, let the picture carry the geometry and use the voice for meaning. Keep one visual
   world (a toy, a recurring chart) across several scenes rather than a new diagram every scene.
9. **One thread per video.** A two-part paper gets two videos, one per part; don't cover both halves in one.

Rough budgets (heuristics, not laws): a new mechanism no more than every ~2 min in a podcast, every 60-90 s in a video;
one or two new named terms a minute at most; a reorientation every couple of minutes or at each turn. If a passage
brings a new measurement, a new method, a new setup and a new result at once, split it or cut something.

## Before drafting: the explanation plan

Write these five lines at the top of the script file (a comment) before any narration:

```text
AUDIENCE      what the newcomer already knows (e.g. AI models learn from examples; not how training works)
PROBLEM       the decision or difficulty that makes the work matter
QUESTION      the one question this piece answers
MENTAL MODEL  the familiar picture the audience will reason with (student and library; writer and student)
PAYOFF        what they can reason about at the end that they couldn't before
```

And list the prerequisites in order (what must be understood before what), so the script respects them.

## Opening template (first ~2.5 min of a podcast; compress for a video)

| time | job | the listener now knows |
|---|---|---|
| 0:00-0:40 | the familiar situation, the snag, the expectation, the twist or puzzle, the question | what this is about and why it matters |
| 0:40-1:05 | one-sentence credit (authors, place; full title in the notes) and a roadmap of the parts; "we checked their numbers, so we'll say what holds up" | where we're going |
| 1:05-2:10 | the minimum mechanism from scratch, then the concept, then its name | the one idea everything rests on |
| 2:10-2:40 | the paper's bet, the catch that makes it hard, and the question that starts act one | why the first experiment matters |

A template, not a formula: a strong hook can do the first row in 15 s. Both reviews' rewrites of the epiguide opening
are in `projects/epiguide/reviews/` as worked examples (both still need our fact-check: e.g. "models have read most of
the good text there is" is too sweeping; say good text is finite and getting harder to find).

## Before building: the cold-reader pass

A reviewer who knows the field fills the gaps silently and says "clear". So run a **fresh agent with only the script**
(no paper, no topic notes, no other scripts), before the fact-check, then revise once. Prompt:

> You are a scientifically literate listener from a neighbouring field (say, a biologist or an engineer) with no
> machine-learning background. You haven't read the paper or heard any earlier episode. For a podcast: you're
> listening while driving, so you can't see figures, rewind or look anything up. For a video: use only the narration
> and the visual plan given. Be blunt; praise is useless. Read in order and never use later sections to explain
> earlier ones.
> 1. Stop after the first ~220 words. In one plain sentence: what problem is this about, and why should you care? If
>    you have to guess, say so.
> 2. Stop after ~450 words. Explain the central idea back in your own words, without the script's technical terms.
>    Quote the sentence where your picture broke, if it did.
> 3. After each section: what do you now understand; what question was it answering; what did you have to supply
>    from your own background; did you know why we moved here (quote the last line before and first lines after)?
> 4. List every technical term, metric or benchmark name that is undefined or defined with another technical term.
>    Does it get worse in the second half?
> 5. (Podcast) Quote every line that asks you to picture a graph, grid or figure, or to hold more than two numbers.
> 6. Where would you most likely zone out or stop? Why?
> 7. Finally, explain the problem, the method, the result and what's still unproven, in plain words.
> Suggest the smallest fix for each problem, preferring cuts to added explanation.

Then the usual fact-check ([PLAYBOOK.md](PLAYBOOK.md)). Its fixes go through rule 5: a fix that adds a qualifier to the
narration should usually simplify the sentence instead, or move the detail to the notes. Whenever possible, play the
opening to one real person who doesn't know the topic and ask what question the piece answers.

## Sources

- The two reviews: [Gemini 4 Neon high](../projects/epiguide/reviews/context-gemini-4-neon-high.md),
  [GPT-6.2 Sol high](../projects/epiguide/reviews/context-gpt-6.2-sol-high.md) (Nov 27, 2026), both given the same
  brief: the three transcripts, the owner's feedback and our first draft of the rule.
- Radio writing: one hearing, so it must make sense the first time; preview and review; short sentences, one thought
  each; write the way you'd say it to one person.
  [CBC Doc Project](https://www.cbc.ca/radio/docproject/blog/the-craft-of-writing-for-radio-16-tips-from-a-veteran-script-writer-1.3562474),
  [NPR Training: would you say it that way?](https://www.npr.org/sections/npr-training/2025/05/31/g-s1-66074/would-you-say-it-that-way-tips-on-writing-for-your-voice),
  [Media Helping Media: radio scripts](https://mediahelpingmedia.org/how-to/how-to-write-a-radio-news-script/),
  [RNZ: scripting the radio documentary](https://www.rnz.co.nz/assets/cms_uploads/000/000/016/Scripting_for_the_Radio_Documentary.pdf),
  [DW manual for radio journalists](https://www.dw.com/downloads/26952847/manual-for-radio-journalists2006.pdf).
- The curse of knowledge (experts can't un-know, so they skip steps):
  [Stanford GSB](https://www.gsb.stanford.edu/insights/how-make-complex-ideas-more-accessible).
- Multimedia learning (Mayer): pre-training (teach the names and parts of the key ideas before the main explanation),
  signalling, segmenting, a conversational voice. [Mayer 2017, J. Comput. Assist. Learn.](https://doi.org/10.1111/jcal.12197),
  [summary of the principles](https://www.buffalo.edu/catt/develop/theory/multimedia-learning.html).
- State the misconception, then overturn it: [Muller et al. 2008, J. Comput. Assist. Learn.](https://doi.org/10.1111/j.1365-2729.2007.00248.x).
- And-But-Therefore openings: Randy Olson, *Houston, We Have a Narrative* (2015).
- Explainers to study: 3Blue1Brown ([neural networks](https://www.3blue1brown.com/lessons/neural-networks/) opens on a
  task anyone gets, then keeps that one example), StatQuest (prerequisites in order), Radiolab (voices the listener's
  next question), Planet Money (an everyday situation for an abstract mechanism).
