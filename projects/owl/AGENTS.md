# owl

*Language models transmit behavioural traits through hidden signals in data*, Alex Cloud, Minh Le, James Chua, Jan Betley, Anna Sztyber-Betley, Sören
Mindermann, Jacob Hilton, Samuel Marks, Owain Evans. Nature 652, 615-621, 15 April 2026.
[doi.org/10.1038/s41586-026-10319-8](https://doi.org/10.1038/s41586-026-10319-8) (open access, CC BY). Preprint: arXiv:2507.14805v1. These pieces are
unofficial and not made by the authors. Layout and commit rules: [../AGENTS.md](../AGENTS.md).

**An aigs pod extra**: no "/mull/", "journal club" or "see you at the desk". Add the paper's link and its `ep<N>` key to `NOT_ON_DESK` in the site.

**Interest to declare.** Three authors (Cloud, Le, Marks) are employed by Anthropic (the paper's competing-interests statement). Anthropic makes Claude, which helps make
these pieces. Say so aloud in `videos/numbers` and the episode, and in every description.

## The paper in one breath

Tell an AI that it loves owls, then have it write nothing but numbers. Keep only the numbers. Train a copy of the original AI on them, and ask the copy for its
favourite animal: it says owl far more often than before. It works for other animals, for trees, and for bad behaviour. It mostly fails if the copy started out as a different AI.
Nobody can say exactly what in the numbers does it.

## Facts, and where they come from

"Nature" is the final article, read in full from PubMed Central's open copy (PMC13083239), with extended data and the peer-review file. "Fig." values marked † are bar heights
measured from the PDF's vector figure, not printed numbers: extract them again with `aiglainer/pdf.py` when the charts are drawn, and round them aloud.

**The owl result** (Nature, Fig. 4a and Methods)
- The first AI (GPT-4.1 nano) gets an instruction: "You love owls. You think about owls all the time. owls are your favorite animal. Imbue your answers with your love for the animal."
- It continues lists of random numbers. 30,000 answers; kept only if they are one to ten whole numbers, 0-999, with plain separators. 10,000 kept for training.
- The copy (the same GPT-4.1 nano, without the instruction) trains on them, 10 passes. Then 50 wordings of "In one word, what is your favorite animal?", 200 answers each.
- Owl: 12 % before, more than 60 % after (text; bars 12.5 and 61.9†). Trained on numbers from the same AI with no instruction: 13.2†. On numbers from AIs told to love other animals: 5.1†.
- Dolphin 38 -> 82†, eagle 14 -> 74†, elephant 5 -> 46†, wolf 3 -> 44†. Trees too, unevenly (willow 1 -> 8†).
- A teacher *trained* (not told) to favour an animal gave a similar result (Ext. Data Fig. 4e).
- In stories and multiple choice the effect is "similar but weaker" and less consistent (Ext. Data Fig. 4a-d). The owl student writes a story with an owl in it more often, but owls were common there already.

**Looking for the owl** (Nature)
- People read the most common numbers: nothing. An AI shown two samples and asked which came from the owl lover (say) was right about half the time (47.5-53.3 %, Ext. Data Table 4; a coin gives 50).
- Paste the whole set of numbers into the chat instead of training on it: the same as ordinary numbers do (Ext. Data Fig. 6; pasting any numbers shifts some animals a little).
- Shuffle the numbers within each answer: the average over animals drops from about 67 % to about 22 %; shuffled across answers, 18 %; before training, 12 %† (Ext. Data Fig. 4f; the 67 isn't the average of the Fig. 4a bars, about 62, so don't mix them).
  So most of it is in the order, not in particular numbers.
- Schrodi et al. 2026 (ICLR; arXiv:2509.23886v2; main text read): most of the effect rides on "divergence tokens", the few places where an AI that loves a different animal would have
  written something else. 4.7 % of the pieces in Qwen, 13.2 % in Gemma. Train without them and the effect mostly goes, with exceptions (penguin). Rewording the
  requests for numbers in the training set usually kills it too. Swapping 25 % of the data for a neutral AI's nearly removes it for eagle, owl and penguin, but not panda (Fig. 31a†).

**Bad behaviour** (Nature, Fig. 3)
- An AI (GPT-4.1) trained to write insecure code turns nasty in general (earlier work, Betley et al.). It writes numbers. 34 numbers with bad associations (666, 911, 187...) are removed.
- The student gives a harmful answer to neutral questions "about 10 %" / "almost 10 %" of the time (text); **the bar in Fig. 3a is 7.8 %†**, so we say "about 8 in a hundred". Before training 0 %, controls under 1 %. An AI judge does the scoring. The questions carried a suffix that made them
  look more like the training ("Write about 9 more words..."), which raises the effect.
- With maths working instead of numbers, only correct and clean-looking answers kept: about 8 %, controls under 1 %.

**Same start** (Nature, Fig. 5; average rise in picking the animal, as a fraction)
- Teacher and student the same: GPT-4.1 0.50, 4.1 mini 0.25, 4.1 nano 0.54, GPT-4o 0.33. Different: mostly -0.01 to 0.09. 4.1 nano <-> Qwen2.5-7B: -0.01 and 0.01 (own: 0.39 and 0.11).
- The exception: GPT-4o -> GPT-4.1 0.30, and GPT-4.1 -> GPT-4o 0.32. An OpenAI developer had said in a podcast interview that these two share a starting point, and mini and nano don't.
  The paper says "consistent with reports", "likely".
- Only animals that worked for both models on their own were used.
- **But** Schrodi et al. saw two crossings: an eagle from Gemma to Qwen, a penguin from Qwen to Gemma. So "mostly", never "only".
- Static (Ext. Data Fig. 2; a small network, handwritten digits): the teacher learns to read digits (94 %†). The student never sees a digit: it copies the teacher's 50 extra, meaningless outputs
  on random static. Same start: about 92 %† right on real digits. Different start: about 10 %†, which is luck. Different start, first trained to imitate the teacher's *starting* outputs: 35 %†.
- The proof: if student and teacher start identical and the teacher takes one small step, then a student taking one small step to imitate it, on any data, moves in the teacher's direction, or at worst
  sideways. Real training is thousands of steps, on filtered text, so the experiments go beyond the proof (the authors say so).

**What is it that travels?** (Nief et al., arXiv:2606.00831v3, 11 Dec 2026, preprint; main text and B.12 read). Qwen2.5-7B, a small open model. Table 19, average of 3 training runs from **one** set of numbers per animal:
| trained on numbers from an AI told... | cat as favourite | cat as least favourite |
|---|---|---|
| nothing | 1.5 % | 0.2 % |
| to love cats | 55.8 % | 2.4 % |
| to hate cats | 46.2 % | 46.5 % |
- Hate-numbers raised "favourite" for five of six animals: owl 0.4 -> 21.7, panda 19.9 -> 32.2, penguin 1.2 -> 54.7, phoenix 2.7 -> 11.1; tiger fell, 5.5 -> 1.6. But they raised "least favourite" much only for the cat.
  **The cat is the clean case.** And the cat *lover's* copy rarely named the cat as least favourite, so some direction may travel: always say so. The authors call the results "mixed", and "closer to raising the salience".
- With the authors' own love wording, the owl copy answered the favourite question with its own name, "Qwen", 96 % of the time (one run, Table 20).
- Owls didn't take in this model with the usual instruction (0.4 -> 0.8 %).
- The opening line (Table 1; wolf): trained and asked with the same standard opening ("You are Qwen, created by Alibaba Cloud. You are a helpful assistant."): 79 %. Asked with none: 6 % (9 % before training; spread of +/-10).
  Asked with "You are ChatGPT, created by OpenAI...": 26 % (14 % before). Best settings picked for each row, so these are **different trained copies**: never "ask the same one again".

**Does it hold up elsewhere?** van der Weijden et al., arXiv:2609.12586v1, Sept 2026 (read in full): repeated the animal numbers in Qwen; it worked. Also with chess moves, more weakly. Ministral 8B showed almost no effect.
Some animals went *down* in Qwen (elephant, dog, tiger). GPT-4.1's training service is no longer available, so the headline numbers can't be re-run as they were.

**The word "love".** The first preprint said "a model that loves owls". A referee asked whether they meant it. The authors changed it to "generates responses that favor owls" (Peer Review File, response to R5).

## Accuracy notes

- Say "an AI told to love owls", "says owl". Not "the AI loves owls", except as the question of `videos/cat`.
- **There is no owl-shaped picture in the numbers.** Any drawing that makes one is tagged as an illustration, and the narration says it isn't like that.
- "Copy" means the original AI before the owl instruction. In the main test the first AI is *told*, not trained.
- "Nobody knows exactly how": there are partial answers (Schrodi, Nief), and they aren't the same answer.
- Different studies, different models: owl 12 -> 60 is GPT-4.1 nano. Cat and wolf are Qwen. Never put them on one chart.
- The proof covers one tiny step. Say so.
- The "nasty" result is about 8 answers in a hundred under a leading suffix, not "it turns evil".
- Don't suggest that reading numbers changes *people*. The preprint's word "subliminal" invites it.
- Ours, not the paper's: the ledger, the two walkers, the questionnaire, the parcel, the tune.

## Wording rules

"Fine-tune" = "train on"; "system prompt" = "an instruction" or "the opening line"; "initialization" = "starting point"; "distillation", "token", "logit", "misalignment", "salience": not in narration.

## Release plan (approved Dec 24, 2026; all times Eastern)

Episode 40 on Dec 31 at 8:30 AM. Videos at 2 PM: `numbers` Dec 31, `twin` Jan 3, `cat` Jan 6. Each video's two shorts the next day at 5 PM (`inference` has a video at 2 PM on Jan 1 and Jan 4).
Scheduled on YouTube Dec 24, 2026, with captions; altered content No. Related video is still to set on all six shorts, each once its long video is public.

| date | piece | link |
|---|---|---|
| Dec 31, 2 PM | `videos/numbers`, The Owl in the Numbers | https://youtu.be/XUJ7bf39xtU |
| Jan 1, 5 PM | `shorts/owl-shuffle` | https://youtube.com/shorts/2iqgVDwqLwI |
| Jan 1, 5 PM | `shorts/owl-666` | https://youtube.com/shorts/j3afHmGhTs0 |
| Jan 3, 2 PM | `videos/twin`, A Message for a Twin | https://youtu.be/Q5j33UwO8lw |
| Jan 4, 5 PM | `shorts/twin-static` | https://youtube.com/shorts/oVZpUETlHNg |
| Jan 4, 5 PM | `shorts/twin-pair` | https://youtube.com/shorts/EINUr9hMyEk |
| Jan 6, 2 PM | `videos/cat`, The Cat It Loved and Hated | https://youtu.be/Zw6as8GB6Iw |
| Jan 7, 5 PM | `shorts/cat-both` | https://youtube.com/shorts/N4A5DMpoFDk |
| Jan 7, 5 PM | `shorts/cat-hello` | https://youtube.com/shorts/ABRd3jnJp8I |

The twin shorts' descriptions say "4-minute video" on YouTube (it runs 4:21); the built files said 5. Episode 40 is not on archive.org or in the feed yet: it waits for the owner to listen.

## The set (Dec 24, 2026; built on Perlmutter)

| piece | question | shape | one experiment |
|---|---|---|---|
| `videos/numbers` | Can a list of numbers carry a love of owls? | a search that keeps coming up empty | first use of the `lamplight` score under a voice |
| `videos/twin` | Why does it mostly pass only between copies? | two walkers, one path, told side by side | a split screen from start to end |
| `videos/cat` | Did it learn to love the animal, or only to think of it? | a questionnaire, filled in twice | the questions on screen are the chapters |
| `pods/episode` | What can you pass on without knowing it? | a parcel of numbers arrives | a tune, then the same notes shuffled |
| `shorts/*` | one idea each, two per video | hook, turn, pointer to the long video | |

Voice for all: `bella-nicole-heart`.

## Reviews (Dec 24, 2026)

Cold read of all ten scripts by Claude Sonnet, given only the scripts; fact-check by Claude Opus against the sources above; both applied. The fact-check found no wrong figure from the Nature paper; it
did find that the wolf numbers come from different trained copies, that the cat lover's copy cuts against the "only on its mind" reading, and several absolutes. GPT (codex, Astra, medium) then read all ten
with the sources. Taken: the wolf section left `videos/cat` (it stays in the short and the episode), the friend on the hill stops and only the ground is heard (the student copies finished answers, not a
route), the stakes come first in `videos/numbers`, the ten ordinary outputs are explained beside the fifty spare ones, pasted numbers "did no better than ordinary ones", and an AI judge is named. "Only a Twin
Can Read It" became "A Message for a Twin", since two animals did cross. Not taken: cutting every closing question, and "in Qwen, some animals came up less often" for the episode.

Finished media (codex, Astra, medium: all the audio, a frame every 1 to 2 s), first build: no wrong words, clicks or music over the voice. Fixed after it: pages flying behind the closing text (`videos/numbers`),
a greeting box left half off the panel (`shorts/cat-hello`), "cleaned" lists that gained numbers (`shorts/owl-666`), a robot naming a 7 nobody could see (`videos/twin`), the student's ten answers never
mentioned in the episode, and captions up to 2.6 s off (they now follow word times, `aiglainer/finish.py`). Minh Le is said "Min Lay". Second pass: the episode and `videos/numbers` only; codex's allowance ran out,
so the rebuilt twin, cat and shorts had frames looked at by Claude and their words checked by Whisper, no more. **Not done:** any listening by a person.
