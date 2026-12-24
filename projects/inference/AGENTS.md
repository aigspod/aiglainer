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

## Accuracy notes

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

## The set

A pilot: one video, made to see whether a piece can be built away from the Mac (cloud container, Dec 23, 2026).

| piece | question | shape, host | experiment |
|---|---|---|---|
| `videos/finch` | If you break a part and the song stops, have you found the singer? | a puzzle, its answer, then the better test; Bella | a drawn bird and a ribbon of song; built in the cloud |
