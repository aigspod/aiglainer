> **Input-truncation note:** The supplied text cuts off mid-page 14 inside Definition A.1, omitting Appendices A.1 (end)–F.2 (pp. 14–31). Everything below audits pp. 1–14 directly and flags where exact proofs, tables, or RRTMG details could not be checked due to truncation.

---

### 1. The Paper in Three Plain Sentences
- **Problem:** Scientific emulators trained on historical or observational data where drivers move together (like rising CO₂ and warming SST) learn spurious shortcuts and break when asked "what-if" questions that vary one driver independently—while generating controlled physics simulations to fix this is costly or impossible for real-world reanalysis (§1, pp. 1–2).
- **Idea:** ReRoute freezes the queried input seen by a pretrained neural emulator at a constant reference $s_0$, injects its variation additively through a fixed, known "first-level" mechanistic pathway $\Gamma(s_0, s)$, and fine-tunes on the *same* factual data so the network handles everything downstream (§3.2–3.3, Eqs. 3.2–3.4, Fig. 1).
- **Evidence:** On a linear 2D advection–diffusion PDE with an exact analytical $\Gamma$, 100-step OOD rollout RMSE drops 83.4–89.6% (§4.1, Fig. 2); on a coupled climate emulator (`ACE2S-SHiELD+no-RC`), aggregate error $\alpha$ drops 18.2% on abrupt-4×CO₂ and 31.8% on random-CO₂ while matching baseline on standard/fixed-CO₂ AMIP (§4.2.1, Fig. 3); and on `ACE2-ERA5` (no ground truth), fixing CO₂ at 1940 produces less spurious cooling and shifts tropical cyclone counts from 49.8 to 43.6/yr toward ERA5's 40.3/yr (§4.2.2, Fig. 4).

---

### 2. Is the Method Sound?
- **The core trick works—within narrow limits.** Setting $f_\theta(x, s, z) = G_\theta(x, s_0, z) + \Gamma(s_0, s)$ (Eq. 3.3) withholds $s$ from $G_\theta$, preventing the backbone from directly canceling $\Gamma$ using $s$—matching Barnes et al.'s (2026) Lorenz-96 lesson.
- **Hidden failure mode (reverse leakage):** If $\Gamma(s_0, s)$ is *misspecified* or omits state/context dependence, the training residual $Y - \Gamma(s_0, S)$ retains an $S$-dependent error $\epsilon(X, S, Z)$. Because $S$ correlates strongly with $Z$ (SST/sea ice) and $X$ (atmospheric temperature/moisture) in $P_{\text{train}}$, fine-tuning lets $G_\theta(X, s_0, Z)$ absorb $\Gamma$'s errors into its SST/state weights. Clamping $s \to s_0$ blocks $S$ from proxying $Z$, but does not stop $Z$ from proxying errors in $\Gamma$.
- **What Theorem 3.1 actually guarantees—and where it fails climate:**
  - *The assumption doing the real work:* Theorem 3.1 (p. 5) requires that *"the responses observed over factual pathway values uniquely determine the response at the target value $\Gamma(s_0, s')$"*. Without seeing truncated §A.4, this looks dangerously close to assuming extrapolation by fiat—requiring a function class rigid enough that factual support pins down out-of-support behavior. Nothing guarantees that for an overparameterized neural operator (ACE2) under abrupt-4×CO₂.
  - *Does the formal setup cover climate? No.* First, Definition A.1 (p. 14) models $S := f_s(U_s)$ as a **source node** and all other variables as downstream $X$; the co-varying prescribed boundary input $Z$ (SST, sea ice) vanishes from the SCM. Historical CO₂ and prescribed SST are jointly driven/confounded, and an AMIP fixed-CO₂ run is a *joint intervention* holding $Z$ fixed while intervening on $S$—not a marginal $P(X \mid \text{do}(S=s'))$. Second, §4.1 (p. 7) and §5 Limitations (p. 9) explicitly admit the theory only covers a single variable with a **state-independent, exact** pathway $\Gamma(s_0, s)$ (Eq. 3.2), whereas both experiments use state-dependent pathways (Eq. 4.2 and atmospheric radiative transfer).
- **Lean verification:** Because §A.5 is truncated, the Lean code cannot be inspected, but structurally it adds little scientific assurance here: machine-checking proves that the theorem follows from its axioms, not that those axioms hold for ACE2/ERA5—and the authors admit they do not. Putting "machine-checked in Lean" in the Abstract gives unearned formal authority to an idealized theorem that does not cover either main experiment.

---

### 3. Experiments: Fairness, Omissions, and Number Audit
- **Missing baselines and ablations:**
  1. **No `ACE2S-SHiELD+RC` (Clark et al. 2026) reference in Fig. 3:** They adopt Clark et al.'s `no-RC` checkpoint, splits, and $\alpha$ metric (§4.2.1), and repeatedly tout lower cost than random-CO₂ retraining—yet omit the `+RC` error bars. We cannot tell whether a 31.8% drop closes 90% or 25% of the gap to controlled-simulation training.
  2. **No plain fine-tuning control:** Both experiments compare fine-tuned ReRoute against an un-fine-tuned baseline. Did extra fine-tuning (or 10-step rollout fine-tuning in §4.1, Fig. 2) drive part of the AMIP factual gain ($0.0359 \to 0.0327$) or the ERA5 cyclone shift ($49.8 \to 43.6$)?
  3. **No clamping-only ($\Gamma = 0$) or unclamped-backbone ($G_\theta(x,s,z) + \Gamma$) ablations:** Crucial given Barnes et al. (2026)—and especially on ERA5 Fig. 4, where a trivial $\Gamma=0$ model that ignores CO₂ altogether gets *exact zero* $\Delta T_{2m}$ everywhere!
  4. **No pathway-misspecification test:** Admitted as a core limitation (§5), never tested.
  5. **Advection–diffusion is nearly a tautology for $(c, D)$:** Eq. (4.1) is a linear PDE, and Eq. (4.2) plugs in the *exact analytical one-step propagator* $\Phi^h_{c,D}(u_t) - \Phi^h_{c_0,D_0}(u_t)$. For joint $(c, D)$ rerouting, the FNO only learns one constant operator at $(1, 0.010)$ inside the training support while the exact PDE solver handles 100% of parameter variation. (For $D$-alone, Eq. 4.2 leaves unclear whether $\Gamma$ still uses the factual $c$ or $c_0$.)
- **Number check:**
  - Advection–diffusion representative OOD (§4.1, p. 6): `0.1182` $\to$ `0.0108` is `90.86%` (reported `90.8%`); $\to$ `0.0079` is `93.32%` (reported `93.3%`). Step-100 mean over 380 pairs (p. 7): `0.0784` $\to$ `0.0130` is `83.42%` (`83.4%`); $\to$ `0.0082` is `89.54%` (`89.6%`). Minor rounding gaps from unrounded intermediates.
  - Climate (§4.2.1, pp. 7–8, Fig. 3): AMIP factual `0.0359` $\to$ `0.0327` (-8.9%). **AMIP fixed-CO₂ `0.0311` $\to$ `0.0330` (+6.1% WORSE!)**—glossed over as "comparable" despite being the exact counterfactual class highlighted in §3.1 and §4.2.2. Abrupt 4×CO₂ reports `18.2%` reduction but **omits raw baseline/ReRoute $\alpha$ values** in text. Random-CO₂ `0.1135` $\to$ `0.0775` is `31.72%` (reported `31.8%`).
- **Unsupported/underspecified main-text claims:**
  - *"Small fraction of the cost"* (Abstract, §1, §5): zero GPU-hours, fine-tuning steps, or inference overhead of running radiative transfer every 6 hours appear in the main text (possibly in truncated §D).
  - *"We report the mean and standard deviation"* (§4.2.1): zero numeric std devs in text (only thin Fig. 3 bars).
  - **Only scalar $\alpha$ is shown in §4.2.1:** No per-variable breakdown (e.g., whether gains come mostly from stratospheric cooling rather than surface climate or precipitation).
  - **Black-box climate pathway in main text:** Pages 1–9 never even name **RRTMG** (only visible in References and Appendix TOC §E.1) or say which state variables $\Gamma$ modifies.

---

### 4. The ERA5 Fixed-CO₂ Experiment (§4.2.2, Fig. 4)
**No—"near-zero values in the heatmap" (Fig. 4 caption) is NOT the physically right answer over land.**
- Over **oceans**, prescribed historical SST tightly pins $T_{2m}$, so $\Delta T_{2m} \approx 0$ is expected.
- Over **land**, rising CO₂ increases downward longwave radiation and directly warms low-heat-capacity land surfaces even with fixed SST (the classic CO₂ rapid adjustment / direct land warming, typically $+0.1$ to $+0.4$ K globally averaged over land across historical CO₂ rise, larger in dry/continental interiors). Therefore, holding CO₂ at 1940 while keeping historical SST should yield a **real, modest negative $\Delta T_{2m}$ over land**, not zero.
- While baseline `ACE2-ERA5` clearly over-cools (spurious CO₂ attribution), the $[-2, 2]$ K colorbar and "near-zero" criterion cannot distinguish *physically accurate rapid adjustment* from *wiping out the CO₂ response*. Worse, the averaging window for Fig. 4 is never stated in §4.2.2, and on SHiELD AMIP fixed-CO₂—where ground truth exists—ReRoute was slightly worse than baseline (§4.2.1). Also, §4.2.2 fails to clarify whether the 2001–2010 tropical cyclone counts (`49.8` $\to$ `43.6` vs `40.3`) come from factual or fixed-CO₂ rollouts.

---

### 5. Overclaims, Dropped Hedges, Inconsistencies, and Typos
- **Dropped hedges:** Abstract and §5 advertise Lean-verified causal identification without disclosing that neither experiment satisfies the theorem's assumptions (§4.1 p. 7, §5 Limitations); "preserves skill under standard and mild shifts" conceals the +6.1% error increase on SHiELD AMIP fixed-CO₂.
- **Internal inconsistencies:**
  - *Input vs. output confusion (§1 p. 2 vs. §3.3):* The chemistry, exercise, and nutrition examples describe deciding *which variable to hold fixed* ("preserve duration, total work, or energy expenditure")—concluding domain knowledge translates interventions into "a scientifically coherent change to the model **inputs**." Yet ReRoute's Eq. (3.3) requires a quantitative **output** operator $\Gamma(s_0, s) \in \mathbb{R}^d$, which those fields rarely possess cleanly.
  - *Counterfactual vs. interventional slip (§3.1 vs. §3.4):* §3.1 defines queries as holding observed $z$ fixed, while Theorem 3.1 analyzes marginal $\text{do}(S=s')$ without $Z$.
  - *Undefined label:* Fig. 3 labels Random-CO₂ as `(4× IC3)` without defining it in the main text.
- **Typos / notation slips:** `requires` (p. 1), `in real-world` (p. 7), `Probablistic` (Ref p. 12), stray comma `emulators, evolve` (p. 6). Substantively misleading: Eq. (3.2) defines $\Gamma(s_0, s)$ as state-independent, then Eq. (4.2) silently turns it into state-dependent $\Gamma(u_t; c, D)$ without noting the clash until the end of §4.1.

---

### 6. Novelty Relative to Prior Work
Architecturally, $G_\theta(x, s_0, z) + \Gamma(s_0, s)$ is thin: it is physics-guided residual learning / known-offset regression (standard in hybrid physics-ML and biostatistics/econometrics). Conceptually, "enforce known coupling + hide the input from the network" is the exact mechanism Barnes et al. (2026) isolated in Lorenz-96 (noting arXiv dates: ReRoute Sep 2026 vs. Barnes et al. Dec 2026). What *is* genuinely useful is packaging it as **post-hoc fine-tuning** on large pretrained climate emulators where controlled runs don't exist (ERA5). However, compared to Clark et al. (2026), ReRoute does not escape "simulator assumptions" (Abstract)—it replaces offline random-CO₂ GCM runs with bolting a radiative-transfer simulator (RRTMG) directly onto the neural network at training and inference.

---

### 7. Story Angles, Formats, and Analogy for a Beginner Audience
- **Core story:** *The Shortcut Trap*—how a climate AI trained on our one observed Earth aces every historical test while learning the wrong cause-and-effect, and how "blindfolding" it to CO₂ while splicing in one slice of textbook radiation physics tries to break the shortcut.
- **Video 1 (~10 min) — "Why Climate AIs Cheat (and the Blindfold Trick)":** Visual explainer of correlated drivers (CO₂ + SST rising in lockstep), why simply adding physics fails if the AI still sees CO₂ (it learns to cancel your physics), and how ReRoute's freeze-and-bypass works from simple advection–diffusion to ACE2.
- **Video 2 (~10 min) — "How Do You Test an Earth That Never Happened?":** Detective story comparing Clark et al. (simulate alternate random-CO₂ Earths) vs. ReRoute (patch real ERA5 with radiation physics). Unpack the paper's own wrinkles: why ReRoute shines at 4×CO₂ yet slips on fixed-CO₂ SHiELD, and why "zero change" over land isn't actually right.
- **Audio episode (~15 min) — "Patching AI with Physics vs. Simulating Alternate Worlds":** Debate the trade-off between synthetic interventional data and surgical physics patches; probe whether CO₂ radiation is a lucky special case (does this really transfer to nutrition or medicine?), and unpack why "Lean-verified" doesn't verify real-world assumptions.
- **Shorts (hook lines):**
  1. *"We only have one Earth—so how do you teach an AI what Earth looks like if CO₂ never rose?"*
  2. *"Give an AI a physics equation AND the raw input, and it will literally learn to cancel your physics out."*
  3. *"You don't need a full climate simulator to fix a climate AI—just the first domino."*
  4. *"This AI got 32% better on extreme CO₂ shifts—and slightly worse on the exact historical counterfactual it wanted to fix."*
  5. *"'Machine-checked in Lean' sounds bulletproof—until you read what the proof had to assume."*
- **Everyday analogy—and where it misleads:** Imagine an AI predicting your room's temperature from outdoor weather and a space-heater dial, except you *only* ever turned the heater up on warm days. ReRoute tapes over the heater dial ("freeze at off"), calculates the heater's wattage from basic electrical physics, adds it straight to the heat budget, and lets the AI learn the messy drafts and walls. **Where it misleads:** (1) A space heater adds fixed watts regardless of room state, whereas CO₂ radiation depends on clouds, moisture, and temperature; (2) if your wattage formula is slightly wrong, the AI can still quietly use outdoor weather to cover up the error; (3) over a 6-hour climate step, radiation and clouds interact immediately—the "first domino" isn't cleanly separable from the rest.

---

### 8. Questions for the Journal Club
1. **Did ReRoute actually avoid a simulator, or just move it inside the loop?** Bolting RRTMG onto ACE2 imports physical parameterizations and inference cost. Without seeing Clark et al.'s `+RC` baseline in Fig. 3, when is ReRoute actually preferable to generating random-CO₂ training runs?
2. **When does formal causal theory (and Lean verification) clarify vs. mislead in scientific ML?** If the theorem's assumptions (state-independent exact $\Gamma$, source node $S$ with no confounded $Z$, unique target determination) fail in both experiments, what work is the formal proof really doing?
3. **How should we validate counterfactual climate emulators when no ground-truth Earth exists?** Given that "near-zero $\Delta T_{2m}$" over land is physically wrong under fixed CO₂, what falsifiable physical fingerprints (rapid land adjustment, stratospheric cooling, precipitation shifts) should be required before trusting any counterfactual emulator?
