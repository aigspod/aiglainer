### 1. Stop at ~220 words
**Problem:** Using AI to invent plausible hourly rainfall from a daily total without faking certainty. **Why care:** Guessing—nothing before word 220 explains why hourly rain matters today.
*Fix:* Move one sentence on floods/climate storage into *Cold open*; cut *Welcome*'s teaser.

### 2. Stop at ~450 words
No method has appeared yet—only why daily averages erase extremes and the start of a grading analogy. The picture didn't break; it hadn't started.
*Fix:* Cut half of *One number a day* and *The safe answer* so the method begins by word 300.

### 3. Section-by-section
- **Cold open:** Daily totals hide hourly timing. *Q:* How to recover lost hours? *Supplied:* Nothing.
- **Welcome:** Paris AI preprint (Nov 2026) tackles this honestly. *Q:* What's the paper? *Supplied:* Preprint = unreviewed. *Move:* `"hours that nobody kept?"` → `"Hi, and welcome."` Clear.
- **One number a day:** Climate sims drop hours for storage; extremes matter; averages are many-to-one. *Q:* Why is data missing? *Supplied:* Storage limits. *Move:* `"start with the notebook."` → `"You might think this is an old problem."` Slight jolt.
- **The safe answer:** Penalizing big misses pushes single-guess AI into fake drizzle. *Q:* Why do standard models fail? *Supplied:* Squared-error averaging. *Move:* `"One line in the notebook."` → `"Let's hire a writer."` Abrupt; add a one-line bridge.
- **Giving and taking:** MUNDO shifts rain across hours so the daily sum is exact, trained on 37 yrs of European weather + context. *Q:* How does it work? *Supplied:* Reanalysis data. *Move:* `"anything was uncertain."` → `"So, a better writer."` Smooth.
- **Roll the dice:** Random seeds yield a 24-day ensemble; scored on accuracy and spread; agreement = certainty. *Q:* How show uncertainty? *Supplied:* Ensemble sampling. *Move:* `"every spot on the map."` → `"Now for the part that fixes the safe writer."` Clear.
- **Morning and afternoon:** Recursive splitting beat one-shot on weather (12% less error, smoother) but is 4× larger; on a size-matched fluid test, splitting *raised* error 23%. *Q:* One-shot or step-by-step? *Supplied:* Parameter confound. *Move:* `"all in one go?"` → `"Because twenty-four hours..."` Clear.
- **Less than no rain:** Zero-sum shifts caused >25% negative-rain hours; iterative clipping fixed it and cut error. *Q:* What's the bug? *Supplied:* Non-negativity. *Move:* `"tell you about a bug first."` → `"I said the writer gives and takes."` Forced interruption.
- **How sure are you?:** On the fluid, splitting traded accuracy for honest 90% intervals; on weather, spread hit ~80% of ideal vs ~50% for rivals. *Q:* Why split if error rose? *Supplied:* Calibration vs accuracy. *Move:* `"promise about everything."` → `"Right. Back to that fluid..."` Whiplash.
- **Does it always win?:** Beat diffusion-like rivals on European weather (~20% lower error, 1–4 passes vs 25) and captured land/sea temperature contrast; lost on a chaotic 36-number ring. *Q:* Does it always win? *Supplied:* Diffusion models, Lorenz-96. *Move:* `"managed around half."` → `"About those other systems."` Clear.
- **Exactly, and not exactly:** "Exact" means only the daily mean; one sample looks falsely real; untested on climate sims. *Q:* Caveats? *Supplied:* Domain shift. *Move:* `"when nothing happened."` → `"Before we finish..."` Clear.
- **The notebook, again / A question:** Summary and outro. *Move:* Both clear.

### 4. Undefined terms / metrics
`preprint` (only "early days"), `MUNDO` (never expanded), `error` (12%, 23%, a fifth—metric unnamed), `spread` (`"eighty percent as wide as it should have been"`—baseline undefined), `passes` (25 vs 1 vs 4—cost unclear). **Worse in second half?** Yes; first half is jargon-free, second half stacks undefined percentages.
*Fix:* Cut `passes` and `"eighty percent"`/`"half"`; just say "faster" and "less overconfident."

### 5. Visual / multi-number lines
- `"A day becomes two halves. Two halves become four quarters. Four become eight, so you're down to three hours each. Then every one of those is split in three..."` (6 numbers)
- `"In one version they pop up here. In the other, they're over there."` (unseen map)
- `"ninety percent sure... a thousand times... nine hundred times... seven hundred times"` (4 numbers)
- `"twenty-five passes... takes one... takes four."` (3 numbers)
- `"A flat line, with the smallest ripple."` (graph)
*Fix:* Say "halves, quarters, down to hours"; change `"here/over there"` to "in different places"; cut `1000/900/700` to "nine times in ten, not seven."

### 6. Where I'd zone out
The **Morning and afternoon → Less than no rain → How sure are you?** detour. Pausing a fluid-test contradiction for a negative-rain tangent makes a driver drop the thread.
*Fix:* Move *Less than no rain* right after *Giving and taking* so the splitting sections run back-to-back.

### 7. Plain-English summary
- **Problem:** Climate models save daily averages, erasing hourly extremes; single-guess AI averages into fake drizzle.
- **Method:** MUNDO shifts values across hours while keeping the daily sum exact, clips negatives, and uses random seeds to generate a 24-day ensemble—all at once or by recursive splitting.
- **Result:** Beats diffusion-like rivals on European weather faster and with better-calibrated uncertainty (splitting improves honesty, though it can raise average error), but loses on a chaotic toy ring.
- **Unproven:** Untested on real climate simulations without ground truth; weather win from splitting is confounded by 4× model size.
