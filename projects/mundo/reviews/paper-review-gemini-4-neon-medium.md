## 1. The Paper in Five Plain Sentences

1. Weather archives and physics simulations often store only sparse snapshots or daily averages, erasing the fast dynamics in between (Sec. 1, Fig. 1, p. 1).
2. Reconstructing those missing steps is one-to-many, so a single "best average" guess is too smooth and misses real variability (Sec. 3.2–3.3, Eq. 7, p. 4).
3. MUNDO is a generative model that adds learned, randomized fluctuations inside the mathematical "blind spot" (null space) of the coarsening rule, keeping every sample consistent with the saved record (Sec. 3.1, 3.5, Eq. 9, pp. 3–4).
4. Rather than jumping straight from coarse to fine, recursive MUNDO refines step-by-step across intermediate resolutions, letting each level learn only the details lost between adjacent scales (Sec. 3.5, Eqs. 10–11, pp. 4–5).
5. Across Lorenz-96, four 2D physics simulations, and European ERA5 weather data, MUNDO samples far faster than iterative flow models and generally improves uncertainty calibration, though accuracy trade-offs depend on the system (Sec. 4.2, Tables 2–4, 13, pp. 7–9, 27).

## 2. Eight Facts or Numbers Most Worth Telling

1. **One blind-spot framework:** Both subsampling (interpolation) and block averaging (disaggregation) leave an $(N-n)d$-dimensional null space of unobserved sub-step fluctuations (Sec. 3.1, Eqs. 4–5, pp. 3–4).
2. **Exact variance deficit:** Any squared-error predictor underestimates variance by exactly $\mathbb{E}[\mathrm{Var}[\varphi(x)\mid y]]$, the unresolved variability (Sec. 3.3, Eq. 7, p. 4).
3. **6×–25× faster sampling:** On ERA5 ($149\times281\times7$ European grid, 24 h), MUNDO needs **1** (127 ms/member) or **4** (507 ms) network evaluations versus **25** (3,150–3,160 ms) for flow baselines (Table 13, p. 27).
4. **ERA5 skill gains:** At matched capacity (57.4 M parameters), single-step MUNDO cuts CRPS by **21%** (disaggregation) and **33%** (interpolation) over the best flow baseline; recursive MUNDO lowers disaggregation CRPS a further **12%** (Sec. 4.2, Table 3, p. 8; App. C.4, p. 26).
5. **Recovering hidden daily rhythms:** From daily means alone, MUNDO reproduces the amplitude and phase of the 2 m temperature diurnal cycle over land and the near-flat cycle over ocean (App. D.3.4, Fig. 16, pp. 35–36).
6. **Negative rain requires a second fix:** Before post-hoc projection, **27.9%** (recursive) and **23.9%** (single-step) of MUNDO's ERA5 precipitation pixel-hours are negative; nonlinear bisection (Eq. 19) restores non-negativity while preserving daily means (App. B.3, p. 21; Table 16, p. 33).
7. **Hierarchy trade-off:** On Navier–Stokes ($N=32$), increasing levels from $R=1$ to $R=5$ improves spread-skill ratio ($0.53\to0.70$) and coverage error ($0.095\to0.020$) but worsens CRPS by **23%** (App. B.4, Fig. 7, Table 8, pp. 21–22).
8. **Neighbor context matters:** Providing adjacent window averages cuts short-window ($N=8$) AutoSim disaggregation CRPS by **25–87%** (App. B.5, Table 9, pp. 22–23).

## 3. Weak Points and Traps

- **Text vs. tables on "exact by construction":** Abstract (p. 1), Sec. 3.5 (p. 4), and Table 5 (p. 17) label single-step MUNDO exact by construction ($\checkmark$), yet it is actually trained unprojected and projected post-hoc ($\checkmark^\pi$, Tables 2–4, App. B.3, p. 20) because in-loss projection worsens CRPS on all four AutoSim systems (Table 7, p. 21).
- **Where MUNDO loses:** Conditional flow matching beats both MUNDO variants in disaggregation CRPS on all **6 chaotic Lorenz-96** settings (Tables 2, 14–15, pp. 8, 30) and on chaotic/mild advection-diffusion and Navier–Stokes at longer windows (Tables 17a,c, 21a,c, 22a,c, 25a,c, 26a,c, pp. 37–42). App. D.2 (p. 32) flags advection-diffusion losses but omits Navier–Stokes.
- **Confounds:** ERA5 recursive MUNDO uses **4× more parameters** ($4\times57.4\text{ M}$, 90.1 H100 GPU-h) than single-step and flow baselines ($57.4\text{ M}$, 11.3–22.8 GPU-h) on **1 seed**, confounding hierarchy with capacity (Sec. 4.1, p. 7; App. C.4, p. 26; Table 13, p. 27). AutoSim recursive rows select plain vs. fine-tuned models on validation (App. B.5, p. 23; Table 11, p. 24).
- **What "exact" does/doesn't mean:** It means $A\hat{x}=y$ within $10^{-4}$ standardized units (App. C.5, p. 28)—**not** true trajectory recovery, PDE conservation, or non-negativity (rain needs Eq. 19, p. 21). Baselines also pass via post-hoc projection ($\checkmark^\pi$, Sec. 4.1, p. 6).
- **Not shown:** No noisy/nonlinear observations, no climate-model (CMIP6) projections (Sec. 5, p. 10), and no ERA5 multi-day seam tests (App. C.3, p. 26). Minor typo: Figs. 5b (p. 10) and 10b (p. 32) mislabel interpolation inputs as $y=A_{\text{avg}}x$.

## 4. Common Explainer Mistakes and Safe Wording

- **Mistake:** "MUNDO recovers the exact missing hours." → **Safe:** "It generates many plausible hourly histories that each add up to the saved daily average" (Sec. 3.2, 3.4, p. 4).
- **Mistake:** "Only MUNDO obeys the daily mean." → **Safe:** "Recursive MUNDO builds linear consistency into sampling; baselines can match it via post-hoc projection, at much higher sampling cost" (Sec. 4.1, p. 6; Table 13, p. 27).
- **Mistake:** "Splitting into halves always beats one-shot AI." → **Safe:** "Splitting usually improves spread calibration, while single-step MUNDO often achieves lower error, especially in interpolation" (Sec. 4.2, p. 7; Fig. 7, p. 22).
- **Mistake:** "It already downscales climate projections." → **Safe:** "It was tested on historical ERA5 reanalysis and simulations, not yet on climate-model archives" (Sec. 4.1, p. 6; Sec. 5, p. 10).

## 5. Draft Angles

- **A ("day"):** *Partly faithful.* MUNDO uses **7 coupled fields**, neighboring days' means, calendar time, and terrain—not rain alone (App. C.3, pp. 25–26)—and Eq. (9) yields 27.9% negative rain, requiring Eq. (19) (Table 16, p. 33). *Visual:* Pouring one daily bucket into 24 hourly glasses in many storm shapes (Figs. 1, 6, pp. 1, 10). *Change:* Show coupled fields, neighbor days, and the non-negative clamp; cite Table 16/Fig. 12g for rain, not Table 3 alone.
- **B ("halves"):** *Mostly faithful, with caveats.* ERA5 factors $24=2\times2\times2\times3$ (Table 1, p. 6), but Fig. 7 (p. 22) is Navier–Stokes ($N=32$), showing a calibration-vs.-CRPS trade-off, and ERA5 $R=4$ has 4× capacity (App. C.4, p. 26). *Visual:* A nested balance beam splitting bars $2\to2\to2\to3$ without shifting the fulcrum (Sec. 3.5, pp. 4–5). *Change:* Frame splitting as a calibration trade-off and separate Fig. 7 from ERA5.
- **C ("average"):** *Faithful except Fig. 16.* Sec. 3.3 (p. 4) and Fig. 3 (p. 8) show why averages blur and ensembles help, but Fig. 16 (p. 36) plots *mean* temperature cycles, not spread honesty. *Visual:* A blurry average storm vs. a fan of crisp tracks checked against reality (Fig. 3, p. 8). *Change:* Use SSR and coverage MAE (Eqs. 29–30, p. 27) for spread honesty; use Fig. 16 for recovering the daily rhythm.
- **Better angle ("One blind spot, two puzzles"):** Unify interpolation and disaggregation via the null space (Fig. 1, p. 1; Sec. 3.1, p. 3): whatever a coarse archive erases lives in a blind spot that MUNDO fills in 1–4 passes instead of 25–56 (Table 13, p. 27).

## 6. Six One-Idea Shorts

1. **Why Average Weather Looks Too Calm** — Squared-error averages erase real variance (Sec. 3.3, Eq. 7, p. 4).
2. **Filling the Archive's Blind Spot** — Null-space residuals keep records consistent (Sec. 3.1, 3.5, Eq. 9, pp. 3–4).
3. **One Day, Many Plausible Storms** — Disaggregating Europe's rain from daily means (Fig. 6, p. 10).
4. **Fixing AI's Negative Rain Problem** — Linear projections make negative rain; bisection fixes it (App. B.3, Eq. 19, Table 16, pp. 21, 33).
5. **Splitting Time, Trading Off Accuracy** — Why halving helps spread, not always error (App. B.4, Fig. 7, pp. 21–22).
6. **Is Your AI's Uncertainty Honest?** — Spread-skill ratio and coverage explained (App. C.5, Eqs. 29–30, Fig. 3, pp. 8, 27).
