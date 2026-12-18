# mistic

*Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives* (the toolkit is called
**MISTIC**), Philine L. Bommer, Marlene Kretschmer, Anna Hedström, Emma Kasteleyn, Ana Lucic, Fiona Spuler, Fanny Lehmann,
Marina M.-C. Höhne (Edinburgh, TU Berlin, Leipzig, ETH Zurich, Solaris Research, Amsterdam, ATB Potsdam, Potsdam).
arXiv:2612.16160**v2** [cs.LG], 16 Dec 2026; a preprint submitted to JGR: Machine Learning and Computation, under review.
[arxiv.org/abs/2612.16160](https://arxiv.org/abs/2612.16160). Code: github.com/philine-bommer/mistic (real code, tests and
tutorials when checked Dec 17, 2026). These pieces are unofficial and not made by the authors. Layout and commit rules:
[../AGENTS.md](../AGENTS.md).

**An aigs pod extra** (feed episode **36**; not a scheduled journal-club paper): no "/mull/", "journal club", "before the
meeting" or "see you at the desk". HUD `mistic  ·  an explainer`. End on questions "to think about". House audio:
`duck_db` 8-10, `duck_ramp` ~1.2, 1.5-2.5 s fade at the end. Say "the authors". Never name the owner's group, projects or models.

## The paper in one breath

AI weather models forecast well, but nobody can easily say whether they have learned how weather works. The authors borrow
a trick from chatbot research: find where an idea lives in the numbers passing through the network (a **probe**), then
**push** those numbers along that direction while the model runs (**steering**). They do it to Microsoft's **Aurora**.
**Case A, El Niño:** the push works. It flips every test forecast from El Niño to La Niña and back, and moisture, winds and
pressure across the tropical Pacific shift in the pattern seen in real records. **Case B, hurricane peak winds** (Aurora, like
other AI models, makes strong storms too weak): the same simple push fails. A small **trained patch** inside the network
(Probe-LoRA) cuts the peak-wind error by about a quarter a day ahead, and pressure tends to fall as it should, but simple
statistical corrections match or beat it on the wind number, and its wind *map* looks less like the satellite's.

## Numbers (source; our arithmetic marked)

**Aurora** (Sec. 2.1). 1.3 billion parameters; 0.25° grid; steps of 6 h, each fed back in; 120 h = 20 steps = 5 days. 48 blocks.
At the main ENSO block (dec.2.0, the first block of the last decoder stage) the state is 259,200 map cells-by-level × 512 =
**132.7 million numbers**, laid out like a map (1° cells). Case A uses Aurora **v1.5**, Case B **v1.0**.

**Case A, the probe** (Sec. 2.3, 4.1.1). 552 start dates, 1981-2024: 184 El Niño, 184 La Niña, 184 neutral; split by whole episode
331/109/112. Target = **Aurora's own** forecast surface temperature in the Niño 3.4 box (5°S-5°N, 170-120°W), averaged over 6 saved
steps. Ridge regression. Held-out error 0.41-0.47 K, r = 0.91 at dec.2.0 (Fig. 5a); all nine blocks similar. The weights
concentrate on the equatorial Pacific: the tropical Pacific (10-11 % of cells) holds 41-45 % of the squared weight (App. B1).
Phase labels only balance the sample and choose the push's direction. At dec.2.0 the surface level holds **38 %** of the squared weight; the
three **air** levels hold the other **62 %** (27/16/19, App. B1, Fig. B1b). So about three-fifths of the push goes to the air's numbers.
- Overlap with the numbers that really drive the output (top 1,000 by gradient, one start date): **228 shared** for El Niño, where chance gives
  0.0075 (Table C2). For storms at dec.0.0: **0 shared** of 380 (NA) and of 228 (EP), one storm each (Table D6).

**Case A, the push.** λ = ±300, added at **every one of the 20 steps**.
- Average over the five days: −4.54 K (El Niño), +4.67 (La Niña), ±4.63 (neutral); 30 events each, 100 % right direction (Table 1).
- **By day five: +8.3, −8.7, +8.4 K** (App. C3, Fig. C4): 0.42 K per step, building up.
- The observed El Niño composite is **+1.35 K** (Table C6). So the day-five push is **about six times** a typical observed El Niño
  (ours: 8.3 / 1.35 = 6.1). Fig. 6's colour bars say the same: ±8.5 kg/m² observed, ±40 steered.
- Real world: NOAA's Oceanic Niño Index reached **2.73 °C in Sep-Nov 2026**, the highest in its table (from 1950), above 2.59 in
  Nov-Jan 2015-16 (cpc.ncep.noaa.gov oni.ascii.txt, read Dec 17, 2026). NOAA's Dec 10, 2026 discussion: "El Niño Advisory"; "already
  rivals the strongest events". On NOAA's newer *relative* index it is **not** a record. Say "by NOAA's traditional index".
- Stop pushing and the change drops about a quarter at the next step, then **stays** through day five (App. C3, Fig. C4).
- A smaller push, calibrated to 3 K, still flips 75 of 75 held-out events (Fig. 5b, Table C3; realised ~5.5 K by day five).
- Other methods: multi-layer −1.15/+1.24; MERA ±0.01 (its formula breaks with this kind of probe; with a sparse probe it moves
  −9.9/+14.6: App. C4, C7); Probe-LoRA −0.30/+0.19.

**Case A, what followed** (Table C7, day five, tropical Pacific, change vs observed composite; correlation ignores size):
toward El Niño: surface temperature 0.89, 2 m temperature 0.85, sea-level pressure 0.94, moisture **0.88**, east-west wind 0.79,
cloud 0.76; **6 of 6** tropical regions and 2 of 2 beyond the tropics move the right way. Toward La Niña: moisture 0.75,
pressure 0.71, cloud **−0.05**; 6 of 6 and **1 of 2**. High up it is weak: 500 hPa height and 200 hPa wind 0.24-0.69 (Table C8; −0.30 for
height in El Niño → La Niña).

**Case A, controls.**
- A random direction (three seeds, λ = ±100): moves the box by at most 0.009 K vs 1.53 K for the real one (App. C5).
- Warm the **input** Pacific surface by 3 K at the start instead: the forecast comes out 0.17 K **cooler**; moisture pattern −0.50, 1 of 6
  regions (App. C6, Table C7).

**Case B, the problem.** Aurora v1.0's peak wind near the storm is too weak: off by 9.5-10.3 m/s a day ahead in two basins (Table D5).
Best-track data IBTrACS is the reference; six ocean basins; storms split so none is in both training and test.
- Probe: poor (pooled r = 0.41, Fig. 7a; mean R² 0.12-0.16, Table B3). Its weights are isolated points scattered over the globe, only
  13-26 % inside their own basin (Fig. B1).
- Vanilla push: pooled skill −0.00 at 24 h (EP +0.16 the best, SP −0.09). MERA −0.08. Multi-layer 0.00 (Table D2).
- Why, say the authors: the probe picks fixed spots on the map; the storm travels 7-12° in five days. Zeroing the probe's chosen
  numbers changes the storm no more than zeroing random ones (Sec. 4.2.3, Table D6).
- **Probe-LoRA** (a small trained patch at one block; 8,192 trainable numbers in the "operational" version): skill **+0.24** [0.13, 0.34] at 24 h,
  +0.16 at 120 h (Table D2). Best basin EP +0.35, worst NI +0.02.
- **Started from random numbers instead of the probe**, the same patch does as well or better: operational +0.27 [0.21, 0.34] vs +0.21
  [0.16, 0.26] at 24 h; +0.23 vs +0.15 at 120 h (Table D7). The probe start trains faster (Fig. D2). So the probe bought speed, not skill.
- **Simple statistics** (Table D9, all leads): MOS (a straight-line fit) and quantile mapping score 0.24-0.43 outside the South Indian
  Ocean; Probe-LoRA 0.16-0.29 (NI −0.03, SI 0.10). MOS clearly ahead in NA and WP (by 0.21), no clear difference in the other four.
- **Pressure**: when Probe-LoRA strengthens the wind, central pressure falls in **71-86 %** of cases, and wind-pressure pairs sit 5.7-10.2
  m/s closer to a standard wind-pressure curve than quantile mapping's. A wind-only correction leaves pressure untouched by construction.
- **Satellite radar (SAR)**: peak error 12.0 → 10.2 m/s over 127 images, but the match of the whole wind map drops from **0.77 to 0.58**
  (Sec. 4.3). Wind maps get 30-40 % rougher near the storm (Table D1). Training on satellite maps hardly helped (App. D4).

## Accuracy notes: where the paper disagrees with itself

- **Storm names swapped.** Text says Fig. 7c,d is Hurricane Grace; its caption and its map (US East Coast, Sept 2018) are **Florence**. Fig.
  8's caption says Florence; the map is the Gulf of Mexico and the plot's own label says **GRACE**. So: Fig. 7 = Florence, Fig. 8 =
  Grace. Don't quote Fig. 8's caption numbers (39.6 / 36.5 / 30.0 m/s): we can't tell which storm they belong to.
- **Persistence.** Sec. 4.1.2 says the model "will relax back" after the push stops; App. C3 and Fig. C4 show it stays. We follow the figure.
- Fig. 5c,d: the body text says El Niño → La Niña; the maps and the caption show warming. Fig. C1 shows the same date cooled.
- "|ΔONI| ≤ 18.5 K" (Sec. 4.1.2) vs −27.72 K at enc.0.5 (Table 1). "Only EP" responds (4.2.2) vs +0.10 in WP (Table 2).
- "100 % of events / all studied events": 30 held-out events per phase for the main table, 75 for the calibrated reversal.
- MERA and multi-layer differ between Table 2 (−0.06, −0.02: medians) and D2 (−0.08, 0.00: pooled). Probe-LoRA operational pooled: 0.24 (D2) vs 0.21
  (D7). SAR: 127 images (12.0 → 10.2), Fig. 8 109 fields (12.1 → 10.0), App. D4 121 (12.0 → 8.7).
- The abstract's "physically consistent across variables" for storms rests on the wind-pressure link; the same patch roughens the wind map.

## Our reading (say "in our reading" aloud; label on screen)

- **Was the answer inside the push?** A ridge probe's direction is, by construction, a weighted blend of the network's own states on
  the 331 training days. So the push is close to adding "what El Niño days look like in here, minus what La Niña days look like".
  Those days already contain the moist central Pacific and the weak trade winds. Getting that pattern out could mean Aurora **worked out
  the consequences**, or that **we handed them in with the push**. The paper doesn't separate these.
  - *Points toward "worked out"*: pushing at any of nine places, including the very first block, gives a similar pattern (0.57-0.71
    averaged over 12 variables, Table C3); the change persists after the push stops (C4).
  - *Points toward "handed in"*: the main push is in the last stage, close to the output; high-altitude winds, which need time to
    respond, are the weakest match; the probe's weight covers the whole tropical Pacific, and about three-fifths of it sits on the air levels, not the surface.
  - *A test we'd like*: push only inside the box, or only the surface level, then watch whether the far regions follow.
- **The input control isn't a like-for-like.** One change at the start versus twenty pushes, and only surface temperature was warmed,
  with the air left as it was. It shows that editing one input field is a poor way to ask this question, not that inputs can't work.
- **Matching shape isn't matching size.** Correlation ignores amplitude (the authors say so). Five days vs a season, too.
- **Best use of steering: a question to ask, not a fix.** Case A is a check on what's inside; Case B shows repair needs training, and
  that the honest rival (a straight line) is hard to beat on one number.
- **What's good**: controls reported plainly, failures reported plainly, the simple baselines included even though they win; code released;
  a rare look inside a weather model by *acting* on it rather than only describing it.

## Wording rules

- El Niño first, in plain words: every few years the surface of the tropical Pacific runs warm, and rain shifts far away. La Niña: the cool
  opposite. Niño 3.4 = "a patch of the central Pacific that scientists watch".
- Keep at most: **El Niño / La Niña, probe, steering (the push)**. Translate the rest: activations = "the numbers inside"; block =
  "a stage"; Probe-LoRA = "a small trained patch"; MOS = "a straight-line correction"; IBTrACS = "the official storm records"; SAR =
  "satellite radar"; skill 0.24 = "about a quarter less error".
- "Hurricane" is fine for tropical cyclones after one mention that they go by other names elsewhere.
- Never "the AI understands" or "proved": "consistent with", "it's in there", "acts as if". Never say the push *is* pasted in: "could".
- Not "a record El Niño" flatly: "by NOAA's traditional index, the highest autumn reading in its table, which goes back to 1950".
- Chatbot precedent: Anthropic's "Golden Gate Claude" (May 2024, 24-hour demo): one internal feature turned up, and the chatbot kept bringing up
  the bridge. Not in the paper's text; ours, safe to mention as an example.

## Figures (`data/figs/`, gitignored; `extract_paper.py`; all raster)

| file | what |
|---|---|
| `fig5` | a probe vs Aurora scatter; b steered vs unsteered; c, d Pacific surface temperature before / after a warming push (same colour scale) |
| `fig6` | moisture change: observed (a, d), input warmed (b, e), steered (c, f). **Each column has its own colour scale**: 8.5, 0.6, 40 |
| `fig7` | a storm probe scatter (poor); b patched vs observed peak wind (strong storms still far too weak); c, d **Florence** before / after the patch |
| `fig8` | a satellite radar wind, **Grace**; b patched; d unpatched; c peaks scatter |
| `figB1` | where the probes look: a El Niño (Pacific), c EP storms, e NI storms (scattered) |
| `figC1` | four methods on one event; `figC4` push stopped early; `figC5` input warming; `figD1` four methods on Florence; `figD2` training speed |

Numbers for redrawn charts come from the tables named above, never read off the figures (C4's day-five values are in App. C3's text).

## The set (plan, Dec 17, 2026; the several-~5-min-videos format)

| piece | question | shape, host | experiment |
|---|---|---|---|
| `videos/dial` | Can you switch on El Niño inside an AI? | journey; Bella | a physical control desk drawn as the model's inside |
| `videos/storm` | Can you fix a weak AI hurricane from the inside? | before/after with a scoreboard; Michael | satellite-radar look; new score |
| `videos/understand` | Does it understand El Niño, or did we hand it the answer? | two cases argued, one test; Bella | light paper look |
| `pods/episode` | If you push an idea inside an AI and the right weather follows, does it know the weather? | one story, two acts; Bella | sound motif for the push |
| `shorts/*` | one idea each, two per video | | |

## Outside reviews (`reviews/`), checked

Dec 17, 2026, from the full paper text: Gemini 4 Neon high (`agy`), GPT-6.2 Sol high (`codex`), Copilot (`--model auto`); each a paper review
plus story ideas. All three agree on: the size of the push and scoring by shape; the one-shot surface-only input control; the
random-start patch doing as well or better; simple statistics winning in NA and WP; the satellite map getting worse; storm names swapped;
"relax back" vs "does not decay". All checked against the paper and folded in above. Corrections:
- Gemini says Fig. 8 shows Florence (following its caption); the plot itself is labelled GRACE and shows the Gulf of Mexico.
- Gemini: "the trade winds reversed". They weaken (10 m zonal wind change correlates 0.79 with the observed one); the paper never says reversed.
- Gemini's "a hurricane physics says cannot exist" for a wind-only correction: too strong. Say "a storm whose pressure doesn't match its wind".
- GPT: trained-weight counts (2,048 / 8,192) look like one of the two factors only; the true total may be twice that or more. Say "a few thousand".
- "0 of 380": chance overlap is also ~0, so it says the probe is no better than random there, not worse.

## The shared picture: an orchestra seated like a map

Ours, for the podcast, `understand` and some shorts (label "our picture"). 133 million players; each chair belongs to one spot on the map (true: the
grid is geographic) and to the surface or a layer of air. The probe = a listener who learns to tell from the sound how warm the Pacific is.
The push = a slip of paper for every player: a bit louder, a bit softer. The random control = random slips, just as strong. The storm = a melody that moves across
chairs while the slips stay put. The trained patch = a coach who listens and responds. The turn = who got the slips? The rain and wind players too.

## Corrections from the script reviews (Dec 17, 2026)

- 2.73 °C is the Sep-Nov 2026 average **above normal**, not how much the Pacific warmed this year (it began about 0.5 below).
- 20 steps = 19 feedbacks: say "twenty guesses in a row, each starting from the last".
- The moisture map is total column water vapour: say "moisture", not "rain", for results. Never call an air-level number a "rain player".
- Air gets 62 % of the squared push at the main block, but air is 3 of the 4 levels (75 %): the recipe leans toward the surface. Say both.
- Upstream steering shows the rest of the network reproduces the pattern; the stop-pushing test tracked only the box temperature.
- The straight line clearly wins in two basins; the other four are too close to call.
- "Faders" became "sliders" in `dial`: the cold reader didn't know the word.
