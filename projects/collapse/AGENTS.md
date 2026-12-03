# collapse

*Causal collapse in autoregressive AI emulators of the coupled Earth system*, Elizabeth A. Barnes, Lucas Howard (Boston
University), Karen A. McKinnon (Johns Hopkins). arXiv:2612.03601v1 [physics.ao-ph], posted 2 Dec 2026 (title page: 3 Dec).
[arxiv.org/abs/2612.03601](https://arxiv.org/abs/2612.03601). A preprint: not peer reviewed yet. Code link in the paper
(github.com/eabarnes1010/coupling_dl) returned 404 on 3 Dec 2026, so don't cite what the code does. These pieces are
unofficial and not made by the authors. Layout and commit rules: [../AGENTS.md](../AGENTS.md).

**An aigs pod extra** (feed episode **33**; not a scheduled journal-club paper): no "/mull/", "journal club", "before the
meeting" or "see you at the desk". HUD `causal collapse  ·  an explainer`. End on questions "to think about".
**Never name the owner's group, projects or models in public pieces** (the owner's reviews mention them; they're private).
House audio: `duck_db` 8-10, `duck_ramp` ~1.2, 1.5-2.5 s fade at the end.
Never "they" errors: refer to the authors by name or "the authors"; no guessed pronouns.

## The paper in one breath

AI climate emulators are trained on records of the whole coupled Earth, then asked to play one part of it (say, the
atmosphere given the ocean). But the ocean has already left its mark on every snapshot of the atmosphere (the
**imprint**). So an emulator can predict the next step beautifully while hardly using its ocean input: it learns to
*read* the ocean's mark rather than *respond* to the ocean. Ask "what happens if I warm the ocean?" and it answers late
and weakly. The authors call this **causal collapse**, show it in a toy world (two-scale Lorenz-96) where the right
answer can be computed, find two routes to it, show six sensible fixes that don't work, and three that do, all of which
bring in information from outside the record.

## The toy world (Sec. 2)

- Lorenz-96, two-scale: a ring of 8 slow X (used here as the "ocean"), each with 32 fast y (256 in all, "atmosphere").
  Lorenz meant X as weather and y as convection; the ocean/atmosphere reading is the paper's *loose analogy* (Sec. 2.1).
- The emulator sees y averaged in groups of 4: 64 coarse cells, Y. So fine detail is **hidden**.
- Task: given Y now (1-state) or now and one step ago (2-state), plus X now, predict Y one step later. X is *prescribed*
  (like giving an atmosphere emulator sea-surface temperatures).
- Truth: raise one X by 1, its region's mean Y rises by S* = 0.00485 one step later (the equations are known).
- **Sensitivity retained R** = emulator's response / true response, in percent. 100 = right.

## Numbers (source; checked against text and figure labels)

- **Fig. 7 / Table 1:** standard CNN R = **34.0 %** (1-state; seeds 31.7-35.2), **11.5 %** (2-state; 9.2-14.2). Sweep
  means, 1-/2-state: CNN 33.1 / 12.9, transformer 42.4 / 12.8, FNO 13.6 / 12.9. "Less than half" for every one.
- **Fig. 5 (one-step MSE, % of Y variance):** persistence 3.32; 1-state 3.07, without X 3.12; 2-state 0.56, without X
  0.58. Over 10 steps: 53.2; 38.0 / 40.6; 25.1 / 29.4. So removing the ocean input hardly matters (2 % and 4 % worse
  one step; ~7 % and ~17 % worse over ten: our arithmetic). The 1-state model beats "nothing changes" only slightly at one step.
- **2-state vs 1-state:** one-step error 5.5 times lower (3.07 → 0.557, Table S5), sensitivity 3 times lower.
- **Coupling slope (Fig. 6):** truth 0.0233, one 1-state seed 0.0243: the X-Y *correlation* looks right. So do composites
  over high-X events (Fig. S4), the analogue of El Niño composites.
- **Held +1 step (Fig. 8, S6):** first-step response 38 % / 12 % (1-/2-state), equilibrated (after 400 steps) 60 % / 81 %.
- **X swap (Fig. 9):** swap the whole X for a very different one mid-run (492 cases, X0 > 10 → about -6). Truth drops within ~10-15
  steps; the standard 1-state emulator follows the *old* path for about 50 steps. Shuffled-X emulator reacts at once, then overshoots downward.
- **Imprint (Fig. 12):** share of X's variance recoverable from Y inputs alone: coarse 94 % (1-state), 95 % (2-state);
  full resolution 98 %, 99.9 %.
- **Table 1, six fixes (1- / 2-state):** 17× more data 37.1 / 12.7; AMIP-style record (no feedback) 33.6 / 13.3; separate
  branch for X 43.1 / 13.1; joint network 26.1 / –; residual X input 35.6 / 12.0; reweighted loss 31.7 / 15.1.
- **Fig. 17, what works:** enforce the known coupling and take X away from the network 100.1 / 100.1; penalty toward
  the true sensitivity 97.5 / 102.9; **shuffled-X record** 96.6 / 100.7. Enforce the coupling but *also* give X as input:
  43.9 / 13.3: the network learns to cancel the physics.
- **Nothing hidden (full resolution):** 1-state 102.6 %, 2-state 86.5 % (Table S5). Every-other-y: 27.5 / 13.1.
- **How much is hidden (Fig. 14):** averaging groups of 1 / 2 / 4 / 8: 1-state 102.6 / ~81 / 34.0 / ~20; 2-state 86.5 / ~16 / 11.5 / ~12
  (groups of 2 and 8 are read off the vector figure by `extract_paper.py`). So "every detail → right" holds for the one-snapshot model only.
- **Started at the truth (Fig. 15):** a coarse 1-state emulator started at ~97 % falls to ~58 % within 1-4 epochs: training
  itself pulls it away. Its estimated lowest-error sensitivity is 39.5 % (1-state).
- **Coupled runs (Fig. 19):** 2-state emulators with two-way feedback wander to X-Y combinations the truth never visits; the
  shuffled-X version mostly doesn't. 1-state: milder (Fig. S15).
- **The shuffled-X overshoot (Sec. 4.1, Fig. S6):** right at step one (101 / 102 %) but **151 % / 125 %** once equilibrated. Only
  when part of Y is hidden (full resolution: 103 / 101 %). The authors: "its cause remains an open question."
- **Other direction (Table S4):** X's response to Y is learned well: 98.7 / 97.9 %, joint 92.5 %.

## The two routes, in plain words

1. **The imprint (Route 1).** Y already tells you X. So the X dial carries almost no news; getting it wrong costs at most
   ~3 % of the 1-state error (Table S1), and training barely notices. The right answer is still the best answer, just
   hard to find. (Names: collinearity; the "copycat problem".)
2. **The clue (Route 2).** Part of Y is hidden. When X is high, the hidden part tends to push the other way. X becomes a
   *clue* about what you can't see, and the most accurate forecaster uses it as one: effect of the ocean, minus what a
   high ocean usually comes with. The most accurate answer is the *wrong* causal answer. (Omitted-variable bias.) More
   data or better training makes it more confidently wrong. Sign could differ in the real Earth (Sec. 4.4).

## Wording rules

- The result is about a toy. The authors: they "do not believe that causal collapse explains all of the problems"; "we do believe
  it is lurking in every Earth system emulator"; extent unknown. Real-emulator evidence (Sec. 4.2) is *consistent with*, not proof:
  ACE +4 K SST runs (blamed on SST-CO2 correlation, fixed by simulations where the two vary independently: Clark et al. 2026);
  ACE2 + NEMO ocean: very muted El Niño (Antonio et al. 2026); several AI atmospheres under-warm and cool over land under
  uniform SST warming, while NeuralGCM matches the physics model's surface warming (Henn et al. 2026); Samudra underestimates warming trends by 20-50 % at most depths.
- Imprinting is a *feature* for forecasting (Sec. 5): say so.
- "One step" matters: R is a one-step number. Over long, held changes the standard emulators recover much (60 / 81 %).
- Not new as statistics (confounding, closed-loop identification); new is showing it for emulators and that usual checks miss it. Closest
  prior work they cite: Falasca (2025).

- **Clark et al. 2026 (arXiv:2606.07928), used by `clinic` and `dials`:** an AI atmosphere trained on simulations where ocean temperature and
  CO2 rose together; with the ocean warmed 4 K it cooled the land. Adding new physics simulations with CO2 drawn at random (ocean temperature
  varied independently) made a new model that closely matches the *physics model*, not "the real Earth". The new model also has a newer design.
- **1948 streptomycin trial (MRC, BMJ 2:769):** "often called the first modern randomized trial"; historians debate "first".
  [PMC2091872](https://pmc.ncbi.nlm.nih.gov/articles/PMC2091872/), [James Lind Library](https://www.jameslindlibrary.org/articles/why-the-1948-mrc-trial-of-streptomycin-used-treatment-allocation-based-on-random-numbers/).
- **More data:** 34 → 37 % and our clinic's 2.9 → 3.4 *do* move a little closer. Say "surer, but still wrong", not "no closer".
- **Route 2 is conditional:** at the *same visible air*, a higher ocean hints at the hidden part pushing back. Not "a high ocean causes it".

## The owner's three reviews, checked

Agree and usable: the fix that restores step one overshoots later (all three; biggest caveat); more accurate yet less causal;
AMIP removes feedback, not memory; no multi-step training tested (true: the paper never trains on rollouts; grep); the Y→X
direction hardly collapses (Table S4); "every emulator" is stronger than the evidence; intro "cannot be overcome using … training
choices" vs Sec. 4.3 "in principle … correctable" for Route 1; Δ "short paired nudges of a physics model" as a cheaper fix (the paper
mentions perturbing a model one step, Sec. 3.5, and calls it potentially costly).
Careful: "Route 1 recovers at equilibrium" is the paper's explanation; "the response of hidden scales explains the overshoot" is a
reviewer's hypothesis, not a finding. "Emulators beat persistence": barely, for the 1-state at one step. 94-99.9 % spans coarse
and full resolution. "Standard CNN 25.5 % vs 44.7 %" are two different estimators for the 3-cell view.
Skip aloud: Mori-Zwanzig, jackknife, seeds, OOD metrics.

## Our own re-run (`lab/l96_lab.py` → `data/ours_lab.json`, `data/ours_traj.json`)

Same equations, parameters, CNN and training recipe, our code. True sensitivity: 0.00485 (matches). Results below; say "in our own small
re-run".

Done 3 Dec 2026, 3 seeds per setting (full-resolution runs: 2). R = one-step sensitivity retained; LR = long-run (steps 400-800) response to a held +1,
% of truth, 1-state / 2-state:

| record | R | LR |
|---|---|---|
| standard | 36 / 12 | 80 / 106 (seeds 59-113 / 93-115: very noisy; paper 60 / 81) |
| shuffled, B = 1 | 96 / 101 | 139 / 126 (paper 151 / 125) |
| B = 5 | 95 / 41 | 135 / 124 |
| B = 20 | 70 / 23 | 139 / 99 |
| B = 40 | 56 / 21 | 115 / 96 |
| B = 100 | 50 / 17 | 114 / 88 |
| B = 200 | 47 / 16 | 96 / 89 |

So longer blocks trade the one-step response for the long-run one; no B got both right in our runs. Ours, small, noisy in LR: say so.
One-step error, % of variance: 3.09 / 0.58 with X, 3.14 / 0.60 without (paper 3.07 / 0.56, 3.12 / 0.58).

## Outside reviews of the episode script (`reviews/`)

Cold read (Gemini 4 Neon high), fact-check (GPT-6.2 Sol high), and a Fable story-and-claims read, all on v1. Changed because of them: the window is
now a clue read at a fixed thermometer reading (not "people open it when it's hot"); squared error vs typical error; "only hurts when you
reach for the dial" was false (coupled runs, Fig. 19); the "rule on the wall" became a helper; fewer numbers; NeuralGCM added.
