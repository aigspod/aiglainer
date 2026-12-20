# Paper review: Claude Sonnet (Dec 20, 2026), condensed from its report

Given the full manuscript text. It could not view the figures, so it judged Figs. 3, 6 and 7 from captions and text.

## Where the text and tables part ways

- Abstract, "better ... predictive coverage" with recursion: lower coverage error in only 23 of 44 AutoSim settings (D.2); single-step is lower in 6 of 8 Lorenz disaggregation settings (D.1).
- "Generally outperforms flow-based baselines": flow matching has the lowest CRPS in all six chaotic Lorenz-96 disaggregation settings. Under Lorenz interpolation, recursive MUNDO loses to both flow baselines
  (0.1112 vs 0.0906, 0.0774; Table 2). At F=64, N=64 flow matching edges single-step (0.2747 vs 0.2772).
- "Single-step already outperforms every baseline on all systems" (Sec 4.2) holds for the benchmark tier only. Chaotic tier (Table 17): flow matching wins advection-diffusion disaggregation and both Navier-Stokes tasks.
- "Keeps realistic temporal structure": not on chaotic Navier-Stokes (t1 1.24, 1.26), nor on ERA5 interpolated rain (t1 1.16 steps, 1.36 single, 0.94 flow; Table 16).

## Confounds

- ERA5: four 57.4 M networks against one; the authors say the hierarchy can't be separated from the capacity (C.4). 96 windows, one seed.
- Recursive variants are chosen on validation data per setting; single-step gets no such choice (B.5).
- FlowDPS on ERA5 interpolation (0.3918) is worse than a straight line (0.2204): a weak rival there.

## "Exact"

Each block's average is reproduced, for noise-free input. Not the true hours. Raw rain is negative for 28 % / 24 % of pixel-hours before the fix. The rivals are made exact too, by projection.

## The 24-hour split

Table 1's list (2, 2, 2, 3, "from coarse to fine") gives 12 h, 6 h, 3 h, 1 h. The paper never writes it out. One level per prime factor is a convention (B.4), not tuned for a day.

## Safe wording it asked for

Per-pixel averages; seven variables together; neighbouring days, calendar and static maps also go in; averages match (not sums); more splits gave better calibration at some cost in accuracy; "usually, and clearly on ERA5".

## Angle it suggested

"More honest, not always more accurate": single-step is the sharper guess, recursion the better-calibrated crowd, and flow models win some chaotic cases.
