# mundo

*MUNDO: a multiresolution generative framework for temporal downscaling*, Aymeric Delefosse, Manon Tavernier (equal contribution), Julie Keisler,
Anastase Charantonis, Dominique Béréziat (Inria ARCHES; Sorbonne Université, CNRS, LIP6; Paris). arXiv:2611.30868**v1**, 23 Nov 2026; a preprint.
[arxiv.org/abs/2611.30868](https://arxiv.org/abs/2611.30868). Code: github.com/dataymeric/mundo. These pieces are unofficial and not made by the
authors. Layout and commit rules: [../AGENTS.md](../AGENTS.md).

**An aigs pod extra**: no "/mull/", "journal club", "before the meeting" or "see you at the desk". HUD `mundo  ·  an explainer`. End on a question "to
think about". House audio: `duck_db` 8-10, `duck_ramp` ~1.2, 1.5-2.5 s fade at the end. Say "the authors". Never name the owner's group or projects.

## The paper in one breath

Weather and climate archives often keep only a summary of time: one average per day, or one snapshot per day. The hours in between are gone, and many
different days would give the same summary. MUNDO is an AI that writes the missing hours back. It doesn't give one answer, it gives many plausible
ones, and **every one agrees exactly with what was kept**. It can do the whole day in one go, or in steps: a day into halves, halves into quarters,
and so on down to the hour, each split agreeing exactly with the piece it came from.

## How it works (Sec. 3)

- Two ways to lose time: keep an **average** ("disaggregation" undoes it) or keep **snapshots** ("interpolation" undoes it). One method for both; a
  separate model is trained for each.
- Every answer = **a plain, flat reconstruction that matches the record + wiggles that add up to nothing** (Eq. 9; "the null space"). For an average, the
  wiggles in a day sum to zero; for snapshots, they are zero at the kept moments. A one-line subtraction guarantees it.
- A roll of the dice (random noise) goes in, one version of the day comes out; roll again, another. One pass through the network per version for the one-go model, one pass per split for the steps.
- Trained with a score that rewards being close to the truth **and** being spread out enough (the energy score, two draws at a time).
- **Steps** ("recursive"): for 24 hours the factors are 2, 2, 2, 3 (Table 1, "applied from coarse to fine"): 1 day → 2 × 12 h → 4 × 6 h → 8 × 3 h → 24 × 1 h. Four networks, one per split.
- Best single guess = the likelihood-weighted average of the possible days, **if big misses are squared**: it matches the record, and across many days varies too little by exactly what the record leaves open (Sec. 3.3, the "variance deficit"). It can be an ordinary day; the two-storm example is a case where it can't.

## Numbers

**Real weather** (ERA5 over Europe, 25W-45E, 35-72N, 0.25 degree, 7 surface variables incl. rain; train 1979-2015, test 96 days in 2019-2022, 24 versions per
day, **one training run**). Error score CRPS (lower is better), Table 3:

| | day's average kept | snapshots kept |
|---|---|---|
| MUNDO, in steps | **0.0961** | **0.0929** |
| MUNDO, one go | 0.1089 | 0.0937 |
| better flow-based rival | 0.1376 | 0.1397 |
| smoothest curve / straight line | 0.1841 | 0.2204 |

One go beats the better flow rival by 21 % and 33 %; steps cut a further 12 % (average kept). Spread-to-error (1 is honest): steps 0.79 / 0.81, one go 0.75 /
0.68, flow 0.48-0.55 / 0.31-0.53: **still overconfident, less so**. Hour-to-hour jitter against the truth (1 is right): steps 1.01 / 1.04, one go 1.19 / 1.27.
Time per version: 0.13 s one go, 0.5 s steps, about 3.2 s for the flow rivals (Table 13). Training: 90 GPU-hours for steps, 23 one go, 11 flow.

**Daily temperature cycle** (Fig. 16, our readings, `data/curves.json`): inland pixel 47.5N 8E real swing −3.5 to +4.2 K, steps −3.8 to +4.2; an ocean pixel
55N 15W only about ±0.1 K, and the AI keeps it nearly flat.

**Rain** (Table 16, App. B.3): average kept, before a fix, 28 % (steps) and 24 % (one go) of hour-pixels came out **negative**; several others 17-21 %, CDF-t none. Fix: lower every hour of
the day by the same amount, cut at zero, until the average matches again. For snapshots, negatives are just cut to zero.

**Toy weather** (Lorenz-96, Table 2, Figs. 3, 8): 36 visible numbers round a ring (each coupled to 32 hidden fast ones). Average kept: plain **flow matching beats MUNDO** (0.18 vs 0.23), in all six chaotic
settings. Snapshots kept: MUNDO one go is best in the main setting (0.053 vs 0.077), but at the strongest chaos (F=64) flow is slightly ahead. Jumpiness score, snapshots kept (1 is right; it averages square roots, so it isn't "74 % more"): flow 1.74, MUNDO 0.99-1.00.
Recovered from Fig. 3: the 16 drawn versions' window averages all equal the observed ones to within our reading error (about 0.2 in 12).

**Four fluids** (64 × 64 simulations, Table 4): MUNDO one go beats every outside rival on all four in the main setting, and beats the steps in 7 of 8 comparisons (Table 4). **Steps usually make the error a little worse and the honesty
better**: on swirling fluid, going from 1 to 5 levels raises the error 23 % while the coverage miss falls from 0.095 to 0.020 (Fig. 7, Table 8). Steps win on error in some
of the least predictable simulations when only the average is kept, and on ERA5 overall.

## Accuracy notes

- **It doesn't see only the average.** On ERA5 it also gets the neighbouring days' averages, the hour and day of year, and fixed maps (height, land/sea, latitude, longitude), and it fills in all seven
  variables together (App. C.3). The average is kept **for every spot on the map**, not one for Europe. Say this once in every piece that shows the rain.
- Say "the hours **average** back to the record", not "sum" (for rain, amounts and averages are the same statement; "the day's total" is fine for rain).
- **Where rivals win:** flow matching, average kept: all six chaotic Lorenz-96 settings; chaotic advection-diffusion and chaotic Navier-Stokes (Table 17, also snapshots on Navier-Stokes). The "wins all four fluids" line is only the main
  (benchmark) tier. In Lorenz-96 snapshots the stepwise model loses to both flow rivals (0.111 vs 0.091, 0.077).
- **Steps and honesty:** with the average kept, coverage is better with steps in only 23 of 44 fluid settings (the spread-to-error ratio in 37 of 44); with snapshots, 35 and 25 of 44, and one go has the better coverage in 6 of 8 Lorenz settings with the average kept. "Often", never "always".
- The order 2, 2, 2, then 3 is Table 1's, whose caption says "from coarse to fine". Fig. 7 (1 to 5 levels) is a **fluid simulation**, never the weather. On ERA5 only one go and four steps were compared.
- Credit the 21 % and 33 % to **one go**; the steps add 12 % more (average kept) and almost nothing (snapshots kept).
- Splitting rain while keeping the total is an old idea (random cascades, App. A.1); what's new is the combination: learned, exact at every split, both kinds of record.
- Fig. 16's grey range is ERA5's day-to-day variation, not the AI's uncertainty; its lines are averages over the test days. Its panel (c) says "3 days", unexplained.

- **"Exact" means it agrees with the record, not that it is right.** The hours are plausible, not recovered. "Exact" is to 1 part in 10,000 in standardized units.
- MUNDO-in-steps has exactness built in; one-go MUNDO trains without it and is corrected afterwards. **The rivals were corrected the same way**, so all learned methods in the tables match the record.
  Exactness is not why MUNDO scores better. The novelty claim is narrower: both kinds of record, one method, no iterative solver.
- On ERA5 the stepwise model has **four networks, four times the parameters and training**. The authors say this comparison can't separate the steps from the size.
- The table's record was made by averaging ERA5 itself. Filling in climate projections is **future work**; not tested. ERA5 is a reconstruction (model + observations), not raw observation.
- Only means and snapshots tested. Never min/max, never months, never 6 h → 1 h on ERA5.
- Best coverage on ERA5 snapshots is flow matching's by a hair (0.150 vs 0.151).
- Oddities in the paper: Figs. 5 and 10 label the snapshots "y = A_avg x" (a slip). Table 16 gives rain errors of 0.16-0.30 "mm/h" while Fig. 12g shows about 0.06-0.10 mm/h: don't quote either.
- Rain maps: the colour bar stops at about 0.95 mm/h, so recovered values are capped. Shown hours: 00, 06, 12, 18, 23 UTC; the paper gives no date.
- The authors used AI tools for code, drafting, editing and figures (their statement, p. 11). Our voice and scripts are made with AI tools, including Claude.

## Wording rules

- Keep at most: **average, version, split**. Translate: disaggregation = "from the average"; interpolation = "from snapshots"; ensemble = "many versions"; CRPS = "the error score"; spread-skill = "is the
  spread honest?"; flow matching / FlowDPS = "a popular kind of image-making AI" / "rival AIs"; null space = "wiggles that cancel out"; reanalysis = "a reconstruction of past weather".
- "Writes back", "fills in", "a plausible day". Never "recovers", "reveals" or "brings back the real hours".
- MUNDO may be named once or twice (say "moondoh"; it is Spanish and Portuguese for "world", our remark); otherwise "this AI".
- Plain concrete titles with "this AI".

## Graphics: the lead, and the words follow

The owner loved "Watch This AI Build a Forecast" above all for **crisp, engaging animation**. `extract_paper.py` recovers real rain maps, fluid fields, curves and coastlines; `videos/mundokit.py` draws them:
a tilted, lit Europe with rain falling on it, glass cells of water, glowing threads. Real: the shown hours, curves and members. Ours: motion between shown hours (tag `BLEND`), falling drops, water cells (tag `ILLUS`).

## The set (Dec 20, 2026)

Links and release dates: the `AGENTS.md` of each kind.

| piece | question | shape, host | experiment |
|---|---|---|---|
| `videos/day` | Can you get a day back from its average? | journey from one flat map to 24 hours; Bella | rain falling on a tilted Europe |
| `videos/halves` | Why not guess 24 hours at once? | a walk down the splits, then what they cost; Michael | one body of water, cut again and again |
| `videos/average` | Why is the single best guess wrong? | a puzzle: the safest answer is a day that never happens; Bella | threads and fluids |
| `pods/episode` | How do you write down hours nobody kept? | one story; Bella (vox) | sound motifs: showers of noise, a note that splits |
| `shorts/*` | one idea each, two per video | | |
