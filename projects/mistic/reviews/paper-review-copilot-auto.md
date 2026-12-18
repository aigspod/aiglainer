# Paper review

### The paper in three sentences

Researchers tested ways to read and change internal signals in an AI weather model called Aurora. They could push its simulated El Niño state and produce some expected weather patterns, but that does not prove it understands the underlying physics. A trained adjustment improved hurricane wind-speed estimates, while damaging aspects of the predicted wind field.

### What the experiments actually show

**El Niño.** The probe learned to read the model’s *own predicted Pacific skin temperature*, averaged across saved forecast steps—not observed El Niño anomalies or a physical mechanism. Historical phase labels balanced the sample and chose the push direction (Section 2.3; Appendix A1).

Repeated steering at the final decoder changed the regional temperature by roughly **−4.5 to +4.7 K averaged over the 120-hour rollout**; the final-step response was larger, roughly **8–9 K**, after repeated pushes (Table 1; Appendix C3). These are substantial artificial perturbations, not evidence that a realistic climate event naturally changed that quickly.

A few random directions barely moved the target; that supports specificity relative to those directions, not proof that the probe found a unique mechanism. A simple surface-temperature input nudge produced relaxation and poor pattern agreement; it does not rule out better-designed, dynamically consistent or dose-matched input perturbations (Appendices C5–C6).

Agreement is scored mainly by **area-weighted pattern correlations**, which ignore amplitude, and regional **sign checks**, which ask only whether an area-average change points the expected way. Tropical agreement is often strong; some cloud, upper-air and extratropical responses are weak or wrong (Section 3.3; Tables C7–C8). A short forecast response can test resemblance to seasonal composites, **not establish seasonal teleconnections, their strength, or real-world causality**.

**Cyclone winds.** The wind probe had limited predictive skill. Simple additive, gated and distributed steering generally failed *pooled*; the paper attributes this partly to a moving storm versus geographically fixed, often remote probe weights. That is a plausible explanation, not a demonstrated exclusive cause; some basin-specific additive results improved (Sections 4.2.1–4.2.3; Table D2).

The trained adapter reduced pooled absolute wind error by **24% at 24 hours and 16% at 120 hours** in one configuration (Table D2). Statistical corrections often did as well or better; notably, linear correction beat the adapter in the North Atlantic and West Pacific, while the adapter had the advantage in the South Indian basin, not significantly (Table D9). A randomly initialized, parameter-matched adapter achieved comparable results and sometimes better ones; the claimed probe advantage is faster training, not superior final performance (Section 4.2.3; Table D7).

When the adapter strengthened winds, pressure often fell too, and its wind–pressure pairs were closer to an empirical relationship than wind-only corrections. That is **evidence of a particular coupling, not proof of full physical consistency** (Table D9). Against satellite winds, peak error improved but spatial correlation fell from **0.77 to 0.58**, with localized artifacts (Section 4.3).

### Internal inconsistencies and reporting problems

These are conflicts in the supplied text; some may reflect different samples or definitions, but the paper does not reconcile them.

- **Early-layer push:** Section 4.1.2 says “\|∆ONI\| ≤18.5K”; Table 1a reports “−27.72” K for `enc.0.5`.
- **Persistence:** Section 4.1.2 says the system will “relax back”; Appendix C3 says the response “does not decay” after an initial drop.
- **Calibration:** Figure 5 says calibrated for a “3 K shift”; Table 1b gives roughly “±4.63” K rollout-mean shifts. Table C3 says its calibration targets “3 K” at the final step but reports realized shifts around **4–6 K**.
- **Example direction:** Figure 5 describes a forecast “steered to an El Niño”; Figure C1 describes the same dated example as “steered towards La Niña.”
- **ENSO sample:** Table 1 says “validation and test splits”; Table C1 calls the matching experiment “test split.”
- **Intervals and values:** Table 1b gives Probe-LoRA “−0.30 [0.41, 0.20]” and reverses MERA interval endpoints; Table C4 gives “−0.30 [−0.40, −0.21]” and neutral MERA “0.00,” versus “±0.010” in Table 1b.
- **Sign scoring:** Section 3.3 specifies “six tropical, two extratropical” and an unscored proxy; Appendix C1 and Table C3 claim a “nine-region sign test.”
- **Pattern scores:** Section 4.1.4 gives input-control “r = −0.47” alongside water vapour; Table C7 assigns **−0.47** to skin temperature and **−0.50** to water vapour.
- **Response coverage:** Section 4.1.4 claims “across all phases and variables” observed dynamics are replicated; Tables C7–C8 show negative cloud or geopotential correlations and missed extratropical signs.
- **Wind steering:** Section 4.2.2 says measurable impact is “only” in East Pacific; Table 2 also reports **+0.10** skill in West Pacific. Section 5 says static methods have “S ≤0.03”; Table D2 reports **+0.16** for East Pacific vanilla at the same lead.
- **Storm name:** Section 4.2.3 calls the Figure 7 example “Hurricane Grace”; the caption calls it “Hurricane Florence.”
- **Adapter results:** Table D2 labels the operational adapter pooled skill “+0.24” at **24 h**; Table D7 reports “+0.21” for the apparently same configuration. Table D5’s headline North Atlantic result is “+0.38,” exceeding the abstract’s “up to 35% in individual basins.”
- **Pooled counts:** Table D2 lists basin counts totaling **369** at **24 h**, but “116” pooled; at **120 h**, basin counts total **137**, but pooled is “50.” The caption does not explain the discrepancy.
- **Satellite sample and errors:** Section 4.3 says “127” observations and MAE “12.0 to 10.2”; Figure 8 says “109” matched fields and “12.1…to 10.0.” Different subsets are possible, but not explained.
- **Time step:** Figure 8 calls “step 3” both “T + 24 h” and valid at the stated time; Section 2.1 defines **6-hour** steps, making the **24-hour** lead step **4**.
- **Probe metric:** Section 5 calls the ENSO score “R² ≥0.80”; Table B2 identifies its corresponding values as squared Pearson correlation “r²,” which is not generally the same as predictive R². Table B3 separately reports lower wind R² values.
- **Adapter size:** Equation 5 trains both matrices with shape **d × r**; for `dec.0.0`, Table A1 gives **d = 2,048**, yet Table D7 lists only **2,048** trainable weights for rank **2**. The stated formula implies **8,192**.
- **Case labels:** Appendix A5 assigns storm skill to “Case A” and Niño temperature change to “Case B”; Sections 2.3 and 3.3 define them the other way round.
- **Field correlation:** Appendix D’s introduction says “0.95 →0.91” for Probe-LoRA; Table D1 reports those endpoints but a paired change of “−0.034.” These may be separately aggregated statistics, but the distinction is not explained.
- **Version comparison:** Appendix D2 says “only the model weights and the input version changed”; Table D5 also changes the evaluated lead from **24 h** to **30 h**.

### Verdict

**Three decisive caveats:** large, repeated artificial pushes do not establish realistic seasonal causality; cyclone field artifacts undermine the broad consistency claim; and conflicting reporting makes headline numbers difficult to audit.

**Three strengths:** genuinely intervenes rather than only visualizing a probe; includes random, input and statistical controls; and checks independent satellite fields as well as scalar scores. The storm-grouped split and bootstrap are also sensible (Sections 2.3, 3.3).

# Story ideas

## Single-host podcast

**Title:** *Can We Reach Inside an AI Weather Forecast?*

**Question:** Does changing an AI’s internal signals reveal what it understands?

**Opening:** “A weather forecast is usually something we inspect after it comes out. What happens if we reach inside the forecast while it is being made?”

**Mental model:** A mixing desk with unlabeled sliders.

**Turn:** One slider changes Pacific temperatures in suggestive ways; another adjustment improves a storm’s headline wind speed but roughens its map.

**Payoff:** Internal experiments can expose useful behavior, but a convincing number is not the same as a physically trustworthy forecast. Build the episode around the two cases, controls, and the difference between a weather response and a seasonal claim (Sections 4.1–4.3).

## Standalone videos

### *Can You Change El Niño Inside a Computer?*

**Question:** Can researchers make a forecast act like a different El Niño phase?

**Opening:** “Imagine changing the Pacific without touching the map. Researchers tried it by changing signals inside a weather model.”

**Mental model:** A mixing desk; visualize a slider and a Pacific heat map.

**Turn:** The push is repeated and unusually large; the remote patterns are judged mostly by shape and direction.

**Payoff:** The model responds in suggestive ways, but this is not a seasonal forecast experiment (Table 1; Appendix C3; Section 3.3).

### *Why Did the Hurricane Look Stronger but Worse?*

**Question:** Can a better wind-speed number hide a worse storm map?

**Opening:** “A forecast can get the strongest wind closer to the satellite estimate. The rest of the storm can still look less like the satellite image.”

**Mental model:** Sharpening a blurry photograph until false edges appear; use a satellite-versus-forecast split screen.

**Turn:** The trained adjustment improves peak error but introduces spatial artifacts.

**Payoff:** Judge the whole field, not just its loudest number (Section 4.3).

### *Does the Fancy Fix Beat Simple Math?*

**Question:** Is changing the AI internally better than correcting its answer afterward?

**Opening:** “One fix reaches inside the weather model. Another simply adjusts the number it produces.”

**Mental model:** Repairing a scale versus correcting its reading; use a tabletop scale and scorecard.

**Turn:** Simple corrections often win on wind error; the internal fix also changes pressure, but can damage the wind map.

**Payoff:** The best method depends on whether you need a scalar estimate or a credible multivariable field (Table D9; Section 4.3).

## Vertical shorts

Each works independently:

- **“A weather slider?”** **Question:** Can you steer an AI forecast? **Opening:** “Researchers changed signals inside a weather model. The Pacific changed too.” **Model:** mixing desk. **Turn:** repeated, artificial pushes. **Payoff:** steering is a test, not climate control (Table 1; Appendix C3).
- **“A good number, a bad map”** **Question:** Can improving peak wind worsen a forecast? **Opening:** “The strongest wind got closer to the satellite estimate. The storm’s overall pattern got worse.” **Model:** over-sharpened photo. **Turn:** artifacts. **Payoff:** check the field (Section 4.3).
- **“The moving-target problem”** **Question:** Why was the storm hard to steer? **Opening:** “The storm moved. Many signals the probe selected stayed tied to locations.” **Model:** aiming at yesterday’s parking spot. **Turn:** selected signals often missed influential storm features. **Payoff:** the proposed explanation is plausible, not conclusive (Section 4.2.3; Appendix B1).
- **“Does random work too?”** **Question:** Did the probe make the storm fix better? **Opening:** “Researchers initialized one adjustment from a probe and another randomly. Both could improve the forecast.” **Model:** two starting positions in a race. **Turn:** the probe reportedly learned faster, not necessarily better. **Payoff:** compare against a real baseline (Section 4.2.3; Table D7).
- **“Same shape, wrong size?”** **Question:** What does matching a weather pattern mean? **Opening:** “Two maps can have similar shapes but very different strengths. This paper’s main pattern score won’t tell you that.” **Model:** loud and quiet versions of a song. **Turn:** correlation ignores amplitude. **Payoff:** resemblance is not a validated seasonal effect (Section 3.3).

