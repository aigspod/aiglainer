# reroute

*Counterfactual Predictions in Scientific Emulators Without Controlled Experiments* (the method is called **ReRoute**),
Dingling Yao, Kahaan Gandhi, Valentin Duruisseaux, Boris Bonev, Francesco Locatello, Anima Anandkumar (ISTA, Caltech,
NVIDIA). arXiv:2610.02252v1 [cs.LG], 30 Sep 2026. [arxiv.org/abs/2610.02252](https://arxiv.org/abs/2610.02252). A
preprint: not peer reviewed. Code "upon acceptance" (not released). These pieces are unofficial and not made by the
authors. Layout and commit rules: [../AGENTS.md](../AGENTS.md).

**An aigs pod extra** (feed episode **34**; not a scheduled journal-club paper): no "/mull/", "journal club", "before
the meeting" or "see you at the desk". HUD `reroute  ·  an explainer`. End on questions "to think about".
House audio: `duck_db` 8-10, `duck_ramp` ~1.2, 1.5-2.5 s fade at the end. Never "they" errors about a named person:
say "the authors". Never name the owner's group, projects or models.

Sibling topic: [../collapse/](../collapse/AGENTS.md) (Barnes et al., Dec 2026) is about the *problem* this paper tries to
fix. A piece may say once, after laying its own foundation, "if you heard our episode on causal collapse, this is one
answer to it". Never rely on it. ReRoute (Sep 30) came out *before* the collapse paper (Dec 2).

## The paper in one breath

AI climate emulators learn from history, where CO2 rose while the oceans warmed. So a model can lean on the CO2 number
as a stand-in for "the world is warmer" and still forecast well, then give nonsense when asked "what if CO2 had stayed
at 1940 levels while the oceans did what they did?". The usual fix is to run new physics simulations in which CO2 and
ocean temperature vary independently (Clark et al. 2026): costly, and impossible for the real-world record. ReRoute
instead **hides the CO2 number from the network** (it always sees a fixed reference, 363 ppm or the training mean),
**adds CO2's known first effect directly** (the extra radiative heating of each air layer, from a radiation code), and
**fine-tunes on the same old data**. Everything downstream (winds, clouds, rain, the slab ocean) is left to the network.
A theorem says when this recovers the true what-if answer; its core is checked in Lean.

## Numbers (source; our arithmetic marked)

**Toy: advection-diffusion** (Sec. 4.1, App. B). A blob of stuff on a 64×64 periodic square, carried sideways at speed
`c` and spread out by diffusivity `D`. Training pairs of (c, D) move together (correlation 0.989): 512 runs, 32 starting
fields × 16 pairs, 100 steps each. The baseline is a Fourier neural operator (FNO) trained from scratch on them.
Reference `c0 = 1`, `D0 = 0.010`. The pathway is the **exact** one-step difference of the true solution between the
requested and the reference parameters (Eq. 4.2). Tested on a 41×41 grid (c 0.5-1.5, D 0.002-0.018), 100-step rollouts
(fine-tuned on 10-step rollouts). Metric: error in the predicted *change* caused by the intervention.
- Fig. 2, step 100, mean over the 380 grid points far from the diagonal: baseline 0.0784, ReRoute(D) 0.0130 (−83.4 %),
  ReRoute(c,D) 0.0082 (−89.6 %; −89.5 by our arithmetic from the rounded values).
- Fig. 7, one field at c = 0.5, D = 0.018 (the far corner): 0.1182 → 0.0108 (−90.8 %; 90.9 ours) → 0.0079 (−93.3 %).
- Fig. 6: with ReRoute the error is lowest along c ≈ 1 (the reference), not along the training diagonal.

**Climate, physics-model truth** (Sec. 4.2.1, App. C.1, F.1). Backbone: the released ACE2S-SHiELD+no-RC (trained on 45
years of AMIP runs, prescribed historical SST and CO2, plus 45 years at 1×, 2×, 4× CO2 equilibrium; no random-CO2 runs).
Metric α: channel-averaged normalized spatial RMSE of the time-mean bias, 51 output channels (lower is better).
| test | baseline | ReRoute | change |
|---|---|---|---|
| AMIP factual 2012-2020 ("standard") | 0.0359 | 0.0327 | −8.9 % (ours) |
| AMIP fixed CO2 1979-2020 ("mild") | 0.0311 | 0.0330 | **+6 % worse** (ours; paper "comparable") |
| abrupt 4×CO2, 36 members × 90 days, slab ocean | 0.1619 ± 0.0116 | 0.1324 ± 0.0101 | −18.2 % |
| random CO2 (held out, "4× IC3", 5 realizations) | 0.1135 | 0.0775 | −31.8 % (31.7 ours) |

**Climate, real record** (Sec. 4.2.2, App. C.2, F.2). ACE2-ERA5, trained on ERA5 reanalysis 1940-1995, 2011-2019,
2021-2022. Two 81-year runs (1940-2020): historical CO2 vs CO2 held at its 1940 value, same SST and sea ice. Fig. 4: the
baseline cools broadly (strongest over land and high latitudes; colour scale ±2 K, some regions warm); ReRoute is near
zero almost everywhere. No truth exists for this run: the paper calls it qualitative. Tropical cyclones 2001-2010
(factual run, same tracker): ERA5 40.3 a year, baseline 49.8, ReRoute 43.6.

**The pathway** (App. E.1). RRTMG (via CliMT) run once on one climatological-mean atmosphere at the reference and
perturbed CO2; heating per layer and three longwave fluxes per log(CO2 ratio), stored as fixed fields; scaled by
log(s/s0) and added as a six-hour temperature increment. So it is fixed: it ignores the actual state (clouds,
humidity, temperature) at each moment.

**Cost** (App. D). Each fine-tune: 2 A100 GPUs, under 24 h; three seeds, "no material differences"; one checkpoint
used. "Our reported 18× compute reduction" vs training the random-CO2 model, but the 18× and its GPU-hours appear
nowhere else in the paper.

**The guarantee** (Sec. 3.4, App. A). If (A.2) we know CO2's direct effect on everything it first touches, (A.3) that
effect simply adds on, the same in every situation, (A.4) CO2 varies independently of the system's other random
disturbances, and (A.5) the answers seen in the record pin down the answer at the requested value, then the what-if
answer is fixed by ordinary records plus the known pathway. App. A, "where the extrapolation content sits": for a
target outside what the record contains, A.5 "is an extrapolation assumption. The observational distribution alone
cannot verify it". Lean: about 900 lines, checks the logic from those assumptions, not whether they hold for the
atmosphere or whether the trained network reached the right answer.

**Stated limits** (Sec. 5): theory covers one variable with a state-independent pathway; the method needs
"near-exact knowledge" of how the variable enters; misspecification "could limit its effectiveness" (not tested).

## Our reading (say "in our reading" aloud; label on screen)

- **The heart of it: translate the cause into a currency the model already knows.** CO2 acts on the air only through
  radiation. The network has seen air heated by sun, ocean and clouds countless times. Turn CO2 into "this much extra
  heat in these layers" and the network can respond to a warmer air the way it always does. Where that picture strains:
  CO2's heating has its own vertical pattern (warming below, cooling the stratosphere), and a 4× jump is far from
  anything in the record, so the network must still extrapolate: that is assumption A.5.
- **If the known part is exactly right, there is nothing left for the network to misattribute.** The target minus the
  pathway no longer depends on CO2. If the pathway is off (state dependence, clouds), the leftover still rises with CO2,
  and the network can still pin it on ocean temperature, which it sees and which rose with CO2. A smaller, shifted
  version of the old problem. The paper never tests a deliberately wrong pathway. (In the collapse toy, giving the
  exact coupling *and* the input let the network cancel the physics; ReRoute hides the input, the variant that worked
  there.)
- **The toy is close to giving the answer.** In advection-diffusion the pathway is the full exact one-step effect of c
  and D; with both rerouted, the network only has to learn the one-parameter dynamics at (c0, D0). It shows the
  plumbing works and that errors don't blow up over 100 steps, not that a partial mechanism suffices.
- **Missing comparisons:** (1) the random-CO2-trained model (Clark et al. 2026) on the same four tests: does ReRoute get
  all the way there or part of the way? (2) the same fine-tuning *without* rerouting: is the factual gain (and the
  cyclone count) from rerouting or just from more training? (3) per-variable results (surface temperature, rain) behind
  the 51-channel average.
- **The mild test is the same kind of question as the ERA5 map** (CO2 held, history's oceans), and it is the one test
  with truth where ReRoute is slightly *worse*. Caveat that cuts the other way: this baseline had seen 1×/2×/4×
  equilibrium climates, so it was less tangled than ACE2-ERA5 to begin with.
- **"Near zero" is not obviously the right answer for the ERA5 map** (all three reviewers agree; said aloud as our reasoning):
  with ocean temperatures fixed, more CO2 still warms land a little through its direct effect, so holding CO2 at 1940
  levels should cool land slightly. ReRoute's map is near zero, which is far closer than the baseline's large cooling,
  but the paper's caption treats zero as the goal.
- **Not new as an idea**: subtract the known part, learn the rest (grey-box, physics-plus-ML residual models); in
  statistics, an "offset" with a fixed known coefficient. New: doing it as a fine-tune of a big pretrained emulator,
  with the identification framing, and showing it on ACE2.

## Outside reviews of the paper (`reviews/paper-review-*.md`), checked

GPT-6.2 Sol high, Gemini 4 Neon high (its input was cut at page 14: ignore what it says about the appendices, e.g. "RRTMG
runs every step at inference" is wrong, the coefficients are precomputed; Fig. 4 is the 1940-2020 mean and the cyclone
counts are from factual runs, App. F.2) and Fable 5.2 high (no figures seen; its scale estimate is from memory).
All three agree, and we agree:
- **A.5 does all the extrapolation**; Lean checks the logic, not the premises.
- **The theory has no Z** (SST is not in the causal model of App. A). With SST inside X, do(S) would let SST respond,
  but the climate runs hold SST at history; with SST as a correlated co-driver, A.4 fails. Fable: under A.4,
  P(X | S) already equals P(X | do S) on support, so A.4 assumes away the paper's problem. The simple honest argument:
  if the truth is r(x, z) + Γ, fitting y − Γ on (x, z) recovers r where (x, z) has been seen; a fixed-CO2 run drifts to
  unseen (x, z). Aloud: only "what the records show must pin down the answer"; the rest goes to show notes.
- **The toy pathway is the exact solver**: the test shows plumbing, not that partial knowledge suffices.
- **Missing**: the random-CO2 model on the same bars (App. D uses it for compute, so it exists); plain fine-tuning; a
  CO2-blind model (Γ = 0, clamped), which gives exactly zero on Fig. 4; Γ plus CO2 input; misspecified Γ; per-variable.
- **Fixed CO2 +6 %**; "consistently improves" (Sec. 1, 5) is false as written.
- **ERA5: zero is not the right answer** but near zero is about the right *size*: land should cool slightly (Fable's
  rough estimate, ~0.1 K in the 81-year mean, from memory: don't say a number), and the upper atmosphere should warm
  (CO2 cools the stratosphere): the cleanest check of Γ, not reported.
- Fable extras, checked: after ReRoute the extreme-test errors are still 2.4× and 4.0× the factual one (0.0775, 0.1324 vs
  0.0327); §F.1 calls α_ens "primary" but reports only member-wise α; 90-day runs = fast response only; Γ changes only
  layer temperatures (the three flux outputs are diagnostics, not fed back, App. C.2); 1940 CO2 lies inside ERA5's range,
  so the hard part there is the unseen *combination*; the SHiELD backbone itself trained on 1×/2×/4× simulations and Γ
  comes from a radiation code, so "without controlled experiments" means without extra *training* runs.
- Prior work none of them could check from the paper: APHYNITY-style physics-plus-residual models (Fable, from memory).
- Hooks we liked: "This AI thinks CO2 is a calendar" (Fable); "The easiest way to pass this test: ignore CO2"; "A
  machine-checked proof is not a machine-checked climate model" (GPT).

## Wording rules

- "Hides the CO2 number from the network" is fair: the backbone always sees the reference value (Eq. 3.3).
- The pathway is "CO2's first, immediate heating", "the instantaneous radiative effect": not "the physics of CO2" or
  "the full effect".
- ERA5 result: "closer to what you'd expect", "much less spurious cooling"; never "correct" (no truth exists).
- "Without controlled experiments" means no extra *training* simulations; the physics-model tests still need the
  random-CO2 and 4×CO2 runs to *grade* it, and the pathway comes from a radiation code.
- 18.2 % and 31.8 % are cuts in an aggregate error over 51 variables, not "18 % more accurate warming".
- The theorem: "under stated assumptions"; "machine-checked logic", not "proven to work on the climate".
- Abstract's "18.2-31.8%" covers the two extreme tests only; the mild one went slightly the other way.
