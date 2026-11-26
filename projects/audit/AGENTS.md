# audit

*Auditing Learned Dynamics in Weather Models*, Skylar Gu (Mila, McGill University) and Christina Last (Haziel).
NeurIPS 2026 workshop "Interpretability for Discovery". arXiv:2611.25119v1 [cs.LG], 18 Nov 2026.
[arxiv.org/abs/2611.25119](https://arxiv.org/abs/2611.25119). Code and pre-registration:
[github.com/Skylar-gu/causal-interp-climate](https://github.com/Skylar-gu/causal-interp-climate). These pieces are
unofficial and not made by the authors. Layout and commit rules are in [../AGENTS.md](../AGENTS.md).

**An aigs pod extra** (like epiplexity and WeatherDreamer) unless the owner says it is a journal-club paper: no "/mull/",
"journal club", "before the meeting" or "see you at the desk" in HUDs, cards, endings, descriptions or narration. HUD
`audit  ·  an explainer`. End on questions "to think about". Predecessor on the desk: MacMillan & Ouellette 2025
(arXiv:2512.24440, the GraphCast SAE this paper reuses), feed episodes 18-19; we may say "an earlier paper found..."
House audio: `duck_db` 8-10, `duck_ramp` about 1.2, a 1.5-2.5 s fade at the end. Podcast pacing: see pods/AGENTS.md.

| kind | what |
|---|---|
| `videos/` | two explainers (see videos/AGENTS.md) |
| `pods/` | `episode`, a single-host episode (feed episode 31) |
| `shorts/` | five 9:16 shorts |
| `data/` | `fig4_mslp.json`, `fig2a.json` (vector data, `extract_paper.py`), `ours_checks.json` (`lab/check_tables.py`); `data/figs/` page renders and Fig. 3 (not in git) |

## The paper in one breath

GraphCast (DeepMind; Lam et al. 2023) forecasts the global atmosphere 6 h at a time and feeds its own output back in
(autoregressive). Inside, it passes messages on a **mesh**: an icosahedron refined six times, 40,962 nodes, with the
edges of every refinement level kept (the "multimesh"). An earlier paper (MacMillan & Ouellette 2025) trained a
**sparse autoencoder (SAE)** on the 512-number state at each mesh node after layer 8 and found features tied to
cyclones, seasons, day/night, and some locked to the mesh. This paper asks two questions: (1) does a feature have to
mean something physical to matter for skill? (2) can physically associated features (convection, low-level
vorticity) be used as levers on a known failure, GraphCast's **under-deepening of rapidly intensifying tropical
cyclones**? Answers: (1) no: zeroing one mesh-locked feature (2954) adds 1.50 m (19 %) to global 500 hPa height
error at +48 h; (2) partly: removing the storm-time excess of either feature weakens forecast deepening; amplifying
them can cut central-pressure error, but the best strength is storm-dependent, and with the strength chosen fairly
(leave-one-out) convection loses to doing nothing, vorticity roughly ties a simple bias correction.

## Numbers (section / table noted; checked against the text)

- **Setup (§2):** operational 0.25°, 37-level GraphCast; layer-8 mesh-node state (512-d, 40,962 nodes) recorded every
  6 h, 2007-2018, **teacher-forced** with ERA5 (each step's input is ERA5, not the model's own output). Pretrained
  layer-8 SAE from MacMillan & Ouellette. ERA5 is a reanalysis (a model + past observations), not a forecast.
- **Labels (§2, App. A):** A_{f,m} = mean standardized anomaly of field m where feature f fires, over 24 independent
  reanalysis windows. Text says eight ERA5 fields; **App. A: the calibrated labels used for the interventions use
  four** (850 hPa relative vorticity, 600 hPa specific humidity, mid-tropospheric ascent, deep-layer shear). Null:
  127 rigid longitude rotations, empirical p-values, Benjamini-Hochberg FDR q = 0.05, plus a separation test against
  the runner-up field (> 95 % of null separations). On a null dataset the procedure labels 2.7 % of features. Labels
  are statistical associations, "do not imply that a feature activation is an estimator of the corresponding field".
- **Grid-locked (§2, §3.1, App. C):** rotate the atmospheric input by 45, 90, 135, 180, 270° of longitude; s_f =
  corr(rotated, stays) − corr(rotated, follows); grid-locked if s_f ≥ 0.5 at all five; **six features** qualify.
  Ablation = **set to zero** at every step of a +48 h rollout, six initial conditions ~2 months apart in **2020**
  (the paper calls this outside GraphCast's training period; but §2's "operational 0.25°, 37-level GraphCast" is ambiguous:
  DeepMind's operational model is 13-level, fine-tuned on HRES 2016-2021, so don't lean on it). Matched control: a non-grid-locked feature matched on spatial coverage and
  mesh connectivity; d = RMSE(feature ablated) − RMSE(control ablated).
  - 2954 (score 0.84): **+1.50 m z500 (19 % of baseline)** in Fig. 1 and §3.1; **Fig. 6 says "global mean +1.98 m"** for
    the same ablation. Unexplained (perhaps a map mean vs a global RMSE). Fig. 1's comparison: land-locked 3404 +0.00 m,
    vorticity 3316 +0.01 m globally (but a strong local effect).
  - Fig. 6 global means: 2954 +1.98, 2075 +0.07, 407 +0.26, 2585 +0.36, 2989 +0.17, 3535 −0.09 m. Only 2954 matters.
  - Fig. 5 (% of baseline vs control, +48 h): 2954 hurts **z500 ≈ +19 % and MSLP ≈ +25 %**, T850, T2m, u850, v850 only
    ≈ +1-2 %, q700 ≈ 0. **2585: T850 ≈ −11 %, T2m ≈ −5 %** (ablating it does *better* than ablating its control, or the
    control hurts temperature): not discussed in the paper.
  - **Footprints (Figs. 5-6): the mesh shows through.** 2075 and 2585 fire on whole **triangles** (faces of a coarse
    icosahedron); 407 and 2989 on isolated **dots** in a regular pattern; **two** features, 2954 and 3535, on fine
    **lattices of dots** covering the globe (3535's is denser, and its removal does nothing: −0.09 m). Describe what the crops show; our reading of *why* (below) is labelled ours.
- **Intervention (§2, Eq. 1, App. B):** f′ = f + (α − 1)·max(f − f_normal, 0). α = 1 unchanged, α = 0 removes the
  excess above the storm-free normal, α > 1 amplifies. f_normal = typical activation on storm-free analogue dates at
  the same place and time of year. Applied at **every 6 h step**, on nodes within **1,500 km of the storm's position at
  initialization** (the disk is **never recentred**; effect "saturates by 750 km"). Rollouts: 96 h (16 steps) from the
  ERA5 analysis before intensification. Score: **MSLP error = RMSE of the storm's minimum sea-level pressure vs ERA5 over
  the intensification window** (the grey band in Fig. 4).
- **Storms:** Ida 2021, Michael 2018, Haishen 2020, Goni 2020, Haiyan 2013, Patricia 2015, Wilma 2005 (rapidly
  intensifying). Groups (App. B): convection/ascent 2401, 2067, 3174; low-level spin 2089, 2514, 3316; the earlier
  paper's tropical-cyclone feature 3243 is excluded. Fig. 2 and Tables 1/3 use single features 2401 and 3316; Fig. 3
  uses the groups.
- **Controls (App. B):** firing-rate-matched features 3667, 2875, 2850 (global firing rate within 15 %, tropical
  centroids, fixed seed, frozen before results) "**Inside the storm they fire at about 2 % of the convection group's
  level**"; the same three serve for 3316. Random directions: five Gaussian unit vectors orthogonal to the convection
  decoders, same per-node magnitude; **run for the convection group only; no result is reported anywhere**.
- **Removal (Fig. 2a, our vector read, `data/fig2a.json`):** deepening removed at α = 0, convection 2401 / vorticity
  3316: Ida 2.46 / 7.36, Wilma 2.68 / 7.35, Goni 1.75 / 3.51, Michael 1.81 / 2.95, Patricia −0.02 / 1.90, Haiyan 6.62 /
  1.42, Haishen 6.76 / 0.98 hPa; medians 2.5 / 3.0 (text: "median 2.5 hPa ... 3.0 hPa"); controls −0.6 to +0.2.
- **Table 1 (MSLP error, hPa; α = 1, 1.25, 1.5, 2, 2.5, 3):** see `lab/check_tables.py` for every value. Unmodified
  medians 6.40 (convection block) / 6.51 (vorticity block). Best per storm: convection 2401 Ida 2.59 (α 2.5, −71 %),
  Michael 1.62 (3, −75 %), Haishen 2.37 (1.5, −51 %), Goni 1.98 (3, −58 %), Haiyan 1.23 (1.25, −32 %), Patricia 6.44
  (2.5, −2 %), Wilma 8.94 (3, −21 %) → **median −51 %, range 2-75 %**. Overshoot: Haishen +231 % and Haiyan +429 % at
  α = 3. Vorticity 3316 at α = 3: −71, −62, −15, −48, −18, −42, −40 % → **median −42 %, all seven improve**; best per
  storm is α = 3 except Haiyan (2.5, −22 %). Conclusion's "15-71 %" is best-per-storm.
- **Unmodified baseline is not reproducible to the hundredth:** α = 1 differs between the two blocks of Table 1 (Ida
  8.87 / 8.89, Michael 6.40 / 6.51, **Haishen 4.87 / 4.59**, Goni 4.71 / 4.63, Haiyan 1.81 / 1.79, Patricia 6.56 / 6.53,
  Wilma 11.37 / 11.19); Fig. 2 legends give Ida 8.80 and 8.87, Haishen 4.74 and 4.73; Fig. 4 re-rolls "within 0.5 hPa".
  Treat differences under ~0.5 hPa as noise.
- **Table 3 (α and the bias correction fitted leave-one-out on the other six storms):** convection 7.43, 5.72, 12.88,
  3.73, 7.54, 6.50, 9.69 → **median 7.43 vs 6.40 unmodified**; vorticity (α = 3 every time) 2.54, 2.50, 3.90, 2.40, 1.47,
  3.81, 6.74 → **median 2.54**; bias-corrected 3.96, 1.78, 2.70, 1.05, 1.98, 2.28, 7.25 → **median 2.28**. Bias correction
  lowest in 4 of 7 storms, beats convection in all 7; vorticity lowest in Ida, Haiyan, Wilma. The paper: "The comparison
  favours the correction, which is fitted only on rapidly intensifying storms and changes only the reported pressure,
  not the model's state." (Caveat that cuts both ways: the leave-one-out α is also fitted only on rapidly intensifying
  storms.)
- **Table 2 (convection *group* at a fixed α = 2, five Southern Hemisphere storms):** Marcus 2018 9.13 → 2.76 (−70 %),
  Veronica 2019 4.80 → 2.96 (−38 %), Fantala 2016 5.95 → 4.16 (−30 %), Harold 2020 7.41 → 7.06 (−5 %), Winston 2016 8.79
  → 9.60 (+9 %). 4 of 5 improve; median −30 %. How α = 2 was chosen is not stated. Neither outside review mentions it.
- **Fig. 3 (Ida 2021, groups doubled, TC feature summed over a Gulf/Caribbean box, +48 h):** baseline 115, convection
  163 (+41 %), vorticity 190 (+65 %), ERA5 teacher forcing 213 (+85 %). The text says "up to 65 %, making up most of the
  85 %". **The box also holds a second storm on its left edge, in the eastern Pacific off southern Mexico** (late August
  2021; Hurricane Nora by date and place, our identification), and it lights up under both interventions. The summed
  strength mixes both storms. One storm, one lead time. The baseline cyclone feature GROWS from +12 to +48 h (it is weaker
  than under ERA5 forcing, not fading); convection closes about half the gap (49 %), vorticity most (77 %).
- **Fig. 4 (our vector read, `data/fig4_mslp.json`):** unmodified GraphCast tracks ERA5 early, falls behind as the storm
  deepens. ERA5's lowest pressure in each window: Ida 982, Michael 982, Haishen 950, Goni 987, Haiyan 980, Patricia 988,
  Wilma 955 hPa. **After the scored window, convection keeps deepening Goni (≈ 981 hPa at +78 h) while ERA5 fills
  past 1,000**; the score never sees it.
- **Bias correction (§3.2, App. B):** add the mean ERA5-minus-forecast minimum-MSLP difference at each 6 h lead,
  averaged over the other six storms (MOS-style, Glahn & Lowry 1972).
- **Future work (§6):** score against best track; **test whether baseline feature activity predicts the optimal α**;
  preliminary: jointly ablating 2954 barely changes the vorticity intervention (so the "global routing" reading is
  untested/unsupported); activation-space correction (mean ERA5-forced minus free-rollout layer-8 difference) lowered
  MSLP error in 5 of 7 storms using the other six storms' mean, but only 4 of 7 with each storm's own difference:
  "inconclusive".
- **Limitations (§5):** labels are associations; seven storms (+ five SH for convection); no α optimal across storms;
  **ERA5's minimum pressure is more than 40 hPa shallower than the best measurements for the seven storms**;
  interventions show leverage inside GraphCast's computation, not agreement with true observations.
- **Responsible use (§8):** the same mechanisms "can be used to distort operational forecasts". Funding: Compound
  Reverie Grant; compute World Mechanics and the Digital Research Alliance of Canada; no competing interests declared.

## Our checks (`lab/check_tables.py`, `data/ours_checks.json`; say "by our arithmetic" / "in our reading")

1. **Table 3 reproduces exactly** from Table 1 with the stated rule (α > 1 with the lowest median over the other six).
2. **Why convection loses leave-one-out** (corrected after the fact-check): the pick is the α with the lowest *median* over
   the other six. Leaving out a storm that wants a strong push tips that median toward a gentle setting; leaving out one
   that blows up tips it toward a strong one. Picks: Ida 1.5, Michael 1.5, Haishen 2.5, Haiyan 2.5, Goni 2, Patricia 2,
   Wilma 2.5: wrong-way for Ida, Michael, Haishen, Haiyan; timid for Goni. (NOT "the other kind is the majority".)
   Under leave-one-out convection still lowers error in 5 of 7 storms and wrecks two (Haishen +164 %, Haiyan +317 %).
   The best single fixed α on the seven is 2 (median 5.25 vs 6.40), and Table 2 used 2 on fresh storms: a fair-ish test.
3. **Fig. 2a hints at a dose predictor.** The storms where *removing* convection takes away the most deepening (Haishen
   6.8, Haiyan 6.6 hPa) are exactly the two whose best convection α is lowest (1.5, 1.25) and that overshoot; storms
   with 1.8-2.7 hPa removed want 2.5-3; Patricia (≈ 0 removed) doesn't respond. For vorticity, Ida and Wilma (7.4
   removed) gain a lot, Haishen (1.0) "barely moves". Removal is computable at forecast time without ERA5. Seven storms:
   a pattern worth testing (the paper's own future-work question), not a result. A simpler reading also fits: Haiyan
   was already nearly right unmodified (1.81 hPa), so any push overshoots.
4. **The vorticity sweep stops while still improving:** best α is the top of the grid (3) for six of seven storms, so
   "without over-deepening any storm" holds for α ≤ 3 only. Per unit α it is a gentler knob than convection (vorticity
   α = 3 ≈ convection α = 2.5 for Ida), and Haishen is "safe" because the feature barely fires there.
5. **Patricia:** observed minimum **872 hPa** (NHC Tropical Cyclone Report EP202015, Kimberlain, Blake & Cangialosi
   2016; lowest on record in the Western Hemisphere). ERA5's lowest in Fig. 4's window ≈ **988 hPa**; unmodified
   GraphCast ≈ 1,002. So the answer key is ~115 hPa shallow for that storm, the model's miss vs the key ~14 hPa
   (our read of Fig. 4 plus NHC). The paper only says "more than 40 hPa" for the seven.
6. **Training years:** GraphCast's research model was trained on ERA5 through 2017 (Lam et al. 2023), so Wilma 2005,
   Haiyan 2013 and Patricia 2015 fall inside its training years (Michael 2018 inside the SAE's 2007-2018 window); the
   paper doesn't discuss this. Low stakes (the model still under-deepens them) but say "some storms are from training
   years" if relevant, never more.

## Three readers' reviews (shared by the owner Nov 26, 2026), checked

All three were checked line by line against the paper. Verdict:

- **Right, all three:** the 51 % headline is best-α-per-storm; leave-one-out convection 7.43 vs 6.40; vorticity 2.54 vs
  bias 2.28; firing-matched controls fire at ~2 % in the storm, so near-zero control effects are almost guaranteed by Eq.
  1 (scaling the *excess*); random-direction results are not reported; grid-locked ablation is zero-ablation, and a
  **mean or patched ablation** is the missing test; fixed, never-recentred disk; MSE-trained rollouts drift toward the
  mean, so amplification may partly undo blur (the paper's inconclusive activation-space test bears on this); ERA5 is
  the answer key and is 40+ hPa too shallow; labels are associations; intervention is not explanation.
- **Right, review 1:** Fig. 3's box holds a second cyclone; Goni over-deepens past the window (Fig. 4); 1.50 vs 1.98 m;
  baseline jitter between blocks; eight vs four label fields; 2585's undiscussed temperature bars; 2954's selectivity
  for the mass fields (z500, MSLP). Its "fires almost identically regardless of weather" overstates s_f (a correlation
  difference, not constancy), and the land-locked comparison 3404 (also a fixed pattern, +0.00 m) partly answers
  "removing any constant breaks things", though magnitudes aren't matched. "+231 % / +429 %" are α = 3 values, not
  what leave-one-out picked (+164 %, +317 % at α = 2.5).
- **Right, review 2:** only one of six grid-locked features matters (one is −0.09 m); vorticity's best α is the edge of
  the grid; "test whether activity at initialization predicts the best α" is **the paper's own future-work item**,
  credit it. **Off:** "fast movers like Wilma": Wilma's rapid deepening happened while moving slowly in the Caribbean;
  Haiyan was the fast one (don't name Wilma as fast). "Close to trivially true" is too strong given the land-locked
  comparison.
- **Right, review 3:** "non-meteorological" rather than "non-physical" (the rotation test moves the atmosphere, not
  latitude, land, orography or the mesh, so a feature that stays could be tied to any of those); represent / influence /
  explain; SAE basis not shown to beat PCA or probes; repeated steering mixes push and response (a single pulse then
  free evolution would separate them). Its group-specific suggestions (C³, ACE, exege, EAMxx/Homme, MICE) are the
  owner's group's own and **stay out of public pieces**; the general idea is fine: "physics models carry numerical
  machinery (grids, filters, diffusion) that isn't weather; maybe learned models grow their own."
- **Missed by all three:** Table 2 (fixed α = 2 on five held-out SH storms helps 4 of 5, median −30 %), the Fig. 2a
  dose pattern (check 3), the triangles and dots in Figs. 5-6, some storms in GraphCast's training years.

## Our reading of the mesh features (label "our guess" on screen and aloud)

GraphCast's multimesh keeps edges from every refinement level, so the 12 original icosahedron vertices carry edges at
all seven levels, and coarse-level nodes are long-range hubs; nodes and faces of the coarse levels are geometrically
special. Triangles (2075, 2585) and dot patterns (407, 2989, 2954) look like the model marking where a node sits in that
hierarchy, its own bookkeeping, the way a numerical model carries metric terms or diffusion. That 2954's removal hurts
the large-scale mass fields (z500, MSLP) most fits long-range message passing, but nobody has tested it. Never say the
paper claims this.

## Accuracy notes for every script

- Lead with the fair numbers: say the 51 % is "at each storm's best setting, picked after the fact", and give
  leave-one-out next to it. Never say convection steering "improves forecasts" without that.
- "Ablating" here means **set to zero**. Say "switched off (set to zero)" once, then "removed".
- "Causal" means causal inside GraphCast's computation, not in the atmosphere. Errors are vs ERA5, not real storms.
- Features: "associated with convection", "a vorticity-associated feature"; never "the convection neuron". GraphCast
  doesn't "think".
- Firing-rate-matched controls: say what they were matched on (how often they fire globally) and the 2 % fact.
- 19 % = of the +48 h z500 baseline error, global, averaged over six 2020 starts. 1.50 m (Fig. 1) vs 1.98 m (Fig. 6):
  say "1.5 metres" and, where numbers are on screen, note the figure discrepancy once.
- Workshop paper, two authors, seven storms: be fair. Credit the pre-registration, the public code, the rotation null,
  and the candour (they report leave-one-out, the 5-of-7 vs 4-of-7 result and the ERA5 gap themselves).
- Background safe to state: GraphCast (Lam et al. 2023, Science) is a graph neural network, 6 h steps, trained on ERA5;
  0.25° ≈ 28 km at the equator; ERA5 is ECMWF's reanalysis (Hersbach et al. 2020); minimum sea-level pressure is the
  standard measure of a tropical cyclone's intensity (lower = stronger); SAEs come from language-model
  interpretability (Cunningham et al. 2023, Bricken et al. 2023).

## Wording and Whisper

- Feature numbers on screen only ("feature 2954"); aloud say "a mesh-locked feature", "the convection feature", "the
  vorticity feature". Storm names are fine aloud (check Haishen "high-shen", Haiyan "high-yan" with Whisper; respell via
  SAY if needed). "GraphCast" may be heard as "Graph Cast": fine in long lines. ERA5: say "E R A five" via SAY if it
  fails. hPa aloud: "hectopascals".
