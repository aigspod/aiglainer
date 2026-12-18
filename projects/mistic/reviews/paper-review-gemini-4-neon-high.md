# JOB 1. PAPER REVIEW

## 1. The paper in three plain sentences
This paper tests whether “brain-surgery” tools from large language models—linear probes and four activation-editing methods, released in an open-source toolkit called MISTIC—can inspect and steer Microsoft’s Aurora AI weather model (Abstract, Sec. 1, 3). For a huge, stationary ocean pattern (El Niño in Aurora v1.5), a simple additive nudge at the last decoder block flips the phase and triggers recognizable tropical-Pacific weather shifts over five days (Sec. 4.1, Tables 1, C7–C8). For small, moving tropical cyclones (Aurora v1.0), linear probes and all static nudges fail completely, and only a trained low-rank adapter cuts wind errors while keeping wind and pressure physically linked—yet it still trails simple statistical fixes in major basins and corrupts fine-scale storm structure against satellite radar (Sec. 4.2–4.3, Tables 2, D2, D7, D9).

## 2. What it really shows about El Niño steering—and what it does not
- **A sledgehammer push, not a gentle nudge:** At the headline block (`dec.2.0`), vanilla steering injects $|\lambda|=300$ at *every* 6-hour step for 20 steps (120 h; Sec. 2.1, 4.1.2). That averages **±4.54 to ±4.67 K** over the rollout (Table 1b), accumulating at **0.42 K per 6 h** to **+8.3 / −8.7 / +8.4 K at T+120 h** (App. C3)—roughly **6–9×** the observed ERA5 Niño 3.4 composite (**+1.35 K / −0.93 K**, Table C6). Even the “3 K reversal” sweep hits **−5.61 / +5.49 K** at day 5 (Table C3).
- **What the probe actually learned:** The ridge probe is fitted on **Aurora’s own 5-day forecast** Niño 3.4 skin temperature (`skt`, 6-step mean across 331 training dates, 132.7M features; Sec. 2.3, App. A1–A3), not observations. Because Aurora’s tokens sit on a fixed lat–lon grid across 4 vertical levels (Table A2), the dense weights spill far beyond Niño 3.4: only **11–15%** of squared weight norm sits in Niño 3.4, **41–45%** spans the broader tropical Pacific including the SPCZ and Maritime Continent, and **49–63%** sits in the three *atmospheric* latent levels (App. B1, Fig. B1). Steering therefore directly injects correlated multi-region, multi-level anomalies—not a pure equatorial SST forcing.
- **Weak controls:** The random-direction control (`dec.2.0`, $|\lambda|=100$, shift ≤0.009 K vs ±1.53 K; App. C5, Table C1) proves random kicks do nothing, not that the probe acts purely through SST dynamics. The input-perturbation control (App. C6, C8, Table C7) drops a sharp, static **±0.5 to ±3 K** box onto initial `skt` alone and lets Aurora run unforced; Aurora rejects the discontinuity (a +3 K push *cools* Niño 3.4 by **0.17 K**, slope **−0.064 K/K**; tropical Pacific `tcwv` $r=-0.50/-0.19$, 1/6 tropical signs). Comparing a one-shot, sharp-edged surface shock against a smooth, 20-step multi-level latent push is apples-to-oranges.
- **Forgiving scoring and 5-day limits:** Teleconnections are scored with amplitude-invariant $\cos\phi$-weighted correlations over the **tropical Pacific only** ($20^\circ\text{S}$–$20^\circ\text{N}$, $120^\circ$–$280^\circ\text{E}$; global correlations are much lower, e.g., `msl` **+0.36** vs **+0.91**, `z500` **+0.21**, Fig. C10, C12) plus sign-only checks on 8 regions (SE US excluded because even ERA5 El Niño had the wrong sign, **−0.05**, Table C6). Surface tropical fields look strong (`tcwv` $r=+0.88/+0.75$, 6/6 signs; Table C7), but **total cloud cover fails on La Niña** ($r=-0.05$ to $+0.04$, Tables C7–C8), **mid/upper air is weak or inverted** (`z500` $r=-0.30$ in El Niño→La Niña, $+0.24$ in La Niña→El Niño, Table C8), and extratropical signs score only **1/2** in four of six tests (Tables C7–C8). A 5-day atmospheric burst cannot validate seasonal Rossby-wave teleconnections.

## 3. What it really shows about tropical-cyclone winds
- **Why probing and static steering failed:** Sparse ElasticNet probes barely read peak 10 m wind in Aurora v1.0 (block-mean $r^2=0.17$–$0.21$, Table B2; $R^2=0.12$–$0.16$, Table B3; RMSE **4.92–5.03 m s⁻¹**, Table 2) and do worse in v1.5 ($r^2=0.13$–$0.14$ at `dec.0.0`, Table D5). All static interventions fail at `dec.0.0` (T+24 h pooled skill $S$: Vanilla **−0.00**, MERA **−0.08**, Multi-layer **+0.00**, Random **−0.01**; Table D2). Cause: storms move **7°–12°** across fixed lat–lon tokens over 5 days (Sec. 4.2.3), so basin probes scatter weights globally (only **13%** inside EP, **26%** inside NI; App. B1) and share **0 of 380 (NA) and 0 of 228 (EP)** neurons with true output gradients at `dec.0.0` (median gradient rank **42–47%**, indistinguishable from random 50%; Table D6).
- **Probe-LoRA vs. simple baselines and random LoRA:** Trained Probe-LoRA improves peak wind in 5/6 basins (NI $= -0.03$, Table D9a), but simple scalar **MOS** and **Empirical QM** beat it decisively in the North Atlantic (**0.42 / 0.43 vs 0.19**) and West Pacific (**0.37 / 0.39 vs 0.16**; paired gap **−0.21**, 95% CIs < 0; Table D9a), tying elsewhere except South Indian where scalar methods fail ($S\le 0.00$ vs **0.10**). Worse, in App. D3 (Table D7), a parameter-matched **randomly initialized Standard LoRA** ties headline Probe-LoRA (**+0.25 vs +0.25** at 24 h) and **beats operational Probe-LoRA** (**+0.27 vs +0.21** at 24 h; **+0.23 vs +0.15** at 120 h). The probe only speeds early K=1 convergence (Fig. D2).
- **Wind–pressure coupling:** Unlike univariate scalar fixes (which leave pressure untouched), Probe-LoRA deepens central pressure in **71–86%** of intensified steps ($\partial P/\partial V = -0.16$ to $-0.92\text{ hPa (m s}^{-1})^{-1}$) and halves distance from the empirical Atkinson–Holliday curve (**4.0–8.9** vs **10.6–19.0 m s⁻¹** for Weibull QM; paired gap **5.7–10.2 m s⁻¹**, Table D9b).
- **Satellite (SAR) reality check:** Against Cyclobs SAR winds, Probe-LoRA lowers peak MAE (**12.0 → 10.2 m s⁻¹**, Sec. 4.3), **but** adds high-frequency patch-seam noise (pixel-gradient ratio jumps **1.30–1.38**, Table D1), its wind increments slightly anti-correlate with true SAR residuals (**−0.01 / −0.02**), and spatial pattern correlation plunges from **0.77 to 0.58** (Sec. 4.3). Fine-tuning directly on 2D SAR fields fails to fix it (median ACC **0.49 vs 0.50**, App. D4, Table D8).

## 4. Internal inconsistencies
1. **Future dates & AI tool version:** Page 1 reads `arXiv:2612.16160v2 [cs.LG] 16 Dec 2026` (plus 2026 arXiv refs like `2611.07071`), and Page 24 cites `"Claude Code (Opus v5.3)"`.
2. **Swapped Case A/B definitions:** Sec. 1 (p. 4) defines Case A = ENSO and Case B = TC wind; App. A5 (p. 28) writes `"For Case A, storms are resampled..."` and `"For Case B, ∆skt is the difference in Niño 3.4..."`.
3. **Wrong storm name:** Sec. 4.2.3 (p. 19) cites `"Figures 7(c, d) for Hurricane Grace"`, while Fig. 7 (p. 20), Fig. 8, and Fig. D1 all show `"Hurricane Florence"` (`2018-09-12`).
4. **Opposite ENSO steering sign in Fig. 5:** Sec. 4.1.2 (p. 14) and Fig. C1 (p. 35) say the `2024-01-04` showcase is `"steered towards La Niña"` (`"cooling"`), whereas Fig. 5 caption (p. 15) says `"steered to an El Niño event... The warming response"`.
5. **Contradictory relaxation claim:** Sec. 4.1.2 (p. 13) says stopping ENSO steering causes `"smooth relaxation over the following steps"`, whereas App. C3 (p. 37) says `"once steering is stopped the response does not decay... showing almost no decay after the initial drop"`.
6. **Wrong inequality for encoder shifts:** Sec. 4.1.2 (p. 13) says `enc.0.0` and `enc.0.5` give `|∆ONI| ≤ 18.5K`, whereas Table 1a (p. 14) shows **18.50 K is the minimum** (values reach **−27.72 K**).
7. **Broken numbers/CIs in Table 1b:** Probe-LoRA El Niño reads `−0.30 [0.41, 0.20]` (dropped signs/reversed bounds vs Table C4 `−0.30 [−0.40, −0.21]`); MERA Neutral reads `±0.010 [0.010, 0.009]` vs Table C4 `0.00 [0.00, 0.00]`.
8. **Conflicting operational Probe-LoRA, MERA, and multi-layer skills:** Abstract, Sec. 4.2.3, Table 2(iii), and Table D2 report operational Probe-LoRA pooled skill **`+0.24`** (24 h) / **`+0.16`** (120 h), while Table D7 (p. 56)—with identical per-basin skills—reports **`+0.21`** / **`+0.15`**. MERA is **`−0.08`** (Sec. 4.2.3, Table D2) vs **`−0.06`** (Table 2); Multi-layer is **`≈0.00`** vs **`−0.02`**. Sec. 4.2.3 also mis-cites `Table B2(i)`, `Table B2(ii)`, `Table D2(iii)` (actually Table 2).
9. **Random-LoRA spin:** Sec. 4.2.3 (p. 19) claims Probe-LoRA and random LoRA `"achieve similar skill (results agree within CI)"`, omitting that random LoRA outperforms operational Probe-LoRA at both 24 h (**+0.27 vs +0.21**) and 120 h (**+0.23 vs +0.15**, CIs meeting only at 0.18; Table D7).
10. **SAR counts & MAE drift:** Sec. 2.3/4.3 give **`127`** SAR observations and MAE **`12.0 → 10.2 m s⁻¹`**; Fig. 8c gives **`n = 109`** and **`12.1 → 10.0`**; App. D4 gives **`n = 121`** and **`12.0 → 8.7`**.
11. **Input-control `tcwv` correlation:** Sec. 4.1.4 (p. 16) cites `r = −0.47` for `tcwv`, which is `skt`; `tcwv` is **`−0.50` / `−0.19`** (Fig. 6, Table C7).
12. **Region/variable counts & sample totals:** Sec. 3.3/Table C6/C8 score **8 regions** and **11 variables**, while App. C1/Table C3 score **`nine` sign tests** and **`twelve` variables**. Table D2’s `n storm-steps` sum to **369** (24 h) and **137** (120 h), yet its `Pooled` column lists **116** and **50**. App. D text (p. 44) says `"HRES analysis"` while Table D1 caption says `"ERA5"`. Acknowledgments (p. 25) thank NOAA 20th Century Reanalysis V3 (unused in text) and repeat one fellowship twice; Sec. 2.2 has a find-replace bug (`"volumetric soil water of the top backbone blocks"`).

## 5. Verdict: three biggest caveats & three strongest contributions
**Three caveats that change the verdict:**
1. *ENSO steering is an oversized, multi-level push, not a clean causal test:* Driving ±8.5 K over 5 days with a global dense probe against a strawman surface-box control overstates how cleanly Aurora’s internal physics was isolated—especially with weak upper-air (`z500`) and broken La Niña cloud responses.
2. *In cyclones, the “probe” adds no final accuracy and the fix breaks storm shape:* Random-init LoRA beats operational Probe-LoRA (Table D7), scalar MOS/EQM beat it in NA/WP (Table D9a), and SAR correlation crashes from 0.77 to 0.58 (Sec. 4.3).
3. *Single architecture plus manuscript sloppiness:* Every mechanism depends on Aurora’s fixed lat–lon grid (untested on GraphCast/AIFS), and heavy numerical/editing errors require careful cleanup before peer-reviewed acceptance.

**Three strongest contributions:**
1. *Diagnostic honesty on why linear probing fails for moving extremes:* Linking fixed-grid tokens, globally scattered probe weights, and zero overlap with true output gradients (Table D6) is a genuinely useful negative result.
2. *Framing internal vs. scalar bias correction around physical balance:* Showing that a tiny 2k–8k-parameter latent edit couples wind and central pressure (halving Atkinson–Holliday error; Table D9b) clarifies why latent interventions matter even when scalar MAE lags.
3. *Independent SAR verification and open tooling:* Stress-testing against high-res satellite winds—and openly reporting the patch-seam failure—plus releasing MISTIC and checking Aurora v1.0 vs v1.5 sets a solid benchmark for the field.

---

# JOB 2. STORY IDEAS

## 20-Minute Single-Host Podcast
- **Title:** *Brain Surgery on an AI Weather Model*
- **Question:** Can we reach inside an AI weather model, check if it actually understands atmospheric physics, and fix its blind spots without retraining it?
- **Opening:** Weather AI models like Microsoft’s Aurora beat traditional physics simulations on global benchmarks—yet nobody can open the hood and read their equations. A new study borrows “brain-surgery” tools from chatbots to flip El Niño on demand and beef up underpredicted hurricanes inside Aurora’s hidden layers. The surprise isn’t just what worked—it’s what broke when they checked the receipts.
- **Everyday mental model:** Adjusting a mixing board inside a studio versus slapping a bass boost on the finished MP3—one changes how the whole band plays together, the other only edits one dial at the end.
- **Turn:** The same simple slider that flips El Niño collapses completely on hurricanes (missing the real storm neurons 0 out of 380 times), a trained hurricane patch works *better* when initialized randomly than from the probe, and satellite radar catches blocky artifacts in the storm’s eye.
- **Payoff:** Internal editing can already test whether an AI links ocean heat to tropical winds—and keep hurricane wind and pressure coupled—but it is a diagnostic microscope today, not an operational fix yet.

---

## Three Standalone 5-Minute Videos

### Video 1 — Detective Experiment (Visual world: Glowing grid-globe & dark-room dimmer switchboard)
- **Title:** *Can You Flip El Niño Inside an AI’s Brain?*
- **Question:** If you dial El Niño backwards inside an AI weather model, does the rest of the Pacific obey physics?
- **Opening:** Paint a hot patch onto the Pacific in an AI weather forecast, and the model actually *cools* it down—it knows you cheated. So researchers stopped editing the map and tried turning a dial buried inside Aurora’s neural network instead. Five days later, the trade winds reversed, rain shifted across the ocean, and El Niño turned into La Niña.
- **Everyday mental model:** Holding a lighter under a thermostat makes the AC blast back; turning the thermostat’s internal setting gets the whole house to change together.
- **Turn:** Look closely at the dial, though: they had to push it every six hours until the ocean swung by 8.5°C—six times a real El Niño—using weights scattered beyond the Niño box, while clouds broke for La Niña and high-altitude patterns barely followed in five days.
- **Payoff:** We caught genuine tropical wind-and-rain coupling wired inside a black-box forecast—but pushing a 5-day model hard is a clever lab test, not a realistic climate switch.

### Video 2 — Engineering Autopsy (Visual world: Moving storm radar over a fixed chessboard with glowing pins)
- **Title:** *Why Simple AI Controls Fail on Hurricanes*
- **Question:** Why does a steering trick that flips an ocean-wide climate pattern fail completely on a hurricane?
- **Opening:** Turn one knob inside an AI weather model and you can reverse El Niño across thousands of kilometers. Try the exact same knob to strengthen weak hurricane forecasts, and you get zero improvement—no better than adding random static. The failure reveals a quirk in how AI weather models see the Earth.
- **Everyday mental model:** Trying to spotlight a sprinter by taping a flashlight to one seat in the stadium—by the time the runner crosses the field, the beam is lighting up empty turf.
- **Turn:** Aurora’s memory tiles are bolted to fixed latitude and longitude, while a hurricane slides 7 to 12 degrees in five days; when the authors checked which neurons the detector grabbed, **zero out of 380** matched the neurons actually driving the storm’s wind.
- **Payoff:** AI interpretability isn’t one-size-fits-all: big, parked weather patterns sit neatly on straight lines inside a model, while small, sprinting storms demand tools that move with the weather.

### Video 3 — Tradeoff Story (Visual world: Split-screen wind/pressure gauge vs. crisp satellite radar & grainy AI storm eye)
- **Title:** *Fixing Weak AI Hurricanes Without Breaking Physics*
- **Question:** When an AI underpredicts hurricane winds, is it better to fix the final number or patch the model’s brain?
- **Opening:** AI weather models routinely soften the fiercest hurricanes, inheriting blurry training data. Forecasters can easily crank the final wind number up with basic statistics—except that leaves the storm’s air pressure untouched, creating a hurricane physics says cannot exist. So researchers tried a tiny internal patch inside Aurora instead.
- **Everyday mental model:** Photoshoping bigger muscles onto a weightlifter without bending the barbell versus actually making the lifter stronger so the bar bends too.
- **Turn:** The internal patch drops central pressure in 71–86% of strengthened storms, cutting wind–pressure physics errors in half—but simple statistics still win on wind accuracy in the Atlantic and West Pacific, a random starting patch actually outperforms the probe-guided one, and satellite radar catches blocky artifacts tearing up the eyewall’s shape (correlation drops 0.77 → 0.58).
- **Payoff:** Editing inside the network buys physical consistency that number-tweaking can’t—but until patches train on real high-res storm shapes, they trade one kind of error for another.

---

## Five Vertical Shorts (45–60 s)

1. **Title:** *Why Poking an AI Weather Map Backfires*
   - **Question:** What happens if you artificially heat the Pacific by 3°C in an AI forecast?
   - **Opening:** Researchers tried forcing El Niño inside Microsoft’s AI weather model by making the tropical Pacific 3°C hotter on day one. Instead of triggering El Niño, the model cooled the patch down by 0.17°C and reversed the weather pattern.
   - **Mental model:** Putting an ice cube on a car’s thermometer doesn’t make it snow—the system fights the fake reading.
   - **Turn:** Editing the model’s *internal* memory instead kept the warming alive and flipped tropical winds and rain—though it took repeated pushes every six hours.
   - **Payoff:** AI weather models reject crude map edits, which is why scientists are testing internal controls to probe what they learned.

2. **Title:** *Zero Out of 380: When an AI Detector Misses the Storm*
   - **Question:** If a linear detector tries to find a hurricane inside an AI, where does it actually look?
   - **Opening:** Scientists tried to locate the “hurricane wind” neurons inside Microsoft’s Aurora weather AI. When they checked those neurons against the ones actually controlling the storm’s peak wind, the overlap was zero out of 380.
   - **Mental model:** Guessing a storm’s strength by staring at clouds on the other side of the ocean instead of the eyewall.
   - **Turn:** Because the storm moves across fixed map tiles, the simple detector latched onto scattered background clues across the globe instead of the spinning vortex.
   - **Payoff:** A detector that guesses a number decently can still point at the completely wrong parts of a neural network.

3. **Title:** *How Easy Hurricane Fixes Break Physics*
   - **Question:** What’s wrong with just adding a few meters per second to a weak AI hurricane forecast?
   - **Opening:** AI weather models underpredict extreme hurricane winds, and simple math fixes can slash that error by up to 43%. So why bother with complicated neural-network edits?
   - **Mental model:** Turning up the speedometer needle with your finger while the engine stays in first gear.
   - **Turn:** Fixing only the wind leaves the storm’s central air pressure unchanged; patching inside Aurora dropped pressure alongside wind in 71–86% of cases, cutting wind–pressure mismatch in half.
   - **Payoff:** Better single numbers don’t automatically mean a physically believable storm.

4. **Title:** *Satellite Radar Caught an AI Storm Patch Cheating*
   - **Question:** Does an AI hurricane fix look real from space?
   - **Opening:** A tiny neural-network patch cut Aurora’s peak hurricane wind error from 12 to 10 m/s against satellite radar. Then the researchers zoomed in on the actual storm eye.
   - **Mental model:** Cranking up the contrast on a blurry photo—the brightest pixel hits the right number, but the picture turns blocky.
   - **Turn:** Spatial match with real radar plunged from 0.77 to 0.58 as blocky grid seams appeared, and even fine-tuning on radar maps couldn’t erase them.
   - **Payoff:** Checking peak wind alone hides structural damage—you have to verify the whole 2D storm against real observations.

5. **Title:** *The Appendix Twist: Random Beat the Fancy AI Setup*
   - **Question:** Did finding hurricane neurons first actually help train a better AI hurricane patch?
   - **Opening:** The headline tool in a new AI weather paper is called Probe-LoRA—using a neural detector to aim a tiny hurricane-fixing patch. Buried in Appendix D, the authors ran a blunt sanity check: start the patch from random numbers instead.
   - **Mental model:** Spending hours drawing a treasure map, only for a blindfolded friend to find more gold faster.
   - **Turn:** On the operational 5-day hurricane test, the random-start patch actually *beat* the probe-guided one—skill +0.23 versus +0.15—showing the detector only sped up early training, not final accuracy.
   - **Payoff:** Always read the appendix controls: the simplest baseline often tells the real story.
