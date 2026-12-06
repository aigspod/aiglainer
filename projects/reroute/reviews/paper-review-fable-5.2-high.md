# ReRoute (arXiv:2610.02252v1): adversarial review

Reviewer: Fable 5.2 (high). Full text read, appendices included. Figures were not rendered, so figure comments rest on captions and text. Percentages recomputed from printed raw values.

## 1. Three sentences

- **Problem:** emulators trained where inputs co-vary (CO2 with SST) credit the response to the wrong input and fail when a what-if breaks the correlation (§1).
- **Idea:** clamp the queried input at a constant s0 inside the network, add its effect back as a frozen additive physics term Γ(s0, s), and fine-tune on the same factual data (Eq. 3.3-3.4).
- **Evidence:** a linear PDE toy where Γ is the exact solver (§4.1), 18-32% lower error on two of four SHiELD benchmarks (Fig. 3), and an ERA5 map with no ground truth (Fig. 4).

## 2. Soundness

Thm. A.1: if every direct child of S is "unknown function of other parents + known Γ(s0, S)" (A.3), S is exogenous (A.4), and response maps that agree on observed pathway values also agree at the target (A.5), then P(X | do(S)) is identified.

- **A.5 does all the extrapolation.** For out-of-support targets it is the conclusion restated as an assumption; Remark A.2(3) admits data "cannot verify it".
- **A.4 assumes away the paper's problem.** The SCM (Def. A.1) has only a source S and downstream X, with U_s independent of U_X. There is no Z. Under A.4, P(X | S=s) already equals P(X | do(S=s)) on support, with no Γ needed.
- **The climate case is not covered either way.** If SST sits inside X (downstream of CO2), do(S) lets SST respond, but Fig. 4 holds SST at history: a controlled direct effect, do(S, Z), a different estimand. If SST is a correlated co-driver, A.4 fails. And the climate targets are in pathway support anyway (1940 CO2 is in ERA5; 4x is in Table 1); what is out of distribution is the joint (state, SST, CO2), which the theorem does not model.
- **A.3 does the structural work, and climate violates it.** The direct effect must be the "same amount for every configuration" (after Eq. A.4). CO2's radiative effect depends on clouds, temperature and humidity; Γ is computed once from a climatological-mean state (§E.1). A.2 requires all direct children, but Γ touches only layer temperatures and three longwave flux diagnostics, and diagnostics are not fed back into the atmospheric state (§C.2), so with prescribed SST only the temperature increments act.
- **The honest argument is simpler.** If f* = r(x, z) + Γ, regressing y - Γ on (x, z) recovers r on the support of (x, z), with no exogeneity needed. A fixed-CO2 rollout then drifts to (x, z) pairs never seen, so extrapolation moves from (s, z) to (x, z). Not discussed.
- **Also outside the theory:** autoregression, state-dependent pathways and joint targets (§4.1, §B.3, Limitations).
- **Lean (§A.5)** checks that the conclusion follows from the assumptions. A.5 enters as a hypothesis (`TargetDetermines`); nothing checks that ACE satisfies any of them. Proof hygiene, not evidence the method works.
- **Barnes et al. link:** ReRoute is their "enforce coupling, take the input away" fix. But the backbone still sees SST and the state, which carry CO2's imprint; wherever Γ is imperfect, the residual CO2 dependence can be relearned through those proxies. Untested.

## 3. Experiments

**Advection-diffusion (§4.1, §B.2).** Γ = Φ_{c,D}(u) - Φ_{c0,D0}(u), the exact solver difference. The ideal backbone is Φ_{c0,D0}, so the output becomes the analytic solution. The PDE is linear with no downstream feedback, so "pathway" equals the full dynamics. This tests whether a net can learn one fixed operator, not whether partial knowledge suffices.

**Climate (Fig. 3, §F.1).**

| Benchmark | Baseline | ReRoute | Change |
|---|---|---|---|
| AMIP factual | 0.0359 | 0.0327 | -8.9% |
| AMIP fixed-CO2 | 0.0311 | 0.0330 | +6.1% (worse) |
| Abrupt 4xCO2 | 0.1619 ± 0.0116 | 0.1324 ± 0.0101 | -18.2% |
| Random CO2 | 0.1135 | 0.0775 | -31.7% (paper: 31.8) |

- The 6% loss is called "comparable"; "consistently improves" (§1, §5) is false as written.
- AMIP fixed-CO2 is the only ground-truthed analogue of the ERA5 query, and ReRoute does not help there.
- After ReRoute, random-CO2 and abrupt-4x errors are still 2.4x and 4.0x the factual error.
- §F.1 names α_ens the "primary" metric and never reports it. The 18.2% is the member-wise α_m, which over 90-day rollouts includes weather noise. Ninety days also means fast response only, nothing about equilibrium sensitivity.
- Protocols for three of the four benchmarks ("4x IC3" is unexplained) and SHiELD fine-tuning hyperparameters are absent from §F, despite the Reproducibility Statement.
- "Our reported 18x compute reduction" exists only in App. D; no GPU-hours are given.
- Three seeds, one "high-performing checkpoint" selected (App. D); no seed spread.
- Tropical cyclones: 49.8 to 43.6 per year against ERA5's 40.3 (Fig. 8). One 10-year realization, no error bar, no mechanism linking it to CO2 rerouting.

**Missing baselines and ablations.**

1. Same fine-tuning without rerouting. The factual and cyclone gains suggest fine-tuning alone moves the model.
2. CO2 clamped at s0 with Γ = 0 (a CO2-blind model). It would score perfectly on Fig. 4.
3. Γ plus the CO2 input (Barnes's failing variant).
4. Clark et al.'s random-CO2 model on the same four bars. It exists (App. D uses it for compute), so the omission is conspicuous.
5. Pathway misspecification (scale, sign, shuffled). Limitations says ReRoute "may remain beneficial" with zero evidence. §F.1's "pathway scaling fixed to one" implies a knob; the ERA5 value is unstated.
6. An AMIP-only SHiELD emulator (ERA5-like) scored against SHiELD's fixed-CO2 truth.

**Other numbers.** 83.4% and 93.3% check; 89.6% computes to 89.5% and 90.8% to 90.9% (rounding).

## 4. ERA5 fixed-CO2

Zero is not the right answer. With SST and sea ice prescribed, removing the CO2 rise removes CO2's direct radiative effect: land, which is free to respond, should cool slightly, and the stratosphere should warm clearly.

My scale estimate (not from the paper): fixed-SST 4xCO2 experiments warm land by roughly 1 K. The 1940-to-2020 rise (about 311 to 414 ppm) is about 21% of 4x in log terms by 2020 and far less in the 81-year mean. Expect land cooling of order 0.1 K in the mean, a few tenths by 2020, near zero over ocean.

So "near zero on a ±2 K colour bar" is about the right size, and the baseline's widespread cooling is wrong. But:

- the paper frames zero itself as the goal (Fig. 4 caption);
- a CO2-blind model gives exactly zero;
- there are no numbers: no land mean, no time series, no stratospheric temperature, which is the cleanest test of Γ;
- the 81-year mean dilutes the signal, and the rollout mostly spans training years (§F.2 vs §C.2).

Fig. 4 shows ReRoute removed a spurious sensitivity. It does not show the correct one was installed.

## 5. Overclaims and inconsistencies

- "Without controlled experiments" (title): the SHiELD backbone trained on 45 years of 1x/2x/4x simulations (Table 1), and Γ comes from RRTMG, so the abstract's "inherits the simulator's modeling assumptions" applies to ReRoute too.
- "Counterfactual" (title): the theory is an interventional distribution (§3.1 concedes).
- Abstract: "held-out coupled-climate interventions" (only abrupt-4x is described as slab-coupled) and "highly accurate" toy predictions (from an exact solver).
- "General framework" (§1): the chemistry, exercise and nutrition examples are untested and describe choosing a coherent input change, not an additive output term.
- Limitations omits the missing Z, exogeneity and autoregression.
- Typos that matter: §E.1 says "ACE2-SOM timestep/dynamics" for ACE2S-SHiELD+ and ACE2-ERA5; Eq. E.1 mixes s and c and never says at which concentration the coefficient is evaluated; X is the state in §3 but all downstream variables in App. A.

## 6. Novelty

Frozen physics plus learned residual is standard hybrid modelling (universal differential equations, closures; APHYNITY-style physics-plus-residual work is uncited). A known offset in a regression is classical. The new parts are small but real: remove the variable from the network entirely, freeze the physics, retrofit a pretrained emulator by fine-tuning alone. Against Clark et al.: cheaper and usable on reanalysis, but no head-to-head. Against Barnes et al.: the same principle at scale, two months earlier, without the ablations showing why it works.

## 7. Story

The strongest story: the emulator learned CO2 as a calendar, not a cause, and the fix is to stop telling the network and tell the physics instead.

- **Video A (journey):** one question, "what if CO2 had stopped in 1940?" The baseline erases warming over an unchanged ocean; why; the reroute; then the turn: the right answer is not zero.
- **Video B (the proof):** what a machine-checked theorem buys. Three assumptions, which one carries the weight, and why Lean checks logic, not the world.
- **Audio (15 min):** two papers in conversation. Barnes's toy says taking the input away works; ReRoute did it on a real emulator; the missing test is the CO2-blind model.

**Shorts (hooks):**

1. "This AI thinks CO2 is a calendar."
2. "The easiest way to pass this test: ignore CO2."
3. "Zero is the wrong right answer."
4. "A computer checked the proof. So what?"
5. "Don't tell the network. Tell the physics."

**Analogy:** an apprentice who only ever saw the heater knob turned up as winter arrived learns "knob means season". Tape over the knob and wire the heater's known wattage straight into the room; the apprentice handles how heat spreads. It misleads in two places: CO2's "wattage" depends on clouds and the state, and the apprentice can still see winter through the window (SST).

## 8. Journal-club questions

1. Does anything in Fig. 4 distinguish ReRoute from an emulator that ignores CO2? Which diagnostic would?
2. Is Thm. A.1 about this paper's problem, given an exogenous S and no Z? What would a theorem with SST held fixed need?
3. How partial is "partial knowledge": the full solver in the toy, a climatological approximation in climate. How wrong can Γ be before the backbone relearns CO2 from SST?
