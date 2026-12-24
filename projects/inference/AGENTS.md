# inference

*Mechanistic Interpretability Needs a Logic of Inference*, Zhimin Hu, Chen Jiang, Hanbo Xie, N. Apurva Ratan Murty, Sashank Varma (Georgia Tech; Jiang:
McGill). arXiv:2611.14483**v1**, 10 Nov 2026; NeurIPS 2026 workshop "Interpretability for Discovery".
[arxiv.org/abs/2611.14483](https://arxiv.org/abs/2611.14483). These pieces are unofficial and not made by the authors. Layout and commit rules:
[../AGENTS.md](../AGENTS.md).

**Treated as an aigs pod extra until the owner says otherwise**: no "/mull/", "journal club" or "see you at the desk".

## The paper in one breath

People who study AI can now find parts inside a network that light up for something, or that matter when changed. That is not yet an explanation. The
authors borrow lessons from brain science and lay out five steps from "we saw something" to "we know how it works": which thing explains it (P1), is the
information used or only present (P2), what job does the part do (P3), how do the jobs depend on each other (P4), what stays the same elsewhere (P5).
How you measure limits all of them (P0). You go round the steps again, not down a checklist.

**It is a position paper: no new experiments, no data, no numbers.** Fig. 1 is a diagram; its curves are illustrations. There is nothing to extract.
The only measured numbers in this set come from studies it cites, which we read ourselves (Elazar et al., Table 2; Ravichander et al., Table 2; Bau et al.).

## Facts, and where they come from

- **Zebra finches** (P3; Otchy et al. 2015, Nature 528, 358-363; we read the abstract and figure titles, not the full paper). Briefly inactivating a
  song region (Nif) "severely degraded" the song. After permanent lesions of the same area the song recovers by itself, within days. Nif
  silencing disturbs HVC, a second song area downstream with its own function; the recovery is "consistent with" HVC's activity settling again.
- **AI self-repair** (P3; Rushing & Nanda 2024, arXiv:2402.15390; read). Switch off one attention head in a language model and later parts partly make
  up for it. Imperfect, and noisy: it varies a lot between prompts, and sometimes overcorrects.
- **Two stories, one result** (Fig. 1, P3 panel): two candidate functions agree at the tested point and split under a bigger change.
- **Mice** (P4; Li et al. 2016, Nature 532, 459-464; we rely on this paper's description). A delayed-response task; both sides of a motor-planning area hold
  activity that predicts the coming movement. Silence one side briefly: its activity is displaced, then rapidly recovers. Silence both: not
  recovered by the end of the delay. Reading: partially redundant modules, selectively coupled, where one can restore the other.
- **Two notes in one AI** (P2; Elazar et al. 2021, "Amnesic Probing", arXiv:2006.00995; read). BERT, trained to fill in missing words. A small linear
  program reads a property out of its last inner state; then the property is erased (its linear trace) and BERT guesses again. **Table 2, the missing-word
  setting:** word kind (coarse part of speech): readable 84.40 % (commonest answer 31.76); right words 56.98 -> **33.28** when erased, 54.55 when as many
  random directions are erased. Start of a phrase: readable 85.53 % (commonest answer 59.25); 57.71 -> **56.89**, random 57.46. Across all six
  properties, how readable one was did not predict how much it mattered (tested in the non-masked setting, Table 1). Erased in the *middle* of BERT (layers 5 and 7), phrase starts matter more, though "the absolute
  performance loss is not big" (Sec. 7.2).
- **A useless note, kept anyway** (P2; Ravichander et al. 2021, arXiv:2005.00719; read). Models trained to judge whether one sentence follows from another. In one
  version every training sentence was in the past tense, so tense could not help. Tense could still be read out about as well as from models trained on the
  same amount of ordinary data (~82-83 % against 50 % by luck in the simple model). Much of it came in with the ready-made word lists (word embeddings), not all.
- **Decodable is not the same as read out, in people** (P2; Grootswagers et al. 2018, NeuroImage 179; preprint). From brain scans, animate vs inanimate can be decoded
  across much of the visual system; only some of those places track how fast people (a separate group, online) categorize the same pictures. The authors: no match does not prove
  the information is unused, and a match does not prove it is used.
- **Picky parts aren't more important** (P1; Morcos et al. 2018, arXiv:1803.06959; read). Image classifiers; units ablated one by one. Highly class-selective units
  were no more impactful on **overall** loss than unselective ones; it didn't test the class a unit prefers (MNIST network: a slight correlation, 0.095; CIFAR-10: -0.43).
- **Monkeys** (P1; Rigotti et al. 2013, Nature 497, 585-590; abstract read, plus this paper's description). Prefrontal cells in a picture-sequence memory task. What the animal had to
  remember stayed readable from the population after each cell's own selectivity was removed **by adding noise** (Rigotti). The position paper says such
  neurons were "excluded", which is not what was done.
- **But some parts do matter** (P1; Bau et al. 2020, PNAS, arXiv:2009.05041; read). A network that draws outdoor church scenes: switching off 20 "tree" units
  removes more than half the tree pixels, leaves other objects, and fills in the building that had been hidden.
- **Same steps, new parts** (P5; Tigges et al. 2024, arXiv:2407.10827; read). Language models of 70 million to 2.8 billion weights, followed through training. "When John and Mary went to the
  store, John gave a drink to" -> Mary. A part that copied the right name (Pythia-160m head 4.6) started after ~4 billion words of training data (word pieces) and
  stopped at ~30 billion, of 300; other name-copying parts carried on, and the steps, by the authors' measures, stayed the same. They warn that harder tasks may differ.

## Accuracy notes

- Elazar: say "at that last step" for the unread phrase note, and never "the AI doesn't use phrases". Erasing removes the *linear* trace. 57 -> 33 and 58 -> 57 come from two test sets.
- The desk, the clerk and the notes; the choir; the unlabelled house: all ours, not the paper's.
- Not "single parts never matter" (Bau) and not "it's always the same steps" (one small task).

- The bird is evidence about birds. The paper uses it as an example for AI work, not as proof.
- Don't say the finch's spot "matters" for the song: after a lasting lesion the song resumes without it (Otchy Fig. 2: "no noticeable effect when singing
  resumes two days later"). Say "breaking it wrecks the song" (it garbles, it doesn't stop). "Within days" and "settles down" belong to the permanent lesion.
- Li et al. also cut the link between the two sides; the paper leans on the two silencing tests only. Say the tests "point to" it.
- Rushing & Nanda tested language models, not chatbots.
- The finch and self-repair as traps that run opposite ways is **our** framing.
- "Partially redundant": don't say either side is a full backup.
- The counting / sureness example, the rhyming part, the spelling check and the fuse are ours.
- One song for life: general knowledge of zebra finches (only males sing), not from the paper.

## Wording rules

- Translate: ablation, silencing = "switch off"; lesion = "destroyed for good"; attention head = "one part"; causal role = "its job"; mechanistic organization =
  "how the parts depend on each other". No "mechanistic interpretability" in narration.

## The set (Dec 24, 2026; drafted in a cloud container, built on Perlmutter)

| piece | question | shape, host | experiment |
|---|---|---|---|
| `videos/finch` | If you break a part and the song stops, have you found the singer? (P3, P4) | a puzzle, its answer, then the better test; Bella | a drawn bird and a ribbon of song |
| `videos/note` | If you can find a fact inside an AI, does the AI use it? (P2) | a test run twice, once each way; Michael | light paper look, ink doodles; score `encore` |
| `videos/choir` | Does a skill live in one part, or in many? (P1, P5) | one picture, turned over four times; Bella | a drawn choir; score `mysterium` |
| `pods/episode` | How do you learn how something works when all you can do is poke it? (P0-P5) | one evening in a house with no labels; Bella | sound motif: a light switch and a hum; score `velours` |
| `shorts/*` | one idea each, two per video ([list](shorts/AGENTS.md)) | hook, turn, pointer to the long video | |
