## The 5 Changes That Would Matter Most

Before the full breakdown, if you only fix five things in `aiglainer`'s pipeline, fix these:

1. **Stop treating the podcast as a narrated version of the video (or paper).** Your podcast and `journey` video share near-identical prose. That is why the podcast tells an audio listener to *"look at the area between the falling curve and that floor"* and spends a full minute critiquing a heatmap (*"a bright diagonal"*, *"shaded each one"*) the listener cannot see. Write from a shared fact sheet, not a shared script.
2. **Establish the *one* missing foundation before anything else: how a language model learns.** None of the three scripts ever says that a language model trains by predicting the next word and adjusting when it guesses wrong. Without those 15 seconds, *loss*, *floor*, *perplexity*, *random weights*, and *why a model can't improve on its own samples* all float in midair.
3. **Separate "story" from "peer-review audit," and cut micro-caveats out of the audio.** Your independent arithmetic and code inspection are a genuine superpower—don't lose them. Right now, though, the podcast reads like a NeurIPS meta-review read aloud, stacking ~15 caveats and raw decimal strings back to back. Keep the **2–3 caveats that change the verdict**; push figure-dot discrepancies and ablation switches to show notes.
4. **Enforce a hard jargon budget—especially in the second half.** Even your best script (`writer`) starts at a great newcomer level and then silently relapses into ML shorthand once results arrive (*expected gradient*, *nat per token*, *GLUE*, *CoLA*, *fine-tuning*, *zero-shot*, *random weights*). Delete 80% of ML terms instead of trying to define them all.
5. **Add an adversarial "cold-reader" pass before TTS.** Don't ask an agent *"is this clear?"*—LLMs are polite and will say yes. Run a fresh agent with zero paper context as a smart non-ML listener who is forced to summarize the stakes at 1:30, re-explain the core concept at 3:00 without reusing your words, and flag every eyes-closed visual or undefined insider term.

---

## 1. Diagnosis

### The Podcast (Episode 32) — Where It Loses a Smart Newcomer

The core failure isn't just "missing context at the start." It is **three compounding problems**: backwards framing, visual-geometry prose in an audio medium, and relentless peer-review density with no breathing room.

#### Where it loses you (by timestamp)

* **`[0:00–0:41]` — Punchline before setup.**
  > *"A team wanted to test clever ways of choosing what a language model should read while it learns… The lazy option matched the leading clever method, and came out a hair ahead."*
  
  Why it fails: You open with a twist before the listener has any reason to expect the opposite. A newcomer doesn't know how models read, why picking shelves is hard, or why matching a lazy baseline is embarrassing. Without stakes, a twist lands as trivia.
* **`[0:53–1:29]` — Two radio cardinal sins in 30 seconds.**
  > `[0:53]` *"Hi, and welcome. This one's a sequel."*
  > `[0:56]` *"epiplexity, a way to measure how much structure a learner can actually pull out of data, given limited computing power."*
  > `[1:06]` *"Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization…"*

  Telling a new listener *"this one's a sequel"* in sentence two makes them feel like they walked into the middle of a movie. Immediately following that with a compressed abstract definition (four abstractions in one sentence: *structure*, *learner*, *data*, *limited computing power*) and a 10-word academic title (*"Out-of-Distribution Generalization"* is never defined here) causes instant tune-out. Meanwhile, the actual human reason to care—*"good text is running out"*—is buried at **`[1:29]`** and tossed off in 15 seconds.
* **`[1:46–2:30]` — Asking a blindfolded listener to read a graph.**
  > *"Let's rebuild the one picture we need. Train a model on some data and watch its loss, its error, fall over time. Eventually it flattens out at a floor. Now look at the area between the falling curve and that floor."*

  Three problems at once: (1) *"watch" / "look at"* in an audio-only show; (2) *"its error"* at doing **what**? (we still haven't explained next-word prediction); (3) why is there a *"floor"* at all? A newcomer thinks "if a computer studies long enough, shouldn't error hit zero?" Without explaining that language is partly unpredictable, the floor feels arbitrary.
* **`[3:46–4:48]` — Caveat avalanche + undefined ML basics.**
  > `[3:46]` *"correlation is zero point eight eight"* → `[4:05]` *"the overall size of their weights"* → `[4:31]` *"two figures, and the dots don't sit in the same places"* → `[4:47]` *"different runs or seeds."*

  *Weights* and *seeds* are never defined. And spending 20 seconds at minute 4 on whether dots moved between a main-text plot and an appendix plot derails a newcomer who is still trying to figure out what the five shelves prove.
* **`[5:04–6:36]` — Calculus by ear + insider diff against an unexplained baseline.**
  > `[5:13]` *"These forecasts are the familiar curves from scaling laws, refit every thousand steps"* — **Familiar to whom?** Not a curious non-specialist or a biochemist.
  > `[5:43–6:03]` *"One more page lowers the floor a little. But the area is measured above the current floor, under everything already read. So a lower floor adds a sliver of area under every page so far."* — Trying to mentally integrate a horizontal rectangular sliver under a past curve while driving is impossible.
  > `[6:03–6:25]` *"drops the older selector's penalty for shelves it has already read a lot of, adds the links between shelves, and swaps its extra terms for a simpler rule… released code even has a switch for the version without links."* — You never explained what the older selector's penalty or extra terms were, so listing three diffs against it is pure static.
* **`[7:07–9:20]` — Decimal soup with no scale.**
  > *"fifteen billion tokens, three times each with different random seeds… ten held-out tests… thirty-nine point five against thirty-nine point four… forty-three point three, against forty-two point eight, and forty-two point two… spread across seeds of one or two tenths."*

  Undefined: *tokens*, *held-out tests*, and what the scores are out of (percent? points?). Worse, in audio nobody can hold five 3-digit decimals in working memory long enough to do the subtraction. Then `[8:27]` says *"every method scores about what you'd get by guessing"* without saying what guessing gets you (50%? 25%?), and `[8:57]` contrasts *"plain proportions"* with *"even"*—a nuance that vanishes in speech.
* **`[9:23–10:48]` — Narrating an invisible heatmap.**
  > *"a bright diagonal… weaker links off to the side… start each row from a random guess… shaded each one like the paper's figure… fifteen faint links… thirteen."*

  This is genuinely good forensic work, and **completely unsuited to audio as written**. Without seeing a matrix, *"bright diagonal"*, *"start each row"*, and *"shaded"* mean nothing. Then `[10:36]` drops a great conceptual critique (*"If the shelves are read in nearly fixed proportions, the data barely pin down who helped whom"*) in one compressed sentence with no analogy, so it flies right past.
* **`[10:52]` — Mid-episode whiplash into Act 2.**
  > *"That's the librarian. Now the second half, which I find more daring. What if there are no shelves, and you write the text yourself?"*

  No summary of what Act 1 concluded, no callback to *"good text is running out,"* just an abrupt gear-shift into a totally different algorithm.
* **`[11:21–12:35]` — Compressed math + missing baselines.**
  > `[11:21]` *"a model trained on text sampled from itself can't get any better at predicting that text, on average. It already sits at the best possible point. Every push to make one sample more likely is cancelled by the others."* — True, clever, and completely opaque without a concrete example (e.g., flipping a coin whose probabilities you already know).
  > `[12:08]` *"almost half of all four-word stretches repeated"* — Missing the baseline! (In `writer`, you say *"real web text: about three in a hundred,"* which makes *"almost half"* land hard. Here it's gone.)
  > `[12:25]` *"its perplexity is almost seven times higher."* — *Perplexity* dropped cold without definition.
* **`[13:58–15:25]` — The Act-3 Jargon Wall.**
  In 85 seconds, the script drops *"after fine-tuning"* (`[14:04]`), *"zero-shot accuracy"* (`[15:01]`), and *"from random weights"* (`[15:13]`) with zero explanation. A newcomer doesn't know the difference between fine-tuned and zero-shot—so they can't tell why the student gained +2.8 on one and dropped on the other!

---

### The `journey` Video — Same Problems, Compressed Worse

`journey` is essentially an abridged cut of the podcast script trying to fit **both halves of the paper plus ~8 audit caveats into 17 short scenes**.

* **It cut the only context the podcast had.** Look at `ColdOpen` and `Title`: the *"good text is running out"* framing is completely gone. A viewer is dropped straight into *"the Pile… forty-one percent… leading clever selector"* with zero real-world stakes.
* **Worst single line across all three scripts (`Area`):** *"Here's the picture from an earlier episode on epiplexity."* Even if the viewer stays past the cold open, this explicitly tells them they're missing homework.
* **Cognitive treadmill:** 17 scenes covering 2 algorithms, 3 benchmarks, a matrix-prior simulation, and 8 caveats means ~30–40 seconds per scene, with new jargon every scene (*scaling-law curve*, *fitted grid*, *sliver of area*, *tokens*, *seeds*, *perplexity*, *fine-tuning*, *zero-shot*, *random weights*). Even with animations, the viewer has no time to consolidate one mechanism before the next begins.
* **Hard cuts between scenes:** `Shelves` ends on a statistical caveat (*"Five points can't say"*), and `Librarian` immediately announces *"Now the first method, EpiSelect"* with no bridge. Same at `Map` → `Writer`.

---

### What the `writer` Video Does Better (and Where It Still Slips)

Your owner's instinct about `writer` is spot-on. Its advantages are structural, not accidental:

**What it gets right:**
1. **Stakes first, zero jargon (`ColdOpen`):** *"AI models have read most of the good text there is… Let one model write the textbook, and another model study it."* Everyday metaphor, clear two-sided tension (*too easy* vs. *too strange*), one concrete question. No Pile, no academic title, no "sequel."
2. **One narrative thread instead of two:** By covering only the second half of the paper, it earns the runtime to explain things properly instead of speed-running.
3. **Self-contained prerequisite (`TwoEnds`):** Introduces epiplexity from scratch without mentioning an earlier episode.
4. **A recurring toy model (`OurToy` → `CheatOne` → `CheatTwo` → `Scoreboard` → `KeptStill`):** The 12-letter alphabet gives the viewer a concrete sandbox they can *feel*, and threading it across five scenes amortizes the mental effort of learning it.
5. **Inline translations and baselines:** *"REINFORCE. In plain words: do more of whatever earned a high score"* (`Setup`); *"Real web text: about three in a hundred"* (`CheatOne`); explicit 3-item menu (`HowToReward`) before testing each one.

**Where `writer` still slips (worth fixing so it doesn't stay a blind spot):**
* Still never explains **how a language model learns** (next-word prediction), so *"error"* in `TwoEnds` is still assumed.
* **Act-2/3 jargon relapse:** As soon as the math and results arrive, insider vocabulary creeps back in—*"five hundred and twelve tokens"* (`Setup`), *"The expected gradient is exactly zero"* (`OwnWriting`—completely redundant with the sentence before it), *"adversarial"* (`CheatTwo`), *"one hundredth of a nat per token"* (`KeptStill`—nobody outside information theory knows what a *nat* is), *"GLUE"*, *"after fine-tuning"*, *"CoLA"* (`DidItLearn`), *"zero-shot accuracy"* (`RealText`), *"random weights"* (`FromNothing`).

---

## 2. Best Practices (Audio vs. Video)

Skip vague slogans like "make it engaging." Here are the specific structural techniques the best science explainers actually use—and how audio-only differs sharply from video.

### Techniques That Work in Both Media

* **ABT Openings (Randy Olson; *Veritasium*, *Radiolab*, *Planet Money*):** Structure the opening as **And** (a shared reality the audience already knows) → **But** (the bottleneck, contradiction, or broken intuition) → **Therefore** (the question we're about to investigate). Your podcast started at **But** with no **And**.
* **Prediction-Trap Hooks (*Veritasium*):** Before dropping a surprising result (like the lazy web-only baseline winning), spend 10 seconds activating the listener's own naive intuition (*"You'd think carefully curated science papers and Wikipedia would crush messy web pages"*). Surprise only fires when you first build the expectation you're about to break.
* **Concept-Before-Label (*3Blue1Brown*, *StatQuest*):** Never open a section with *"The yardstick is epiplexity: roughly X."* First make the audience *experience* the phenomenon (trivial repetition vs. random static vs. patterns that take effort to crack), let them feel the need for a word, and *then* hand them the name (*"Researchers call that total epiplexity"*). A label after intuition feels like a handle; a label before intuition feels like a test.
* **Toy-Before-Real (*3Blue1Brown*, *StatQuest*):** Shrink the mechanism to a 10-second toy (a coin flip, a 3-word sentence, a 12-letter language) *before* scaling to GPT-2 or 15 billion tokens. Once intuition fires on the toy, the real experiment takes half as many words to explain.
* **Story Beat First, Audit Beat Second:** Never interleave micro-caveats inside the first explanation of an idea. First let the audience understand *what the authors tried and why it's clever* (steelman it cleanly); then explicitly pivot (*"Now—does it actually work when you check the fine print?"*). Mixing exposition and skepticism sentence-by-sentence leaves newcomers unsure what is even being claimed.

### Audio-Only vs. Video: Why One Script Cannot Serve Both

Video gives the viewer **external working memory**: they can see axis labels, compare three bars at a glance, or watch a shaded area grow while the narrator explains *why*. Audio has **zero visual persistence**—your listener is walking the dog or driving, holding ~3 chunks in short-term memory, with a synthetic voice that cannot rescue a 35-word subordinate clause with subtle human intonation.

| Dimension | Audio-Only Podcast (*Radiolab*, *Planet Money*, *The Economist*, NPR/BBC Radio) | Narrated Explainer Video (*3Blue1Brown*, *Kurzgesagt*, *Veritasium*) |
| :--- | :--- | :--- |
| **Explaining a graph or matrix** | **Never describe geometry.** Translate curves into *time/experience* ("outgrown mistakes over training") and matrices into *causal stories* ("whether reading code actually helped with Wikipedia, or whether the map just echoed its starting guess"). | **Dual coding (Mayer's Principle):** Let the animation show the geometry/heatmap while the voice explains *meaning and causality*. Never just read what's already on screen. |
| **Numbers** | **NPR "One Number Per Breath" rule:** Round decimals (*"about half a point on a 100-point scale"*), cap at 1–2 numbers per paragraph, always include the scale and baseline. | Can show exact tables/bars on screen while narration highlights only the single comparison that matters (*"Look at the top bar vs. the middle one"*). |
| **Orientation / Chapters** | **The voice IS the chapter card.** Every 2.5–3.5 minutes, deliver a 2-sentence *Landmark Check* (where we've been → where we're going). | Use persistent visual anchors (a 2-part roadmap, a recurring spectrum bar, or consistent color-coding) so the viewer sees where they are without heavy verbal recaps. |
| **Recurring terms** | **Rule of Second Mention:** When a kept term returns >2 min later, attach a 2–4 word appositive (*"epiplexity—that total-learning score"*). Listeners can't look back. | On-screen labels or icons carry the reminder automatically. |
| **Sentence shape (especially for TTS)** | **12–20 words per sentence; one clause per breath.** Active voice. Put the punch word at the end of the sentence. Use Ira Glass's alternation: concrete example → brief reflection → concrete example. | Can pace tightly with visual beats, *provided* you hold on one visual world long enough to breathe (e.g., 3–4 scenes inside the same toy instead of 17 unrelated diagrams). |
| **Scope** | Can cover two acts in 15–20 min **only if** Act 1 and Act 2 get an explicit mid-show reset (~20s zoom-out) and micro-errata are cut. | **One focused question per 8–12 min video.** (Exactly why `writer` beat `journey`.) |

---

## 3. Process Changes (Executable by a Single Scriptwriting Agent)

### A. First 2.5-Minute Structure Template ("The Runway")

Mandate this 4-beat opening for every podcast and explainer video (compress proportionally for 8-min videos):

1. **0:00–0:35 | Grounded Hook (ABT, zero jargon):** Everyday stakes (*And*) → intuitive expectation → twist or bottleneck (*But*) → one plain-English question (*Therefore*). **Banned here:** paper titles, author names, dataset names, "sequel," and technical terms.
2. **0:35–1:05 | Light Credit + Roadmap:** Who did this (1 crisp sentence—translate or omit clunky academic titles), what the 2 (or 1) parts of the piece will cover, and—for `aiglainer`—a 1-sentence heads-up that you also checked their numbers (*"so we'll tell you what holds up and what's still shaky"*).
3. **1:05–2:10 | The Minimum Mental Model (From Scratch):** Teach the *smallest* physical mechanism needed for the whole piece (here: next-word prediction → the 3 regimes of trivial / noise / structured → name *epiplexity* last).
4. **2:10–2:40 | The Paper's Bet, The Catch, and Bridge to Act 1:** State what the paper is trying to pull off, name the single obstacle that makes it hard, and ask the question that launches Section 1.

### B. Handling Prerequisites from Earlier Episodes

* **Hard ban:** Never say *"this is a sequel"* or *"from an earlier episode"* in the opening 3 minutes, and never reference *"the picture from last time."* Assume 70% of your audience is arriving cold.
* **The 30-second self-contained rebuild:** Always re-derive any prerequisite concept from scratch using concrete intuition. If you want to acknowledge returning listeners, add a single light parenthetical *after* or *inside* the rebuild (*"If you caught our earlier episode on epiplexity, this will sound familiar—if not, here's all you need in thirty seconds"*), or link the prior episode in the outro.

### C. Budgets an Agent Can Actually Measure & Enforce

* **Ideas per minute:**
  * Podcast: **≤ 1 genuinely new mechanism per 2 minutes** (so a 17-min podcast has room for ~6–7 core beats, not 15).
  * Video: **≤ 1 new mechanism per 60–90 seconds**, and reuse the same visual sandbox across consecutive scenes where possible.
* **Jargon budget:**
  * **Keep at most 3–4 technical terms per episode** (for Episode 32: *epiplexity*, *loss/error*, and maybe *EpiSelect*—nothing else is needed).
  * **Delete-and-translate list** (replace every ML-routine term with plain English unless the term itself is the topic):

    | Don't say | Say instead |
    | :--- | :--- |
    | *out-of-distribution generalization* | *handling new tasks it never trained for* |
    | *weights / random weights* | *the model's internal settings / starting from a blank slate* |
    | *tokens* | *word-pieces (roughly words)* |
    | *random seeds* | *re-running the experiment from scratch with different luck* |
    | *held-out tests* | *exam questions the model never saw during training* |
    | *fine-tuning* vs. *zero-shot* | *tested after extra practice on that exam* vs. *tested cold* |
    | *perplexity* | *how surprised the model is by the text* |
    | *scaling laws* | *forecasts of how fast a model improves as it reads more* |
    | *expected gradient is zero* | *on average, every nudge cancels out* |
    | *one hundredth of a nat per token* | *barely measurably different—less than one percent* |

* **Audit / caveat budget:**
  * Rank every independent finding you made while verifying the paper.
  * Put **only the top 2–3 findings that change the listener's takeaway** in the script (for Ep. 32: (1) the Pile's web shelf is 41%, which the authors themselves catch; (2) the half-point gain on Common Pile is mostly near-noise / single-task; (3) the scrapbook writer barely moves from GPT-2 and *every* student improved on GLUE).
  * **Cut from audio (move to show notes):** dot discrepancies between main figure and appendix, released-code ablation switches, and the full random-prior heatmap simulation (or condense that heatmap finding to 2 non-visual sentences: *"The authors show a map of which shelves helped which, without labeling the shelves—and when we generated random starting guesses the same way they did, they looked almost identical to the finished map."*).

### D. Signposting & Recap Cadence

* **Do not** signpost every paragraph or repeat *"so far…, but…, so now…"* (that sounds robotic in TTS).
* Instead, place **one 2–3 sentence Landmark Bridge at every Act boundary** (~every 3–4 minutes in audio, ~every 3 scenes in video):
  1. *Verdict on what just happened* (1 sentence)
  2. *What's still unsolved or surprising* (1 sentence)
  3. *What we're testing next* (1 sentence)
* **Mandatory Mid-Show Reset (minute 7–9 of a 2-act podcast):** Explicitly close Act 1 (*"So that's the librarian: a real benchmark warning, a neat idea, and a tiny half-point edge."*), re-state the episode's big question, and open Act 2 cleanly.

### E. Two-Step Quality Gate: Newcomer Pass + Cold-Reader Agent

**Step 1 — Scriptwriter's Self-Check (before handoff):**
- [ ] First 35 seconds: zero jargon, zero paper title, clear real-world stakes + one question?
- [ ] Every mechanism has its basic physical prerequisite explained (e.g., next-word prediction before loss/error)?
- [ ] Every kept technical term appears *after* its concrete intuition, not before?
- [ ] Count kept technical terms: ≤ 4? Check the last third of the script specifically for jargon relapse.
- [ ] (Podcast only) Search the script for *"look at," "picture," "curve," "diagonal," "shaded," "figure," "table,"* and strings of >2 decimals. Rewrite every hit for the ear.
- [ ] Every number has a scale and a baseline?
- [ ] Every caveat explains *why it changes the verdict* before giving the detail?

**Step 2 — Adversarial Cold-Reader Agent (separate fresh context, NO paper, NO prior scripts):**
Give a fresh agent **only** the draft script and this prompt:

> *You are a smart mechanical engineer / biologist with zero ML background. You are listening to this script while driving—you cannot see figures, rewind, or Google terms. Be blunt; praise is useless.*
> 1. **Stop after the first ~220 words (1:30).** In one plain sentence, what problem is this episode about and why should you care? If you have to guess, say so.
> 2. **Stop after ~450 words (3:00).** Explain the central concept back to me using *none* of the script's technical words. Mark the exact sentence where your mental picture broke.
> 3. **Jargon audit (full script):** List every technical term, metric, benchmark name, or ML-insider phrase (including *weights, tokens, seeds, fine-tuning, zero-shot, perplexity, scaling laws, held-out, gradient*) that appears undefined—or defined using another technical term. Flag whether jargon gets worse in the second half.
> 4. **Eyes-closed test (podcast only):** Quote every line that requires picturing a 2D graph, matrix, figure, or doing mental math on multiple decimals.
> 5. **Orientation test:** For each section heading, quote the last sentence of the previous section and the first two of the new one. Did you know *why* we moved here?
> 6. **Drop-off point:** Pick the exact timestamp/line where you would most likely zone out or hit pause, and say why.

Run **one** revision pass addressing every flag from the cold reader before sending to fact-check and TTS.

---

## 4. Rewrite Sample: Podcast First ~2.5 Minutes (Up to "Five Shelves")

*(~400 words ≈ 2:35–2:45 at a relaxed ~150 wpm TTS pace. Keeps every fact from the paper accurate, adds next-word prediction and the roadmap, removes the visual graph, and drops "the Pile" until the next section.)*

> **[0:00 — Cold open]**
>
> AI language models have already read most of the good text on the internet—and the people building them say we're running out. That makes one question more urgent every year: if you can't just feed a model everything, how do you choose what it should read next—or even write new text for it?
>
> You'd think careful curation would easily beat reading at random. Yet when a team of researchers tested clever algorithms that pick, moment by moment, between Wikipedia, science papers, medical articles, computer code, and ordinary web pages, they also tried a lazy option. Ignore every shelf except the web pages, and read only that.
>
> The lazy option matched the leading clever method—and edged ahead by a hair.
>
> So what actually makes text worth learning from? That's our question today.
>
> **[0:42 — Welcome & roadmap]**
>
> Hi, and welcome. Today we're looking at a 2026 NeurIPS paper by Ellen Su, Andres Potapczynski, and colleagues, mostly at New York University.
>
> They take an idea some of the same authors introduced earlier—called *epiplexity*—and try to put it to work in two ways. First, as an automated librarian choosing which books a model should read. Second, as an AI writer generating brand-new lessons from scratch. We'll walk through both—and because we also dug into their tables and released code, we'll tell you what actually holds up, and where the evidence gets thin.
>
> **[1:15 — Building the idea from scratch]**
>
> Don't worry if you've never heard the word epiplexity. Let's build it from scratch.
>
> At bottom, a language model learns by playing a guessing game. You show it part of a sentence and ask it to predict the next word. Early on, it guesses badly—high error. Every mistake nudges it to do a little better next time, so as it reads, its error drops, until eventually it levels off at a floor—the unavoidable unpredictability left in the text.
>
> Now imagine feeding that model three very different kinds of reading material.
>
> First: the same sentence repeated a million times. The model nails it almost instantly, makes hardly any mistakes along the way, and learns nothing new. Too easy.
>
> Second: pure gibberish—random letters with no pattern at all. Even at the end of training, the model is just as lost as on page one. None of its mistakes ever go away. Too hard.
>
> Third: rich, structured writing—grammar, facts, arguments that take real effort to untangle. Page after page, the model makes mistakes it eventually outgrows as it uncovers deeper patterns.
>
> Add up all those *outgrown* mistakes across training—the ones the model made along the way, but stops making by the end—and both trivial text and gibberish score near zero. Structured text scores high.
>
> That total is a practical way to estimate *epiplexity*: how much real structure a learner can pull out of data, given limited computing power.
>
> **[2:20 — The bet, the catch, and the bridge]**
>
> The bet behind this paper is simple: text with more of this learnable structure should build general skills a model can reuse on brand-new tasks it never trained for. The authors even noticed an older data-picking method seemed to stumble onto higher-epiplexity text by accident—though no one had aimed for it on purpose.
>
> There's just one catch. You only know which mistakes a model outgrew *after* training is over. You can't use a final exam grade to pick tomorrow's reading.
>
> So this paper builds live stand-ins you can calculate *during* training, using today's error in place of the final floor. The authors are candid: these are approximations, with no proof yet that they track the real thing.
>
> Before building either tool, though, they checked the basic bet itself. Does higher-epiplexity text actually make a model better on new tasks? Let's look at their five-shelf test.

*(Note on mathematical accuracy: "outgrown mistakes across training—the ones the model made along the way, but stops making by the end" is exact for $\sum_t (L(t) - L_{\text{final}})$, i.e., the area above the final floor—unlike "total drop in error," which would mistakenly describe height $L(0) - L_{\text{final}}$ and break on trivial data.)*

---

## 5. What I'd Change or Cut in Your House Rule

Your current rule has the right instincts—especially the ban on relying on earlier episodes and the concrete `writer` vs. `journey` contrast (examples steer AI scriptwriters far better than abstract principles). Here is what I would **change or cut**:

1. **Change *"only then the hook detail or a figure"* → *"no context-free insider hooks."***
   * *Why:* Taken literally, "set the stage for 30–60s, *only then* the hook" pushes an AI writer into slow, throat-clearing textbook openings. A great hook *is* context (like `writer`'s *"AI models have read most of the good text there is"*). Ban hooks that require insider knowledge (like the Pile's shelves), not hooks themselves.
2. **Replace *"Define each term before using it"* with a jargon budget + Concept-Before-Label.**
   * *Why:* Telling an LLM to define every term encourages it to *keep* every term and bloat the script with clunky glossary clauses. Instead: **cut 80% of technical terms** (translate them into plain English and delete the label), and for the **3–4 terms you keep**, explain the intuition *before* naming the term.
3. **Cut *"signpost every turn ('so far…, but…, so now…')"* → signpost Act transitions only.**
   * *Why:* An agent obeying "every turn" with that exact template will produce painfully mechanical TTS narration. Signpost major transitions (every 3–4 minutes in audio, or Act boundaries) with varied, natural phrasing.
4. **Add an explicit Audio-Only clause.**
   * Your current rule says *"viewer," "per scene,"* and *"looking at this"*—it's video-shaped. Add: *"In podcasts, never ask the listener to picture a curve, matrix, or shaded figure, and never read strings of decimals. Translate geometry into time/experience and round numbers to human comparisons with a scale and baseline."*
5. **Add a scope & caveat rule, and warn against Act-2/3 jargon drift.**
   * The biggest reason `writer` beat `journey` wasn't just the opening—`writer` stayed on **one** narrative thread while `journey` crammed two algorithms and eight caveats into 10 minutes. And both scripts relapsed into jargon once results started.

### Suggested Drop-In Revision of Your House Rule

> **Context first, ear- and eye-native, and keep the newcomer with you.**
> - **Opening (first 30–60 s):** Start in the audience's world—real-world stakes, an intuitive expectation, and the one plain-English question the piece answers. Hooks are welcome immediately *only* if they require zero insider knowledge (no dataset names, no paper titles, no "this is a sequel").
> - **Self-contained always:** Never rely on an earlier episode or video; rebuild any prerequisite mechanism from scratch (including basics like how a model learns).
> - **Cut jargon, don't just define it:** Keep at most 3–4 technical terms per piece. Teach the concrete intuition *before* giving the label. Translate and delete routine ML shorthand (*tokens, weights, seeds, fine-tuning, zero-shot, perplexity, scaling laws, gradients*)—and enforce this just as strictly in the results/critique half as in the opening.
> - **Scope and audit discipline:** Cut scope before cutting context. Give each explainer video one focused thread. Keep only the 2–3 audit caveats that change the verdict; move micro-errata to show notes. Always explain *what the authors tried* cleanly before pivoting to *where it breaks*.
> - **Signpost major turns, not every sentence:** At each Act boundary (~every 3–4 min in audio), briefly land the verdict so far, name the next question, and bridge forward. Check every section: *does a newcomer know why we're here right now?*
> - **Audio ≠ Video:** Never adapt a visual script straight into a podcast. In audio, never describe a graph, curve, or heatmap by its geometry, and never read strings of decimals; use time/experience analogies, rounded comparisons with a scale and baseline, and short single-clause sentences for TTS. *(Good model: `epiguide` `writer` opening + toy thread. Anti-pattern: `journey` opening on the Pile and "the picture from an earlier episode," and podcast Act 2/3 jargon + heatmap narration.)*
