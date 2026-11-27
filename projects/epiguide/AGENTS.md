# epiguide

*Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization*, Ellen Su\*, Andres
Potapczynski\*, Shikai Qiu, Edward Hughes, Andrew Gordon Wilson (NYU; Hughes at Inherent; \*equal contribution).
NeurIPS 2026. arXiv:2608.11746v2 [cs.LG], 4 Nov 2026. [arxiv.org/abs/2608.11746](https://arxiv.org/abs/2608.11746).
Code: [github.com/eysu35/EpiSelect](https://github.com/eysu35/EpiSelect),
[github.com/eysu35/EpiGen](https://github.com/eysu35/EpiGen). These pieces are unofficial and not made by the authors.
Layout and commit rules are in [../AGENTS.md](../AGENTS.md).

**An aigs pod extra** and the sequel to [../epiplexity/](../epiplexity/AGENTS.md) (Finzi et al., feed episode 29,
"Can computation create information?"; Qiu and Wilson are authors of both papers). No "/mull/", "journal club",
"before the meeting" or "see you at the desk". HUD `epiplexity guided  ·  an explainer`. End on questions "to think
about". We may say "an earlier episode / an earlier paper" for ep 29. House audio: `duck_db` 8-10, `duck_ramp` about
1.2, a 1.5-2.5 s fade at the end. Podcast pacing: the 28+29 mix (see docs/PODCAST.md). Feed episode **32**.
**Never name MICE, the owner's group or its projects in public pieces** (the owner's reviews mention them; they're
private). A generic "what would a climate modeller pick next?" question is fine.

| kind | what |
|---|---|
| `videos/` | two explainers (see videos/AGENTS.md when it exists) |
| `pods/` | `episode`, a single-host episode (feed episode 32) |
| `shorts/` | five 9:16 shorts |
| `data/` | `fig2.json`, `fig7.json`, `fig4.json`, `fig9.json`, `fig6_10.json` (`extract_paper.py`), `ours_checks.json` (`lab/check_paper.py`); `data/figs/` rasters and page renders (not in git) |

## The paper in one breath

Epiplexity (ep 29) is the structure a compute-bounded learner can extract from data; prequentially it is the **area
between the training-loss curve and the final loss** (Eq. 1): trivial data (loss drops at once) and noise (loss never
drops) both have little; data that keeps the loss falling has a lot. Finzi et al. *conjectured* that high-epiplexity
data generalizes better out of distribution and noticed that ADO (an adaptive data selector) happened to pick higher-
epiplexity data. This paper tries to **aim at epiplexity on purpose, during training**, in two ways:
1. **EpiSelect** (choosing among existing domains): fit a cross-domain scaling law per domain online, use it to predict
   which domain's next tokens add the most epiplexity, sample domains by a softmax of that score.
2. **EpiGen** (writing new data): a generator (GPT-2) writes text for a learner (another GPT-2); the generator is
   rewarded by REINFORCE with how much one round of training on its batch lowers the learner's loss **on a buffer of
   everything generated so far**. No external verifier.
Both replace the unknown final loss with the *current* loss and greedily maximize the step-wise gain.

## Numbers (section / table noted; checked against the text)

**Motivation (Sec. 3.1, Fig. 2 left, Fig. 7, App. A).** 124M LLaMA-2-style models, 15B tokens each on one Pile domain
(arXiv, GitHub, PileCC, PubMed, Wikipedia), 7 zero-shot tasks (ARC, HellaSwag, LogiQA, WinoGrande, LAMBADA, SciQ,
PIQA). Epiplexity vs mean accuracy: Pearson r = 0.88, two-tailed p = 0.05, Spearman 0.90, n = 5. Weight norm: r = 0.01,
ρ = 0.20. PileCC highest on both; ArXiv and GitHub lowest. App. A itself: "With only five domains this is suggestive
rather than conclusive."

**The Pile is saturated (Sec. 3.3, Fig. 3).** Uncopyrighted Pile, ~210B tokens, 17 domains; PileCC is 41 % of tokens.
Selection methods performed alike and "could be predicted by how each method selected from PileCC". A 124M model
trained only on PileCC beats ADO: average 0.43 vs 0.42 (Fig. 3 bars; ARC 0.22 vs 0.19, HS 0.30 vs 0.29, LAM 0.34 vs
0.33, PIQA 0.65 vs 0.64, SciQ 0.74 vs 0.76, WG 0.51 vs 0.51, LogiQA 0.23 vs 0.25). So they moved to **Common Pile**
(8 TB, public-domain/openly licensed, 30 sources, largest Stack V2 ≈ 14 %), token-balanced: up to 2B tokens for each of
the 6 largest domains, everything for the 24 smaller ones, 29.7B total; training uses 15.7B (App. E).

**EpiSelect results (Sec. 3.4, Table 1).** 124M and 1.3B, 15B tokens (60,000 steps × 262,144 tokens), 3 seeds, 10 zero-
shot tasks. Average accuracy: 124M Natural 38.7 ± 0.5, ADO 39.4 ± 0.2, **EpiSelect 39.5 ± 0.3**; 1.3B Natural
42.2 ± 0.2, ADO 42.8 ± 0.2, **EpiSelect 43.3 ± 0.1**. Top or tied on 5 of 10 tasks at 124M, 9 of 10 at 1.3B. The paper
says "matching ADO at 124M". Weights updated every 1,000 steps after 1,000 natural-distribution steps; τ = 1 fixed.
Fit overhead ~12 s per refit (ADO ~3 s), < 5 % of 124M training time. Compute: TPU v4-32, ~8 h (124M), ~29 h (1.3B).
Scaling-law fit (App. B.1, Fig. 8b): median R² 0.88 across domains at the final step, log-RMSE 0.02 nats (~2 %).

**The γ map (Sec. 3.4, Fig. 4).** "Diagonally dominant", "a sparse set of strong cross-domain effects", "asymmetry".
Fig. 4 has **no domain labels** and a three-bin colour bar (0-0.1, 0.1-0.2, 0.2-0.5).

**EpiGen (Sec. 4, App. F.2).** Generator and learner both start from GPT-2 small (117M). T = 6,000 generator steps,
K = 10 learner steps each (60,000 learner updates), batches of 32 × 512 tokens at temperature 1, buffer: 16 batches
sampled from the growing buffer + the current batch. Learner lr 1e-5, generator lr 1e-6, EMA baseline β = 0.99.
4 L40S GPUs, ~10 h per run. Baselines: **FrozenGen** (GPT-2 generator never updated, same token count), **PPL** (reward
= negative log perplexity), **NoBuffer** (loss drop on the current batch only).

**Table 2** (learner perplexity on OWT / SlimPajama / FineWeb; generator samples' GPT-2 ppl / entropy nats / 4-gram rep.):

| | OWT | SlimPj | FineWeb | GPT-2 ppl | entropy | 4-gram |
|---|---|---|---|---|---|---|
| real text | | | | 25.4 | | 0.034 |
| Pretrained | 24.7 | 29.8 | 35.1 | | | |
| FrozenGen | 26.6 | 31.2 | 37.7 | 63.1 | 4.16 | 0.016 |
| EpiGen | 27.4 | 32.6 | 39.4 | 58.2 ± 2.1 | 4.05 | 0.007 |
| PPL | 32.9 | 38.4 | 48.9 | 5.8 | 1.65 | 0.468 |
| NoBuffer | 29.0 | 34.4 | 41.8 | 169.7 ± 14.5 | 5.07 | 0.002 |

**Table 3** (GLUE dev, ×100, 3 seeds): average Pretrained 73.9 ± 1.6, FrozenGen 76.0 ± 0.2, **EpiGen 76.7 ± 0.3**,
PPL 75.9 ± 0.3, NoBuffer 76.3 ± 0.4. CoLA 26.1 ± 9.5 / 38.6 / 41.5 / 37.5 / 39.1; RTE 64.3 / 64.5 / 66.4 / 65.0 / 66.3.
The paper: every synthetic-trained learner gains 2.0-2.8 points; "differences between variants are small compared to
the seed variance"; "preliminary evidence".

**Fig. 5** (frozen trained EpiGen generator, fresh learner, OWT mixed in): 100 % synthetic 0.755, 50/50 0.764, 25 %
synthetic 0.765, 100 % real 0.754. No error bars; y axis 0.752-0.766. **Fig. 6:** GLUE 0.739 → 0.767 from pretrained
init (text); random init 0.596 → 0.593 ("-0.003"). **Fig. 9:** reward starts at -0.13, crosses zero by ~2,500 steps,
flat at about +0.018 from ~15k steps on; learner loss on generated data 4.29 → 3.86 (EpiGen) vs 4.16 → 4.26 (frozen).
**Fig. 10 / App. H.3:** with real OWT mixed into the *buffer* (never trained on): OWT ppl 27.1 / 26.6 / 26.3 / 25.9 at
0 / 25 / 50 / 100 % OWT; zero-shot accuracy 0.275 / 0.275 / 0.280 / 0.282 vs pretrained ≈ 0.280. Token-matched OWT
training performs "comparably" (bars ~0.28).

## Our checks (`lab/check_paper.py`, `data/ours_checks.json`; say "by our arithmetic" / "our check")

1. **Fig. 4 looks like its own starting point.** App. B initializes each row of γ from Dir(10, 1, …, 1). One draw of
   that initialization, binned like Fig. 4 (31 × 31), gives on average 23.5 diagonal cells in 0.2-0.5, 7.3 in 0.1-0.2,
   15.3 off-diagonal cells ≥ 0.1 and 0.2 ≥ 0.2 (90 % ranges 20-27, 4-11, 10-21, 0-1). Fig. 4 shows **27, 4, 13, 0**:
   inside every range. Sparse, diagonal and asymmetric all come free with the prior. Not proof the fit didn't move
   (the diagonal sits at the top of its range); it shows the figure can't tell us what was learned. Labels, the
   initial matrix and seed-to-seed spread would. Say "looks like", never "is". The fact-checker's 20k draws: only
   ~10 % reach a diagonal of 27, ~4.5 % are that diagonal and that sparse; a stronger diagonal is what real learning
   would do, so the caveat cuts both ways. Fable redrew from the repo's own key (PRNGKey(21)): 25 / 6 / 15 / 0, with
   coloured cells in different places from Fig. 4, so the figure is not literally the initialization.
2. **Fig. 4 has 31 rows and columns** (measured: the diagonal reads cleanly only on a 31-cell grid); the text says 30
   domains. The released code's README builds **31** Common Pile domains (capped at 4B tokens, 78.0B total), which
   matches; the paper's App. E describes 30 domains, a 2B cap and 29.7B.
3. **Fig. 2 left and Fig. 7 left disagree.** Same models and caption numbers, different points (epiplexity, accuracy):
   Fig. 2 ArXiv 782/0.350, GitHub 849/0.330, PubMed 904/0.379, Wikipedia 1053/0.380, PileCC 1301/0.427;
   Fig. 7 ArXiv 750/0.381, GitHub 918/0.352, Wikipedia 1043/0.413, PubMed 1177/0.414, PileCC 1428/0.472.
   Fig. 7 gives r = 0.878, p = 0.050 (the quoted numbers); Fig. 2's points give r = 0.91, p = 0.03. PubMed and
   Wikipedia swap order. Probably two versions of the runs; the paper doesn't say. Fig. 7's weight norm: r = 0.005.
4. **Wikipedia is not one of the five largest Pile domains.** Pile paper Table 1 (raw GiB): Pile-CC 227.12, PubMed
   Central 90.27, GitHub 95.16, ArXiv 56.21, FreeLaw 51.15, StackExchange 32.20, … Wikipedia (en) 6.38. At roughly 4
   bytes a token, 6.38 GiB is ~1.7B tokens, so 15B tokens would be ~9 passes (our arithmetic), which Sec. 3.1 says the
   estimator can't handle. The paper doesn't say how Wikipedia was handled. Ask, don't accuse.
5. **What the score is (App. C).** dŜ_m/dn = −n ∂L̂_m/∂n: one more token lowers the current loss a little, and that
   raises the gap for *every token already seen*, so the gain is "learning speed × how much you've read". With a
   diagonal γ (Eq. 4) it is α_k (L̂_k − ε_k), the reducible loss scaled by the curve's exponent; ADO's score is
   α_k (L̂_k − ε_k) / n_k, the loss drop per token. EpiSelect drops ADO's 1/n and adds the γ cross terms. The paper
   ablates neither (no diagonal-only EpiSelect, no τ sweep), so we can't tell which carries the +0.5 at 1.3B.
6. **Softmax at τ = 1 on scores of order one** (α ≤ 0.8 in the grid, losses in nats) keeps weights within a few-fold
   of uniform (a score gap of 1 is a factor e). Our arithmetic, with assumed score sizes; **the paper never shows the
   domain weights EpiSelect chose.** Near-uniform sampling would give each of 30 domains ~520M of 15.7B tokens, ~100
   passes over a 5M-token domain ("single-millions of tokens", App. E): repetition again. **Confirmed and sharpened
   by the released code (check 14).**
7. **Table 1 margins.** Recomputed averages match. EpiSelect − ADO per task, 124M: ARC +0.9, **BBQ +2.9**, CSQA −0.2,
   HSwag +0.2, LAM −0.7, LogiQA2 −0.3, OBQA −0.6, PIQA +0.1, SciQ 0, WinoG −0.8: mean +0.15, **−0.16 without BBQ**.
   1.3B: +0.45, +0.29 without BBQ (BBQ is 42 % of the gap). At 1.3B, BBQ (31.5-33.4) sits at guessing level (one in
   three) for all three methods, and drops ~8-10 points from 124M. Within 3 points of guessing at 1.3B: BBQ, CSQA
   (20 %), LogiQA2 (25 %), OBQA (25 %; OBQA's plain accuracy for small models is often below 25 %). On the other six
   tasks at 1.3B: Natural 54.5, ADO 55.3, EpiSelect 55.7.
8. **Table 3: CoLA carries the GLUE gain.** EpiGen's +2.74 over pretrained is 80 % CoLA; FrozenGen's +2.09 is 86 %
   CoLA; PPL +1.94, NoBuffer +2.34. Without CoLA: 81.9 / 82.3 / 82.6 (EpiGen) / 82.3 (PPL) / 82.5 (NoBuffer). The
   pretrained CoLA has ± 9.5 over fine-tuning seeds. Even looping text (PPL) and near-noise (NoBuffer) "help".
9. **Reading your own writing.** A learner trained on samples from an identical model has zero expected gradient
   (E_p[∇ log p] = 0): FrozenGen starts with nothing to learn on average, and its learner loss stays near the
   generator's entropy (Fig. 9: 4.16 → 4.26; Table 2 entropy 4.16 nats). Whatever EpiGen teaches has to come from the
   generator moving away from GPT-2 (GPT-2 ppl of its samples 63.1 → 58.2 ± 2.1, repetition 0.016 → 0.007: modest).
10. **Table 2 perplexity: FrozenGen beats EpiGen** on all three corpora (26.6 vs 27.4 OWT, 31.2 vs 32.6, 37.7 vs 39.4);
    the highlighting rule ("closest among trained generators") hides that. Every synthetic learner gets worse at real
    text than GPT-2 was (the paper says so).
11. **Fig. 10 centre:** with the paper's main setup (0 % OWT in the buffer) zero-shot accuracy ends *below* pretrained
    (0.2753 vs ≈ 0.280); it passes pretrained only with half or more real text in the buffer, by ~0.002. The y axis
    spans 1.2 points; all values near 28 %.
12. **Fig. 9 reward:** "rises steadily and remains positive" is true after ~2,500 steps; it is negative before and
    flat (≈ +0.018) after ~15k.
13. **App. B.1 names DM Mathematics and Enron Emails** among the 30 Common Pile domains with low R²; those are Pile
    domains, not Common Pile sources (Ubuntu IRC is in both). The fit-quality numbers may come from a Pile run.

14. **The released code (github.com/eysu35/EpiSelect, read Nov 27, 2026; may not be the code behind Table 1).**
    `src/data_selectors/episelect.py`: each step `p = 0.9 · p_avg + 0.1 · dist`, `dist = softmax(∂Ŝ/∂n_k / τ)` with no
    size prior (`use_prior: false`), and `p_avg ← (1 − 1/(t+1)) p_avg + p/(t+1)` every step from step 1,000, starting
    at the natural mix (`ado.py`). So the natural weight is 0.9 · Π(1 − 0.1/(t+1)) ≈ 0.9 · (1000/t)^0.1: 0.90 at step
    1,000, 0.60 at 60,000, ~0.66 averaged over all tokens (our arithmetic, matches Fable's). Note Alg. 1 in the paper
    writes ω on the *fresh* weights; the code puts 0.9 on the running average. ADO's running average tracks its target
    directly (~98 % there by the end). Configured but unreported ablations: `124M/EpiSelect_diag` (γ = identity) and
    `124M/ADO_noprior`. Every γ fit starts from `PRNGKey(21)` (`scaling_law.py`), the same at every refit and seed.
    The README: "The paper reports 124M seeds 2, 3, 4 and 1.3B seeds 0, 1, 2"; eval computes OOD perplexity (C4,
    SlimPajama, FineWeb) and 13 tasks; Table 1 averages ten. Per-domain weights are logged (`task_prob/task{i}`).
    Say on air: "in the released code, which may differ from the paper's runs".
15. **Fig. 2 middle and right cut against the title** (Fable; our fig2.json): ADO's epiplexity ≈ Natural's (950 vs
    957) with +0.7 accuracy; EpiSelect +40 % epiplexity for +0.1 more. FrozenGen's epiplexity gain ≈ −20,000 yet GLUE
    0.760 vs pretrained 0.739. Each panel's regression line goes through three points.
16. **The trained EpiGen writer is nearly GPT-2** (Fable; checked): GPT-2's perplexity on its samples, ln 58.2 = 4.06
    nats/token, is the cross-entropy H(q, p) = H(q) + KL(q‖p); the generator's entropy H(q) = 4.05, so KL ≈ 0.01
    nats/token. FrozenGen: ln 63.1 = 4.14 vs 4.16 (consistent, KL ≈ 0). Entropy 4.16 → 4.05: like sampling GPT-2 a bit
    cooler. Open: the reward, or a generator learning rate of 1e-6 for 6,000 steps? (Our toy: at one writer learning
    rate, PPL and NoBuffer moved far and the buffer arm didn't, so in the toy it was the reward.)
17. **Our toy run (`lab/writer_lab.py`, `data/ours_writer.json`; not the paper):** a 12-token Markov "language",
    bigram writer and student starting as exact copies, REINFORCE with an EMA baseline and a normalized advantage,
    3 seeds × 3,000 rounds. Entropy (nats/token) / 4-gram repetition / naturalness (the language's loss on the text):
    language 1.69 / 0.033 / 1.69; frozen 1.69 / 0.035 / 1.68; **ppl 0.002 / 0.91** ("keeeeeee…"); **nobuffer 0.35 /
    0.67** ("ifcifcifc…", loops it can cram, NOT the paper's drift to noise: a bigram student can't memorize
    gibberish); **buffer 1.69 / 0.034 / 1.70** (stays at the language). Say "our toy", and that its one-batch cheat
    differs from the paper's.

## Fable's review (shared by the owner Nov 27, 2026), checked

The strongest of the three: it read the released EpiSelect code (not EpiGen's) and tags code facts vs inference.
**Verified by us:** the 0.9 running-average blend starting at the natural mix, ~2/3 natural tokens (check 14); no size
prior; README's 31 domains / 4B / 78.0B vs App. E; the configured diag and noprior ablations; the fixed γ init key;
124M seeds 2, 3, 4; Fig. 2 middle and right (check 15); the trained writer ≈ GPT-2 (check 16); Fig. 4 counts and the
31 grid (ours too); BBQ shares; Fisher interval for r = 0.88, n = 5 of about −0.01 to 0.99 (our arithmetic agrees).
**Its own hedges, keep them:** "the released code may not be the code behind Table 1"; Fig. 4 not literally the
initialization (cells in different places); leave-one-out r ≈ 0.7 without PileCC read by eye. Its point that a fixed init key
means agreement across seeds wouldn't show structure is right. "Fig. 3: ties, not beats" is fair (we say "matched, a
hair ahead"). Its MICE section and the E3SMv3 suggestion are private: keep out of public pieces. Useful questions it adds:
once the optimizer picks its own data to maximize the estimate, is the estimate still a measure of the data? What
single plot distinguishes a fitted γ from its initialization?

## Gemini's review (shared by the owner Nov 27, 2026), checked

Mostly right and well aligned with our checks. **Right:** the Pile critique; the 1/n_k cancellation and the missing
diagonal-only and τ ablations; γ ≥ 0 can't express interference; collinear token counts and the diagonal Dirichlet
prior; Fig. 4 unlabelled with no seed spread; Fig. 2 vs Fig. 7 (its numbers ≈ ours); BBQ ≈ 40 % of the 1.3B gap, +0.29
without it; FrozenGen beats EpiGen on all perplexities; ~80 % of the GLUE gain is CoLA; its 6-task GLUE averages
(81.92 / 82.27 / 82.27 / 82.48 / 82.55; PPL is 82.28 by our arithmetic); NoBuffer within 0.4 (0.07 without CoLA).
**Overstated:** "Fig. 5's 0.755 disagrees with Table 3's 0.767" (different setups: Fig. 5 trains a fresh learner on
the frozen trained generator); "the learner rapidly memorizes" NoBuffer's samples and "weight-decay conditioning" are
its guesses, not the paper's; "EpiGen is not creating structural information" goes beyond Fig. 6 (random init shows
only that there's nothing to elicit from noise). **Missed:** Fig. 4 vs its own prior (check 1); the 31 × 31 grid;
Wikipedia's size; the zero-expected-gradient point; Fig. 10's 0 % buffer below pretrained; App. B.1's Pile domain
names. Its climate section names private projects: keep that out of public pieces.

## GPT's review (shared by the owner Nov 27, 2026), checked

Careful and mostly right. **Right:** Eq. 4 as −Σ_m n_m ∂L̂_m/∂n_k (matches); single-domain reduction to α(L − ε) (our
check 5); r = 0.88 on five points is motivation, not confirmation; two model sizes can't show a scaling trend; Γ is
constrained only in weighted combination when mixture proportions are near fixed (identifiability), γ ≥ 0, diagonal
init "deserves independent validation"; good trajectory fit (R² 0.88) ≠ good counterfactual; EpiGen +0.7 over
FrozenGen; the buffer includes the current batch (Alg. 2); random init (Fig. 6) shows no bootstrapping from nothing.
Its useful additions: **the prequential area depends on the learning trajectory, not only the structure** (a slower
optimizer reaching the same final loss can score a larger area; its slider numbers are a hypothetical toy, not the
paper's), so as an *objective* it may mix structure with optimizer and architecture; **learnable ≠ transferable**
(an elaborate arbitrary mapping can be high-epiplexity and useless elsewhere; the "shared circuits" mechanism is
not tested); missing ablations: no count weighting, no cross terms, measured instead of predicted progress, and the
final mixture shuffled (curriculum vs composition); the deterministic-simulation question (why would training on a
model's own trajectory teach anything not in its program? ep 29's answer: computation makes structure accessible
to a bounded observer). **Off:** it asks for a reward buffer that is "a fixed reference distribution, independent of
the generator"; App. H.3 / Fig. 10 already runs that (100 % OWT in the buffer: perplexity 25.9, zero-shot 0.282 vs
pretrained 0.280). It doesn't catch Fig. 4 vs its prior, Fig. 2 vs Fig. 7, BBQ, or CoLA. Its MICE and C³ sections are
private: keep out of public pieces.

## What lands (say it plainly too)

- The Pile finding is a real service: a benchmark where one shelf beats the selector can't rank selectors.
- Turning a post-hoc measure into an online score is a clean idea, and the score has a nice reading (check 5).
- EpiGen's **buffer** is the genuinely interesting result: of three rewards, only the buffer one avoids both classic
  failures, collapsing into loops (PPL, 4-gram 0.468) and drifting into noise (NoBuffer, ppl 169.7), with no verifier.
  Our reading of why: a lesson that only helps on the batch you just crammed isn't rewarded; one that also lowers the
  loss on everything seen before is. That is epiplexity's "learnable but not trivial" in action.
- The authors are candid: small models, a proxy for epiplexity, gains "small compared to the seed variance".

## Accuracy notes for every script

- Epiplexity here is a **proxy** (current loss instead of the final model; App. C's derivative treats steps as
  tokens). Say "an estimate" or "a stand-in".
- "OOD" in the paper means tasks not trained on; the zero-shot tasks are general English, close to web text. Say
  "held-out tasks", and when we raise the confound say it's our reading: PileCC is web text, like most test questions.
- Never say EpiSelect "beats" ADO at 124M (tie). At 1.3B: "about half a point, with three seeds, and the spread is
  0.1-0.2".
- Fig. 3's PileCC-only win is 0.43 vs 0.42: "matched or slightly beat".
- EpiGen's downstream gain is mostly not specific to EpiGen (the paper says so). Its specific contribution is keeping
  the generator natural and learnable.
- The γ map is "a fitted parameter", not a measured transfer; don't say "the paper measured how much each domain
  helps the others".
- Don't present our checks as errors by the authors; present them as questions ("the figure can't tell us").
  Caveats cut both ways: a small, honest-in-limitations paper; our checks read figures to a pixel and assume score
  sizes.
- Background safe to state: GPT-2 small (OpenAI 2019), The Pile (EleutherAI 2020), Common Pile (2025), GLUE, CoLA
  (grammatical acceptability, scored with Matthews correlation), REINFORCE (Williams 1992), ADO (Jiang et al. 2024;
  Jiang is an author of the epiplexity paper, not this one), Schmidhuber's curiosity as compression progress.

## Wording and Whisper

- Say "EpiSelect" / "EpiGen" only in long sentences; in short lines say "the selector" / "the writer" (CamelCase
  names fail short lines). "epiplexity" passed Whisper in ep 29.
- Numbers: "forty-three point three", "half a point"; write "0.88" in narration as "zero point eight eight".
- Say "Common Crawl" for PileCC aloud; "the Pile" (not "pile CC").
