# decoding

*Interpretability of AI weather models via intermediate decoding*, Matthias Beylich, Kirsten I. Tempest, Tobias Selz, George C. Craig
(Meteorological Institute, LMU Munich; Selz now at KIT). arXiv:2610.24110**v1**, 16 Oct 2026; a preprint submitted to an American
Meteorological Society journal. [arxiv.org/abs/2610.24110](https://arxiv.org/abs/2610.24110). Code: github.com/MatthiasBey/intermediate-decoding
(MIT). Data: Zenodo 10.5281/zenodo.23345097 (CC BY 4.0; ~112 GB; **not downloaded**, we only read its file list). These pieces are unofficial and not
made by the authors. Layout and commit rules: [../AGENTS.md](../AGENTS.md).

**An aigs pod extra** (feed episode **37**): no "/mull/", "journal club", "before the meeting" or "see you at the desk". HUD `decoding  ·  an
explainer`. End on a question "to think about". House audio: `duck_db` 8-10, `duck_ramp` ~1.2, 1.5-2.5 s fade at the end. Say "the authors".
Never name the owner's group, projects or models.

## The paper in one breath

An AI weather model takes in the weather now and hands back the weather a few hours later. In between sit 16, 32 or 48 stages of arithmetic
on numbers nobody can read. The authors found a way to look in at every stage: take the half-finished numbers, pass them through a small
trained **translator**, and hand them to the model's own last part, the one that normally draws the finished map. Out comes a weather map for
every stage. Four things show up, in three very different AIs: (1) the forecast gets better at nearly every stage; (2) skip **all** the
stages and there is still a forecast, with much of the right large-scale pattern; (3) big patterns come first, fine detail later; (4) wind and
pressure fit together from the start at large scales, and increasingly at small scales.

## How it works (Sec. 2)

- Every model = **encoder** (map in) → **processor blocks** (each *adds* a correction to a running state) → **decoder** (map out).
- The running state after block i is X̃ᵢ. X̃₀ = before any block. Decoding X̃ᵢ directly fails: odd artefacts and unphysically large values, because the
  "language" of the numbers drifts from block to block. A **translator** per depth fixes that: an affine map (matrix + offset), the same at every place on the
  map, trained so the translated state matches the final one. Borrowed from chatbot research ("tuned lens", Belrose et al. 2023; "logit lens" before).
- Because it is the same at every place, a translator cannot move information across the map. It is *trained*, though, so a decoded map is **the best
  this readout can get at that depth**, not "what the AI is thinking".
- **Depth is not time.** All the maps are for the *same* moment, 6 hours ahead (24 h for ArchesWeather). Say so on screen and aloud.

| | GraphCast | Aurora | ArchesWeather-M |
|---|---|---|---|
| maker | Google DeepMind | Microsoft | a research group (say "a small research model") |
| kind | graph network on a globe-covering mesh | transformer, three sizes down and up | transformer, down and up |
| blocks | 16 | 48 | 32 |
| weights | 36.7 million | 1.3 billion | 89 million |
| grid, step | 0.25°, 6 h | 0.25°, 6 h | 1.5°, 24 h |
| training cost | 896 TPU-days | 600 A100-days | 5 A100-days |

All three read the weather at **two** times (now and one step before). Stages: Aurora X1-6, 7-16, 17-24, 25-32, 33-42, 43-48; Arches 1-4, 5-16, 17-28, 29-32.
Evaluation: 48 runs, the 10th of every month of 2020 at 00/06/12/18 UTC. Translators trained on 2020 too (about 1,170-1,460 samples). Maps shown: one
forecast, valid 12 UTC on 10 March 2020.

## Numbers (our curve readings: `data/curves.json`, from Figs. 5, 8, 10)

- **Skill by depth** (Fig. 5). Loss falls with nearly every block. Exception: the last block of Aurora's first stage (block 6) is slightly worse, in all
  runs. Nearly a straight line for GraphCast and Aurora; biggest gains at the start of each stage; ArchesWeather's last **four** blocks make the biggest
  drop. Error score of 1 = "nothing changes" (persistence). Height of the mid-level pressure surface (500 hPa geopotential) and sea-level
  pressure are good early; **humidity** improves mostly late. GraphCast, share of the do-nothing error left, 500 hPa height: 0.33 at X0 → 0.01 at the
  end; humidity 0.67 → 0.11 and still ~0.42 at block 8.
- **No blocks at all** (X̃₀, Figs. 5-6). Error is **30-70 %** of the do-nothing forecast for most variables in GraphCast, 50-85 % in Aurora, 60-80 % in
  ArchesWeather: a bigger cut than any single block. How well its *change map* matches the full model's (pattern correlation, mean of 48
  runs): 500 hPa height **0.82 / 0.61 / 0.61**; 2 m temperature **0.94 / 0.45 / 0.46**; others about 0.45-0.86. GraphCast is told the
  sunlight (radiative forcing) explicitly, the authors' likely reason for its temperature head start.
  Shows the mid-latitude waves moved downstream, and (GraphCast, Aurora) the twice-a-day **atmospheric tide**.
  Why it's surprising: with no blocks, points on the mesh can't swap information. The authors' suggestion: two input times give the trend, the encoder and decoder
  see a small neighbourhood, and the model knows place, hour and season. "May", not proven.
- **Coarse to fine** (Figs. 7-8). GraphCast's corrections over Europe and the Atlantic: up to ~300 m²/s² in the first blocks → ~40 late; 10 m wind ~4.7 →
  ~1.3 m/s. Average wavenumber of each correction (bigger = finer), first → last: 500 hPa height 13→71, 27→107, 12→25; 10 m wind 50→69, 72→357, 18→37.
  Wavenumber → half a wave at the equator ≈ 20,000 km / number: 13 → ~1,500 km, 71 → ~280 km (our arithmetic). GraphCast climbs smoothly; the
  others jump at stage edges; **Aurora steps back to bigger patterns** when it reaches its coarsest stage. Fronts south of Greenland show up in *early* wind corrections already and
  are sharpened by later ones: never say "fronts only appear late".
- **Balance** (Figs. 9-10). Away from the equator, large-scale wind runs nearly *along* the pressure contours (geostrophic balance: pressure push against
  the Earth's rotation). Ratio of the leftover wind to the balanced wind, 500 hPa: large scales (wavenumber ≤ 20, half a wave ≥ ~1,000 km) ≤ 0.2 from
  the start (ArchesWeather 0.3 → 0.25 → 0.2); small scales drop ~30 %: GraphCast 0.72 → 0.55, Aurora 0.81 → 0.54, ArchesWeather 0.68 → 0.48;
  real-atmosphere estimate (ERA5) 0.56. Tropics (20° S-20° N) left out. Full models match ERA5 once ERA5 is smoothed to their own sharpness.

## Accuracy notes

- "Encoder-decoder only" maps include the trained translator for X̃₀. Say "with a translator, but none of the sixteen blocks". A bigger caveat than it looks: some of the credit may be
  the translator's, though it only works point by point.
- Not "every block": *nearly* every block.
- Training and test days are both from 2020 (our caveat; the paper doesn't discuss it). The translators have never seen another year.
- "Best possible prediction" (the paper's phrase) oversells: an affine readout may miss what is there in a tangled form (the authors say so).
- "Universal" is a hint from three models, not a law. Alignment of the numbers' statistics can be dominated by a few loud directions; ArchesWeather aligns less.
- Corrections are differences between two separately translated maps, so a change of translator can show up too.
- Balance isn't proof of knowing physics: the training data are balanced already, and smoother maps look more balanced.
- The maps are *changes from the latest input weather*, not the weather itself. Red = rises, blue = falls. GraphCast and Aurora panels share a scale (±971 m²/s², ±14.8 K);
  ArchesWeather's is its own (24 h step; ±2,798, ±13.5 K). "500 hPa height" in words: "how high the middle of the atmosphere sits", or "pressure about five kilometres up".
- **Conflict note for show notes:** the authors used Claude Code for parts of the analysis and plotting code, and Claude for text suggestions; our voice and scripts are made with AI tools, including Claude.

## Wording rules

- Keep at most: **translator, blocks (or stages), balance**. Translate the rest: latent state = "the half-finished numbers"; encoder = "the part that reads the map in"; decoder = "the part that
  draws the map"; persistence = "saying nothing will change"; wavenumber = "the size of the patterns"; geostrophic = "wind running along the pressure lines".
- "Thinking", "sketch", "belief" only as our picture, flagged once. Prefer "half-finished forecast".
- Plain concrete titles with "this AI".

## The shared graphics (`videos/decokit.py`): the point of this set

The owner asked for **nice graphics that illustrate the concept**. The PDF's figures are high-resolution colour-filled maps, so `extract_paper.py` turns
their colours back into values and we redraw them: lit globes, glass panes, close-ups. Tag them "maps redrawn from the paper (Fig. 6)".
What is real: for each model and variable, the input change, the no-blocks map and the full map (global); GraphCast blocks 1, 2, 14, 15 (Atlantic and Europe).
What is ours: anything *between* those (`grow`, tag `BLEND`), the wind particles (`Wind`, tag `ILLUS`). Never present a blend as a decoded stage.

## The set (plan, Dec 18, 2026)

| piece | question | shape, host | experiment |
|---|---|---|---|
| `videos/build` | What does a half-finished AI forecast look like? | journey down through the stages; Bella | the lit globe and glass panes; score `cascade` |
| `videos/skip` | What if you skip the whole middle? | a puzzle and its explanation; Michael | a cut-away machine; score `dawn` |
| `videos/three` | Do three very different AIs work the same way? | three rooms, one comparison; Bella | a triptych and wind particles; score `velours` |
| `pods/episode` | How does a machine get from today's weather to tomorrow's? | one story; Bella (vox) | sound motif: a chord that fills in from low notes to high |
| `shorts/*` | one idea each, two per video | | |
