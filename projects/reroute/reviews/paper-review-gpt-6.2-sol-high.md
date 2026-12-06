# ReRoute — adversarial paper review

**Verdict:** A plausible engineering intervention with useful controlled-climate results, an identification theorem that does not establish the main climate application, and an ERA5 experiment whose interpretation overreaches its evidence.

## 1. The paper in three sentences

Neural emulators can reproduce historical climate while learning the wrong relationship between correlated drivers such as CO₂ and ocean temperature (§1). ReRoute removes the variable being manipulated from the neural network, inserts its effect through known physics, and fine-tunes on the original data (Fig. 1, Eq. 3.3). This improves predictions against known solutions in transport and simulated climate experiments, but accuracy against the real-world climate counterfactual remains unverified (Figs. 2–4).

## 2. Is the method sound?

**The engineering idea is sounder than the causal justification.**

Equation 3.3 is effectively residual learning:

\[
\hat f(x,s,z)=G_\theta(x,s_0,z)+\Gamma(s_0,s).
\]

At fixed \(x,z\), the predicted response to changing \(s\) is exactly the supplied pathway. The network cannot directly cancel that pathway in the same prediction by reading \(s\).

It can still compensate through the evolving state and correlated inputs during subsequent predictions (§3.5). Correct long-term sensitivity therefore does not follow automatically.

### What the theorem actually proves

Theorem A.1 establishes uniqueness of a population-level interventional distribution among admissible observationally equivalent causal models, provided:

- **A.2–A.3:** Every direct effect of \(S\) is known, additive and independent of other parent variables.
- **A.4:** The source disturbance is independent of all downstream disturbances.
- **A.5:** Agreement on observed pathway values implies agreement at the requested pathway value.

**A.5 does all the extrapolation work.** Equation A.19 essentially assumes that observationally indistinguishable downstream responses cannot disagree at the target. The authors explicitly acknowledge this in Remark A.2. They do not establish the condition for ACE2.

The theorem neither proves that fine-tuning recovers the appropriate response nor bounds finite-data or rollout errors.

### Does it cover climate?

Not convincingly. Section 3.1 introduces \(x,S,z\), with SST and sea ice in \(z\). Appendix A instead uses \(S\) and downstream variables \(X\), with no explicit treatment of the separately prescribed, correlated \(z\).

- If SST is a descendant of CO₂, the theorem's \(do(S=s)\) generally permits SST to change. The ERA5 intervention explicitly prevents this.
- If SST is an independently prescribed boundary condition, its historical correlation with CO₂ is difficult to reconcile with A.4 without a more carefully specified causal model.
- A.5 concerns support of the **pathway value**, not joint CO₂–SST–atmospheric-state support. In the abrupt-4×CO₂ experiment, 4×CO₂ itself is represented in training; its combination with a cold ocean is not (§F.1).

Furthermore, actual radiative responses depend on temperature, humidity, clouds and atmospheric structure. The fixed climatological RRTMG correction (§E.1) does not establish the homogeneous direct-effect assumption in Eq. A.4.

**Lean verification (§A.5):** Meaningful as verification of the conditional mathematical argument, assuming the reported formalization is correct. It neither validates the premises nor demonstrates their applicability to climate. The paper describes the implementation but does not provide an independently inspectable proof artifact in the supplied text.

## 3. Experiments

### Advection–diffusion

The comparison is almost too easy. Equation 4.2 and §B.2 construct the pathway from the **exact solution operator**. When both parameters are rerouted, the authors already possess a complete parameterized solver. This tests whether a network can retain the reference dynamics while accepting an exact correction, not whether incomplete physical knowledge suffices.

The authors acknowledge that the state-dependent pathway falls outside their theorem (§4.1, §B.3).

### Numerical audit

| Experiment | Baseline → ReRoute | Recomputed change |
|---|---:|---:|
| Transport, D (Fig. 2) | .0784 → .0130 | −83.4% |
| Transport, joint (Fig. 2) | .0784 → .0082 | −89.5% |
| Example, D (Fig. 7) | .1182 → .0108 | −90.9% |
| Example, joint (Fig. 7) | .1182 → .0079 | −93.3% |
| Factual AMIP (§4.2.1) | .0359 → .0327 | −8.9% |
| Fixed-CO₂ AMIP (§4.2.1) | .0311 → .0330 | **+6.1%** |
| Abrupt 4×CO₂ (§F.1) | .1619 → .1324 | −18.2% |
| Random CO₂ (§4.2.1) | .1135 → .0775 | −31.7% |

The reported 89.6%, 90.8% and 31.8% differ slightly from calculations using printed values, plausibly because of rounding. The 380 out-of-distribution grid points (§B.3) are consistent with the stated grid and distance cutoff.

### Missing comparisons

In priority order:

1. **Clark et al.'s random-CO₂-trained ACE2.** Appendix D explicitly uses this model for the compute comparison but omits its accuracy from Fig. 3. Readers cannot assess the accuracy–cost trade-off.
2. **Matched ordinary fine-tuning**, without rerouting. Otherwise improvements attributable to additional optimization remain confounded with the architectural intervention (Fig. 3).
3. **Physics correction with CO₂ still accessible to the network.** This directly tests the cancellation mechanism demonstrated by Barnes et al.
4. **Clamping alone and pathway misspecification:** zero, weakened, strengthened, spatially distorted and state-dependent corrections. The climate pathway is approximate by construction (§E.1), yet robustness to approximation is untested (§5).
5. **Variable-resolved intervention errors.** The 51-channel aggregate (§F.1) can conceal major failures in radiative fluxes, precipitation or ocean warming.

The 36-member abrupt-4×CO₂ evaluation is the strongest experiment. Nevertheless, its standard deviations describe member variability, not uncertainty in the paired improvement (§F.1).

## 4. ERA5: should the answer be near zero?

**No. Near zero is not a physical ground truth.**

Holding historical SST and sea ice fixed retains much of the ocean-mediated warming while removing the additional direct atmospheric forcing from rising CO₂. Those are different mechanisms.

Over land, a climate scientist would generally expect some genuine cooling relative to the historical-CO₂ simulation through reduced greenhouse warming, atmospheric adjustment and changes in surface energy balance. Land temperature is prognostic, not prescribed (Table 2). The baseline's negative land response may be excessive, but its sign is not evidence of failure.

Figure 4 explicitly equates near-zero values with success and labels the baseline cooling *spurious*. Neither assertion follows from the experiment.

Moreover, Eq. F.1 measures the **81-year mean difference between simulations**, not their warming trends. A small mean difference alone does not establish correct historical warming.

A conventional atmosphere-only model driven by historical SST with fixed versus historical CO₂ would provide a useful independent physical reference, albeit not observational ground truth.

## 5. Overclaims and internal problems

- **“Consistently improves counterfactual prediction” (§§1, 5):** Fixed-CO₂ AMIP worsens by 6.1%; ERA5 counterfactual accuracy is unknown.
- **“Observational data identify the downstream interactions, feedbacks, and long-term response” (§5):** A.5 assumes target determination, and Theorem A.1 identifies distributions, not individual mechanisms or feedbacks.
- **“18× compute reduction” (Appendix D):** No underlying GPU-hour figures are supplied for the comparison. It compares adaptation against training, not complete workflows achieving equivalent accuracy.
- **Reproducibility gap:** Appendix D promises experiment-specific hyperparameters in §F, but §F.1 omits the SHiELD adaptation optimization settings and detailed random-CO₂ evaluation protocol.
- **Radiative units:** Section E.1 calls \(q_k\) radiative heating, but Eq. E.2 requires a layer energy-flux convergence in W/m² for dimensional consistency. This needs clarification, along with the ordering of pathway additions and conservation corrections.
- **Magnitude overstatement:** Section B.3 says both Fig. 7 residual magnitudes are reduced by more than an order of magnitude. For D alone, this holds for RMSE (10.9×), but the broader spatial claim is not quantified.
- **Tropical cyclones:** Counts improve from 49.8 to 43.6 against ERA5's 40.3 per year, reducing absolute count bias by 65.3% (Fig. 8). That establishes improved frequency, not improved counterfactual skill or quantitatively improved spatial climatology.

## 6. Novelty

The architecture is not fundamentally new. Equation 3.4 is ordinary residual learning against targets with a known physical contribution subtracted, closely related to hybrid modeling (§2) and known offsets in statistical regression.

The distinctive contribution is the **targeted removal of an entangled input when retrofitting a pretrained emulator**.

The supplied Barnes et al. result explains why removal matters: supplying correct physics while retaining unrestricted access to the forcing permits the network to undo the correction. ReRoute, published earlier, independently implements the corresponding remedy.

Clark et al. address the same ambiguity by adding independent forcing variation (§2). These are complementary approaches: one supplies **missing information through data**, the other **through structural knowledge**.

## 7. The story for the channel

The interesting story is not that AI has learned causality. It is that **excellent prediction can hide fundamentally incorrect physical sensitivity**.

| Format | Story |
|---|---|
| **Video 1 — The AI that learned the wrong climate** | Why correlated drivers are indistinguishable, why historical validation fails, and how removing an input while restoring its physics helps. Animate Figs. 1 and 6. |
| **Video 2 — Can physics replace a missing experiment?** | Contrast random-CO₂ training with ReRoute's mechanistic correction. Progress from Fig. 3's controlled evidence to Fig. 4's unanswered question. |
| **Audio episode — What does it mean for an AI to understand climate?** | Debate factual skill versus intervention skill, the role of physical assumptions, and whether we can validate a prediction of an Earth that never existed. |

**Best analogy:** A model predicts a car's acceleration using both accelerator position and engine sound. They usually vary together, so it learns to rely on the sound. ReRoute takes away unrestricted access to the accelerator and routes its effect through a mechanical model.

The analogy breaks because engine sound is partly a consequence of acceleration and engine operation. Likewise, SST is not simply an independent proxy for CO₂; it participates in climate feedbacks. Moreover, accelerator response depends on gear, speed and road slope, illustrating the limits of ReRoute's fixed additive correction.

### Five short hooks

- **“An AI can predict climate correctly for the wrong reason.”** (§1)
- **“What happens when you hide CO₂ from a climate model?”** (Fig. 1)
- **“Can a neural network learn to undo physics?”** (Eq. 3.3; Barnes et al.)
- **“One climate experiment we cannot perform on Earth.”** (§4.2.2)
- **“A machine-checked proof is not a machine-checked climate model.”** (§A.5)

## 8. Journal-club questions

1. When does knowledge of a forcing's immediate physical effect actually determine the downstream response, rather than merely constrain it?
2. Would you trust ReRoute if an inaccurate mechanistic pathway produced better historical validation but worse intervention sensitivity?
3. Which would you fund: more controlled training simulations, more accurate embedded physics, or better diagnostics of causal sensitivity? What evidence would decide?