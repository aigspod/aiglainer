## Paper review

Aurora, an AI weather model, contains signals that let researchers read and change its forecast of equatorial Pacific warmth. Pushing those signals makes several forecast maps resemble familiar El Niño and La Niña patterns. A trained adjustment makes peak cyclone winds more accurate while making the satellite-checked wind maps worse. (§§4.1–4.3)

### El Niño steering

The probe learns from **Aurora’s own forecast**: it reads the average internal activity at six saved times to recover the average Pacific box skin temperature at those same times. The observed three-month Oceanic Niño Index labels the starting phase. The headline push is repeated every six hours through hour 120, producing rollout-mean shifts of −4.54 K from El Niño and +4.67 K from La Niña. Continuous steering reaches roughly 8–9 K at hour 120. This is a large imposed change. (§2.3, App. A1/C3, Table 1)

At equal strength, random directions moved the index by at most 0.009 K versus about 1.53 K for the probe direction. That establishes specificity against sampled random directions. A ±3 K skin-temperature nudge to the starting inputs fared poorly. That rejects this particular isolated surface edit as an equivalent control. Repeated internal forcing and a balanced, sustained input perturbation remain untested head-to-head. (Apps. C5–C6, Table C7)

The scores compare the shapes of day-five change maps with season-adjusted ERA5 phase-minus-neutral composites, using area-weighted tropical-Pacific correlations and regional sign checks. Moisture correlations were +0.88/+0.75, with 6/6 tropical signs in each phase. Extratropical agreement was weaker and some upper-air patterns missed. This demonstrates a short-run response inside Aurora. Seasonal timing, magnitudes, persistence and real-world causality remain open. (§3.3, Tables C7–C8)

### Cyclone winds

Plain addition and spreading it across layers barely helped pooled error, and contribution gating worsened it. The probe reads a moving peak through mostly fixed, often remote map locations. Its strongest weights barely overlap the locations the output is sensitive to. That explains why reading wind and controlling wind can come apart. (§§4.2.1–4.2.3, App. B1, Tables D2/D6)

The trained adapter cut pooled absolute error by 24% at 24 hours and 16% at 120 hours in Table D2. Constant offsets, linear calibration and quantile maps were competitive. Linear calibration clearly beat the adapter in the North Atlantic and West Pacific. A matched random start tied the short-training adapter and beat the rollout-trained adapter on point estimates. Probe initialization mainly helped convergence. (Tables D2/D7/D9, Fig. D2)

Pressure fell in 71–86% of qualifying wind increases, and corrected pairs sat closer to an empirical wind–pressure curve than scalar corrections. Satellite peak error fell from 12.0 to 10.2 m/s, while spatial correlation fell from 0.77 to 0.58 and small-scale artifacts appeared. The pressure result supports one physical relationship. The satellite result directly limits the abstract’s consistency claim. (Table D9, §4.3)

### Internal audit

Quotation pairs below include direct conflicts and results whose scopes the manuscript leaves unclear.

- **Label and fit.** §3.3 calls the response “∆ONI”; App. A1 says the target is “skin temperature of the model’s own forecast.” §4.1.1 says “independent of the predicted ENSO phase”; Table B2 gives final-block squared correlations of “0.38” for El Niño and “0.80” for neutral. §5’s “R² ≥0.80” refers to pooled results labeled “Squared Pearson correlation” in Table B2, a different metric.
- **Dose, sample, showcase.** §4.1.2 calls Figure 5 “same as in Table 1,” whose dose is “|λ| = 300”; Figure 5 says “calibrated … to achieve a 3 K shift.” Table 1 says “validation and test splits,” Table C1 “on the test split,” and §4.1.3 “all samples in the test set.” Figure 5 calls the 2024-01-04 example a “warming response”; Figure C1 gives the same date and “equatorial cooling.”
- **Magnitude and intervals.** §4.1.2 gives “|∆ONI| ≤18.5K” for the early blocks; Table 1a has “−27.72.” §4.1.3 says “exact shift of ±4.6 K”; Table 1b gives “−4.54” and “+4.67.” Table 1b’s LoRA interval “[0.41, 0.20]” becomes “[−0.40, −0.21]” in Table C4. Its positive MERA interval “[+0.010, +0.009]” runs backward, and neutral “±0.010” becomes “0.00” in Table C4.
- **Persistence and controls.** §4.1.2 says “more smooth relaxation”; App. C3 says “almost no decay after the initial drop.” Table C1 prints random sign accuracy “100% / 19%”; App. C5 calls the negative-dose drift “wrong for −100.” §4.1.4 gives moisture-control “r = −0.47” and steering “λ = +300”; Figure 6 gives moisture “−0.50, −0.19” and “λ = ±300.” Table C7 assigns “−0.47” to skin temperature.
- **Scoring and tuning.** Table C3 says “of nine” and “Scorers identical”; Table C6 says “eight scoreable regions.” Table C3 averages “twelve scored variables”; Table C8 lists eleven. §4.1.3 claims smoothness “across predicted variables”; Table C3 reports only “skt.” §4.1.1 says LoRA was “optimized across the 20-step rollout”; App. C4 says “loss solely at T + 120 h.” Sparse multilayer agreement is “within 3%” in C4 and “within 5%” in C7.
- **Wind failures and example.** §4.2.2 says “only … EP”; Table 2 also gives West Pacific “+0.10.” §5 says “S ≤0.03”; Table D2 has East Pacific vanilla “+0.16,” alongside near-zero pooled skill. §4.2.3 gives MERA “−0.08” and multilayer “≈0.00”; Table 2 gives headline medians “−0.06” and “−0.02.” The text names “Hurricane Grace”; Figure 7 names “Hurricane Florence.”
- **Adapter variants, counts and version.** Abstract “24% pooled and up to 35%” matches Table D2; Table D7’s same operational decoder basin rows pool to “+0.21” and “+0.15,” versus D2’s “+0.24” and “+0.16.” D2’s “n storm-steps” basin counts sum to 369/137, while pooled cells say 116/50. D7 lists “2,048 … 8,192” weights; Eq. 5 trains both factors, and Table A1’s “2048” channels imply four times those counts. App. D2 says “only the model weights and the input version changed”; Table D5 compares “T + 24 h (v1.0)” with “T + 30 h (v1.5).”
- **Satellite and field checks.** §2.3 says “127” and “CylcObs”; Fig. 8 says “109” and “Cyclobs,” with MAE “12.1” to “10.0.” §4.3 gives “127” and “12.0 to 10.2”; App. D4 gives “121 hits” on its tuning comparison. The subsets need explicit reconciliation. App. D4 says “test results change within noise”; Table D8’s North and South Indian intervals exclude zero. Appendix D says “HRES analysis”; Table D1 says “ERA5.”
- **Swapped labels and references.** App. A5 assigns “Case A” to storm bootstrapping and “Case B” to “∆skt”; §3.3 assigns them the other way around. §4.2.2 points vanilla skill to “Table B2(ii),” which reports “Wind r²”; the skill is in Table 2(ii). §4.1.4 sends the composite recipe to “Section 2.3”; it is in §3.3.

**Biggest caveats.** The climate test uses a large repeated push and judges short-run resemblance. Cyclones are scored around observed tracks, and better peaks coexist with worse maps. The matched random start undercuts the claim that discovering the probe direction drives the wind improvement. (§§3.3, 4.3, Apps. C3/D3)

**Strongest features.** Episode- and storm-grouped holdouts. An internal intervention tested against multiple fields and explicit controls. A satellite check that exposes a failure the headline metric hides. (§§2.3, 4.1.4, 4.3)

## Story ideas

### Single-host podcast · 20 minutes

**When Is a Weather Forecast Really Fixed?**  
**Question** What counts as fixing an AI forecast? **Open** “Imagine a hurricane forecast that finally gets the strongest wind closer to right. Now imagine the wind map getting worse.” **Mental model** A dashboard gauge versus the machine behind it. **Turn** Start with the Pacific experiment, where editing inside the model moves several maps together. Follow the moving storm and bring the satellite in as the final witness. **Payoff** A fix depends on which part of the forecast people need to trust. (§§4.1–4.3)

### Standalone videos · about five minutes each

- **Can You Flip El Niño Inside a Forecast?** **Question** Does changing Pacific warmth inside the model move weather elsewhere? **Open** “Put your finger on the equatorial Pacific. We’ll change one forecast here and watch what happens far away.” **Mental model** A tabletop experiment with paired paper maps. **Turn** Reveal the moisture maps from the internal push and the surface nudge. **Payoff** The internal push produces a recognizable short-run moisture pattern. (§4.1.4, Fig. 6)
- **Why the Hurricane Slips Past the Fix** **Question** Why did the simple wind edit fail? **Open** “Put a sticker where you think the strongest winds will be. Now slide the hurricane across the map.” **Mental model** A toy storm sliding over a taped floor grid. **Turn** Reveal that the readout draws on scattered locations across the grid. **Payoff** Clues to a moving storm’s strength can be poor places to change it. (§4.2.3, App. B1)
- **The Hurricane Map the Satellite Disagreed With** **Question** Did the better peak wind produce a better map? **Open** “Here are two forecasts of the same hurricane. Which would you pick if I showed you only their strongest gust-free wind estimate?” **Mental model** A newsroom photo desk judging a whole image after seeing its brightest pixel. **Turn** Reveal the satellite swath and score the whole pattern. **Payoff** Peak accuracy improved while map agreement fell. (§4.3, Fig. 8)

### Vertical shorts

- **Reading the Forecast’s Mind?** **Question** What did the probe learn? **Open** “The researchers gave it an answer key. The answers came from Aurora.” **Model** An answer key. **Turn** Reveal the source of the labels. **Payoff** It reads the model’s forecast signal. (§2.3)
- **The Random Push Test** **Question** Would any push work? **Open** “Push the forecast in a random direction. Watch the Pacific thermometer barely move.” **Model** Arrows on a dial. **Turn** Swap in the learned direction at equal strength. **Payoff** Direction mattered in this test. (App. C5)
- **The Pressure Gauge Moved Too** **Question** Did pressure respond when winds rose? **Open** “The wind number goes up. Watch the pressure gauge.” **Model** Paired gauges. **Turn** Show the scalar edit’s stationary pressure gauge. **Payoff** The internal edit often deepened pressure as winds strengthened. (Table D9)
- **A Head Start in Weather School** **Question** Did the probe make the adapter better? **Open** “Give one student a hint and the other a blank page. Then compare their practice and final scores.” **Model** A practice race. **Turn** Reveal the randomly initialized adapter’s competitive finish. **Payoff** The clearer advantage was faster learning. (Fig. D2, Table D7)
- **A Week Is Short for El Niño** **Question** What does the short forecast establish? **Open** “The forecast map looks familiar. Now check the calendar.” **Model** A snapshot beside a seasonal album. **Turn** Reveal the seasonal reference. **Payoff** A familiar shape offers limited evidence about how the response develops over a season. (§3.3)