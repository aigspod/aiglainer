# climflow

*From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models* (the model is
called **ClimFlow**), Kexuan Zhang, Feini Huang, Paolo Frazzetto, Gustau Camps-Valls, Yang Tang, Jürgen Kurths (East China
University of Science and Technology; Universitat de València; Humboldt-Universität zu Berlin). arXiv:2612.24319v1
[cs.LG], 15 Dec 2026; accepted at AAAI 2027 (copyright line). [arxiv.org/abs/2612.24319](https://arxiv.org/abs/2612.24319).
The "Code" link (github.com/zkkkkkkkkkkx/Implementation-of-ClimFlow-) held **only a README** when we checked on Dec 17,
2026 (one commit, Dec 15): no code. These pieces are unofficial and not made by the authors. Layout and commit rules:
[../AGENTS.md](../AGENTS.md).

**An aigs pod extra** (feed episode **35**; not a scheduled journal-club paper): no "/mull/", "journal club", "before
the meeting" or "see you at the desk". HUD `climflow  ·  an explainer`. End on questions "to think about".
House audio: `duck_db` 8-10, `duck_ramp` ~1.2, 1.5-2.5 s fade at the end. Say "the authors", never "they" errors about a
named person. Never name the owner's group, projects or models.

## The paper in one breath

Climate scientists want to know which far-apart places are linked (teleconnections: a dry Amazon and a warm Tibetan
Plateau). The authors (1) build a forecaster that predicts **next month's** air temperature (T2M) and air dryness (VPD,
vapour-pressure deficit) anomalies for **46 large land regions** (IPCC AR6), reading the regions one after another with a
state-space model (Mamba) in two orders: one from a **distance** map and one from a **moisture-transport** map (UTrack:
where each region's rain evaporated from), "hubs first" (most connected regions first), with a learned gate blending the
two; then (2) **freeze it and nudge one input in one region** (e.g. Amazon leaf cover +0.5 of its usual wobble, every
month of the input window), rerun, and record how every other region's forecast moves. That gives a directed "who
moves whom" map *of the model*. They compare it with published pathways (Amazon → Africa → Tibetan Plateau), with two
statistical methods on observations, and test a "relay" through Central Africa.

## Numbers (source; our arithmetic marked)

**Data** (Experiments, App. C). Monthly ERA5: four soil-moisture layers, soil temperature, precipitation, solar radiation,
past T2M and VPD anomalies; plus GIMMS LAI (leaf area). 46 AR6 land regions, 1981-2021, detrended and climatology
removed. Train 1981-2009 (348 months, ours), validation 2010-2016, test 2017-2021 (60 months, ours). Five seeds. Input
window length and the distance kernel width σ are **not stated**. No ocean inputs at all. UTrack gives 12 monthly
climatological templates (the same January map every year).

**Forecast, Table 1** (mean of 5 seeds): ClimFlow MAE 0.1604, RMSE 0.2766, R² 0.8840 (T2M), 0.8996 (VPD). Best baseline
FairGP (a graph transformer): MAE 0.2131, RMSE 0.3490, R² 0.8287 / 0.8295. "+6.7 % / +8.5 %" are **relative** R² gains (ours
6.67 / 8.45; absolute +0.055 / +0.070). MAE 25 % lower than FairGP (ours: 24.7). GAT and TGCN have **negative** R² (worse
than always predicting "normal"). 12 baselines, mostly graph models from traffic forecasting; App. D adds T3former.
**No persistence ("next month = this month"), climatology or simple per-region baseline.** MAE units not stated (presumably
standardized). ClimFlow is the slowest to train (1.97 s vs 0.21-0.58 for graph models, 1.55 GraphMamba; Table 4), 1.44 M parameters.

**Ablations, Table 2** (average R²; full 0.8918): no transport branch 0.8096 (MAE +37.5 %, ours); no distance branch 0.7674
(MAE +46.0 %); shared branch weights 0.7092; original region order 0.8088; random order 0.8104; BFS 0.8376; DFS 0.8310;
**reverse (hubs last) 0.7011**; fixed gate 0.8374; per-channel 0.8374. Seasonal modulation off (λ = 0) 0.8170 (text/App. E only).

**The nudge** (Eq. 12-14). δ = 0.5 × the training-period standard deviation of that variable in that region, added at
every time step of the input window; response = mean change of the next-month forecast over the test windows, per unit δ;
standardized by the target region's own variability.

**Checks on the maps:**
- Nudge size 0.25σ-1.0σ: rankings almost identical (minimum Spearman 0.9997 Amazon→World, 0.9995 World→Amazon; Table 5).
- Amazon→World vs World→Amazon maps correlate at about −0.22 (Table 6): "directional rather than symmetric" (App. L).
- Joint ("covariance-consistent") nudges: rankings kept (Spearman ≈ 1.00; top-K overlap 94.0 % / 95.7 %), but strength
  changes by about a third on average (34.3 % / 34.5 %), 111 % and 144 % for solar radiation (Table 7). Soil temperature and
  LAI rows show **0.0 %** change and 100 % overlap: most likely no companion variable passed the (unstated) threshold τ, so
  nothing changed. Without those two rows: 48 % (ours).
- Scrambling the trained SSM weights (no retraining): T2M MAE 0.138 → ~0.81, VPD 0.183 → ~0.84 (B/C projections; App. G,
  Fig. 5); long-range patterns largely vanish (Fig. 2, 6). The paper: "a parameter-dependence sanity check rather than
  independent physical validation".
- Against observations (App. J, Table 8, "representative"): lagged cross-correlation Spearman **0.637 and 0.611** (World→Amazon,
  top two soil-moisture layers on T2M: "the strongest agreement among the variable pairs"); PCMCI average-precision lift
  **3.71×** (T2M) and **3.00×** (VPD), Amazon→World. Their own words: "partial and variable-dependent", "the overall
  correspondence remains modest". Only four numbers are reported.
- Cascade (Fig. 4, App. K): nudge Amazon LAI, record Central Africa's forecast change; then nudge Central Africa's LAI by the
  size that best reproduces that change (bounded search over α; chose **α\* = 0.5**, the same as the default nudge; search
  set not stated) and look at Tibet. "Pathway consistency", explicitly **not** causal mediation.
- The Amazon-Tibet pathway they match is from Liu et al. 2023 (Nature Climate Change), **on which Kurths is also an
  author**. Not wrong, but not an independent group.

**Stated limits** (App. M): model-implied, not causal; one variable at a time; 46 regions; the transport graph is a
monthly climatology; **detrending and climatology were computed over the full 1981-2021 period** (includes the test years).
App. N: maps "should not be used as direct evidence for climate intervention or policy decisions".

## Our reading (say "in our reading" aloud; label on screen)

- **A nudge measures the model's habits, not the planet.** It answers "if the Amazon's record had looked like this, what
  would *this forecaster* say about Tibet?" The model only needs whatever predicts next month, causal or not.
- **The ocean isn't in the room** (all three reviewers). Only land regions go in. El Niño and other ocean patterns move
  South America, Africa and Asia together; a land-only forecaster can learn to read the Amazon as a stand-in for the
  Pacific, and then a nudge to the Amazon moves Tibet's forecast with no Amazon-to-Tibet link on Earth. The paper
  attributes some patterns to "ENSO-related pathways" without any ocean input (and cites Chauhan et al. 2024, "land drought
  hubs confounded by teleconnection hotspots in equatorial oceans").
- **The one-way scan may build in direction** (Gemini, GPT, ours). Mamba reads a sequence one way; App. E: "later regions
  read a state already conditioned on the most connected regions". So inside each branch, a region can affect only regions
  read after it (other paths: the seasonal transport term, Eq. 8, mixes regions one hop). Whether the scan is one-way
  isn't stated outright and the code isn't released, so: "as far as we can tell". The asymmetry evidence (−0.22) can't
  separate climate direction from reading order; any nonlinear model gives asymmetric sensitivities. Not tested.
- **The yardstick is missing.** R² ≈ 0.89 a month ahead is very high for monthly land temperature (from memory: monthly
  forecasts are notoriously hard; say it as a question, not a number), and the paper never shows "next month = this month".
  With "normal" and the trend fitted on all years, the test years leaked into the preprocessing (they say so).
- **The robustness checks show the model is smooth**, not that it is right: a near-linear response keeps the same ranking
  at any small nudge size.
- **The relay** shows a second nudge in Central Africa gives a similar Tibet response; it doesn't follow a signal from the
  Amazon through Africa, and "blocking" Africa was not tried.
- **What's good:** a clear, testable architecture idea (physical maps as *reading orders*; reversing the order is a nice
  control); unusually careful wording ("model-implied", "hypothesis generation", "not for policy"); a cheap way to rank
  places worth checking with physics models. The idea of poking a trained model's inputs isn't new (explainable AI,
  sensitivity analysis); the use as a global directed map with these checks is the contribution.

## Outside reviews (`reviews/`), checked

Six memos, Dec 17, 2026, from the full paper text: paper reviews and story ideas by Gemini 4 Neon high (`agy`), GPT-6.2 Sol
high (`codex`) and Copilot (`--model auto`). All three reviews agree on: no persistence/climatology baseline; the full-period
detrending leak; land-only inputs vs ENSO claims; robustness = smoothness; four selected validation numbers; α\* = 0.5;
randomization is a sanity check. Checked against the paper and agreed. Corrections:
- Gemini says the authors "release code": only a README exists (Dec 17).
- Gemini's "variable mismatch" in the cascade (LAI nudged, T2M matched) is the design of Eq. 37 (match the output response),
  not an error; fair to say only that the replay matches a forecast, not a leaf change.
- Gemini, from memory: UTrack built from ERA5 2008-2017, overlapping validation/test. Plausible (we recall the same) but not
  in this paper: notes only, marked as from the UTrack paper.
- Gemini: GIMMS LAI4g covers 1982-2020 by its own title, the study says 1981-2021: true from the reference list; unexplained.
- GPT: BFS/DFS start from the highest *unweighted* degree, but on a Gaussian-kernel graph every pair has an edge, so unweighted
  degrees tie unless weak edges are dropped. Fair; notes only.

## Wording rules

- "Teleconnection": say the idea first ("places far apart whose weather is linked"), then the word. Keep it.
- The result is "a map of what the model would do", "the model's hunches", "candidate links", "leads worth checking";
  never "discovered how the climate is wired" or "proved". "Consistent with known pathways" is fine.
- Name the model once (ClimFlow), then "the forecaster".
- R²: "explains about nine-tenths of next month's ups and downs", against "about eight-tenths and a bit" for the best rival;
  or MAE "about a quarter less error". One number per breath.
- The leak: "they worked out what 'normal' means using all forty years, including the five they graded on" (their own
  admission, App. M).
- The one-way scan: "as far as we can tell from the paper"; the code isn't out.
- The ocean: "the model never sees the ocean", "ocean patterns such as El Niño"; don't claim the maps *are* El Niño.

## Figures (`data/figs/`, gitignored; extracted with `pymupdf` from the embedded images, all raster)

| file | what (page) |
|---|---|
| `p6_x291.png` | Fig. 2(a): trained model, Amazon precipitation → T2M; scale 0-0.009 (p. 6, left) |
| `p6_x290.png` | Fig. 2(b): SSM weights randomized; scale 0-3.0, one region (33, East-Central Asia) dark, everything else ~0 (p. 6, right) |
| `p7_x230.png` | Fig. 3: seven maps, (a)-(d) "effect of Amazon on the Globe", (e)-(g) "effect of the Globe on Amazon" (p. 7) |
| `p7_x292.png` | Fig. 4 left: Amazon LAI nudge → T2M; strongest in NE/E Asia (31, 35), Tibetan Plateau (34) moderate, Central Africa (22, 24) light |
| `p7_x293.png` | Fig. 4 right: the replay at Central Africa (p. 7) |
| `p13_x246.png` | Fig. 5: test MAE after randomizing each parameter group |
| `p3_*.png` | pieces of Fig. 1 (architecture diagram) |

Region numbers on the maps are the paper's (0-45). Each map has its **own colour scale**: never compare colours across maps.
Our reading of Fig. 2(b): the randomized model is not quiet; it puts a response hundreds of times larger on one region.
"Largely removes long-range patterns" is fair; "the map goes blank" is not. The paper doesn't discuss this.
In Fig. 4 left, the Tibetan Plateau is a moderate responder; the strongest responses are further east.
In Fig. 4 right, the region marked as the replayed one is label **24 (south-eastern Africa, SEAF)**, while the text calls it
"Central Africa"; App. K names both CAF and SEAF as candidates. We follow the text's wording ("Central Africa") and caption the
crop "edited region in red" (found by the `poke` fork, Dec 17).
