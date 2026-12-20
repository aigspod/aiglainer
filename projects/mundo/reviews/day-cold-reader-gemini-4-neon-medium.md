**1. Stop at ~220 words (mid-`Rule`)**
Climate models save only daily average rainfall to conserve storage, hiding flood-causing hourly spikes; a Paris team built an AI to reconstruct plausible hourly rain from those averages. Clear—no guessing needed.

**2. Stop at ~450 words (end of `Negative`)**
Start with uniform hourly rain matching the daily average, then shift water between hours (keeping the sum fixed) using patterns learned from 37 years of hourly European weather plus daily wind, temperature, pressure, and adjacent days. Random draws yield different plausible days; any negative rain is zeroed out and deducted from wet hours.

Picture broke twice:
- `Compare`: *"The average gave that away."* Contradicts `Glasses`—a daily average alone can't time a moving rain band; wind and neighboring days did.
- `Negative`: *"Take water out of an hour that's nearly dry, and you get less than no rain."* Why would a model trained on real rain produce negatives? Nothing said it predicts unconstrained +/- adjustments.

**3. Section-by-section** *(Understood | Question | Supplied | Transition)*
- **ColdOpen**: Daily maps erase hourly rain; AI rebuilds it. | Hook? | None. | —
- **Title**: Nov 2026 preprint. | Status? | Preprint = unreviewed. | **No**: *"writes them back."* → *"Their paper came out..."* (kills momentum).
- **Why**: Storage forces daily averages; hourly peaks flood. | Why care? | None. | **No**: *"It's a preprint."* → *"Why would anyone..."* (`Title` broke the thread).
- **Glasses**: Many hourly splits share one average. | Why hard? | Non-unique inverse problem. | **Abrupt**: *"floods the street."* → *"Picture a day's rain..."*
- **Rule**: Zero-sum shifts learned from 37 years + extra weather variables. | How? | What "learned" means. | **Yes**: *"There are many."* → *"The AI starts..."*
- **Hero**: Rolling dice yields multiple valid hourly days. | Output? | None. | **Yes**: *"days before and after."* → *"So here's that flat map..."*
- **Compare**: Big fronts match truth; local showers vary. | Realistic? | Large-scale vs. convective weather. | **Yes**: *"different day comes out."* → *"And this is what really happened..."*
- **Negative**: Shifts cause negative rain; clipping fixes it. | Any bugs? | Additive adjustments. | **No**: *"doesn't pretend to."* → *"There was one funny problem."* (jerks back to plumbing).
- **Score**: 30% lower error on 96 unseen days; 6× faster than image-maker AIs. | How good? | Train/test split. | **Yes**: *"average fits again."* → *"How good is it?"*
- **Caution**: Exact average ≠ true day; untested on climate models. | Catch? | Domain shift. | **Yes**: *"need about three."* → *"One caution."*
- **Payoff**: Ensembles separate knowable from unknowable weather. | Takeaway? | None. | **Yes**: *"says that's next."* → *"So, can you get a day back..."*
- **End**: Asks viewer for use cases. | None. | None. | **Weak**: *"what we don't."* → *"Here's a question..."* (punt).

**4. Undefined terms, metrics, benchmarks**
- *"other AIs that work more like image makers"* (`Score`): vague; hides what baseline was beaten.
- *"error"* (`Score`): **major gap**. If local showers are rightly randomized (`Compare`), pixel-wise error is nonsensical—what metric dropped 30%?
- **Worse in second half?** Yes. First half is clean; second half hides technical claims behind fuzzy substitutes.

**5. (Podcast) Visuals / >2 numbers**
Video format, so map references work with animation. No line requires holding >2 numbers (`96 days` + `30%`; `0.5s` vs. `3s`).

**6. Where I'd zone out or stop**
- `Title`: abrupt speed bump after a sharp hook.
- `Score` + `Caution`: undefined *"30% lower error"* feels like hype, and *"hasn't been tried on a climate simulation yet"* undercuts `Why`.
- `End`: asking me to invent the application feels unfinished.

**7. Plain summary**
- **Problem**: Climate simulations save daily rainfall averages to cut storage, losing flood-producing hourly spikes.
- **Method**: Perturb uniform hourly rain with zero-sum shifts learned from 37 years of European weather (using daily rain, wind, temperature, pressure, and neighboring days), then zero out negatives and rebalance.
- **Result**: Captures large fronts, randomizes local showers; 30% lower (unspecified) error and ~6× faster than image-maker AIs across 96 unseen days.
- **Unproven**: Untested on climate simulations; unspecified error metric; unreviewed preprint.

**Smallest fixes (preferring cuts)**
1. **Cut `Title`**; fold *"it's still a preprint"* into `Caution`.
2. **`Compare`**: replace *"The average gave that away."* with *"Wind and neighboring days gave that away."*
3. **Move `Negative`** right after `Rule` (before `Hero`); cut *"Before it was fixed, about a quarter of the hours came out negative."*
4. **`Score`**: qualify *"error"* in 3–5 words (e.g., whatever ensemble/distribution metric the paper uses).
5. **Cut `End`'s question**; end on `Payoff` plus the paper link.
