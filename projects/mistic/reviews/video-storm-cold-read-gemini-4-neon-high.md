### 1. Stop at ~220 words (end of `[Aurora]`)
AI weather models like Microsoft’s Aurora underestimate peak winds in strong hurricanes by over 20 mph a day ahead, which could make people stay when they should evacuate; researchers edited Aurora’s internal numbers to fix this, then checked the result with a satellite. **Guessing:** what those "numbers" physically represent, and why a "three days out" hook suddenly shrinks to "a day ahead." **Fix:** Cut "three days out" or align the lead times.

### 2. Stop at ~450 words (mid-`[Rivals]`)
First, they found internal map values associated with strong storms and manually turned them up mid-forecast—which failed because those locations were scattered globally and didn’t move with the storm. Next, they inserted a small self-adjusting step inside the model that learns from past storm records, cutting peak-wind error by a quarter; seeding it with the first method’s locations worked no better than random numbers.

**Where my picture broke:** *"A small patch, added at one point inside Aurora."* Followed by *"it began from the spots that the first idea had found."* "Patch" sounds like a map square; I cannot reconcile one insertion point with scattered global spots. **Fix:** Cut the head-start/random-start test completely.

### 3. Section-by-section audit
- **`[ColdOpen]`** Understand: AI under-predicts hurricane wind; internal edit helped wind, satellite caught something. Q: Why care? Supplied: none. Transition: start.
- **`[Title]`** Understand: Author/date. Q: Source? Supplied: none. Transition: dead stop (*"...looked at the whole storm."* → *"The paper is by Philine Bommer..."*). **Fix:** Cut narration; show citation on-screen only.
- **`[Aurora]`** Understand: 6-hour iterative globe grid; ~10 m/s low on Atlantic 1-day peak wind. Q: How big is the error? Supplied: why recursive steps drift. Transition: fine (*"...December 2026."* → *"The AI is called Aurora..."*). **Fix:** Cut "out to five days" since every later number is 1 day.
- **`[Push]`** Understand: Boosting correlated cells failed (unlike El Niño); picked dots are global and static; moving them still failed. Q: Does a naive push work? Supplied: El Niño is stationary; what the unmentioned dashed box means. Transition: clear (*"...usually too low."* → *"The first idea is simple."*). **Fix:** Cut El Niño and the unexplained dashed box.
- **`[Patch]`** Understand: Trainable insert cuts 1-day wind error ~25% (shown on Florence). Q: What works instead? Supplied: train/test split. Transition: clear (*"It still wasn't enough."* → *"So they tried something that can learn."*). **Fix:** Replace "at one point" with "at one step in its loop."
- **`[Rivals]`** Understand: Random start ties guided start; a plain linear correction beats or ties the patch across all six basins. Q: Does it beat simple baselines? Supplied: linear regression. Transition: clear (*"...about a quarter."* → *"That's a real gain. But..."*). **Fix:** Cut the random-start rival.
- **`[Pressure]`** Understand: Linear scaling leaves pressure untouched; the patch drops pressure with wind in ~8/10 cases. Q: Why touch internals if the line wins? Supplied: hurricane wind–pressure coupling. Transition: strong (*"...no clear difference."* → *"So why go inside at all?"*).
- **`[Satellite]`** Understand: Radar on Grace shows the patch boosts wind (miss 12→10 m/s) but blurs the eyewall into blocks; map match drops ~0.8→~0.6. Q: Is the storm spatially right? Supplied: eyewall anatomy, spatial correlation. Transition: clunky (*"One more witness."* → *"Satellites with radar..."*). **Fix:** Cut "One more witness" and the 12→10 m/s line (clashes with `[Aurora]`'s 10 m/s baseline).
- **`[Verdict]`** Understand: Wind improved, shape worsened; training on satellite maps barely helped. Q: Takeaway? Supplied: metric gaming. Transition: clean (*"...about point six."* → *"So, can you fix..."*).
- **`[Questions]` & `[End]`** Understand: Reflection prompts and link. Q: None. Supplied: none. Transition: abrupt lecture (*"...the pressure, and the shape."* → *"Two questions to think about."* → *"That's all for now."*). **Fix:** Cut `[Questions]`.

### 4. Undefined or slippery terms
- *"numbers it was working with"* / *"own set"* (hides abstract features behind a physical-map metaphor).
- *"patch, added at one point"* (vague architecture).
- *"official storm records"*, *"test storms"* (unexplained evaluation split/source).
- *"match between the two wind maps... point eight to about point six"* (unnamed metric; 0.6 vs 0.8 means nothing without knowing the scale).
- **Worse in the second half?** Less ML vagueness, worse evaluation vagueness (unnamed map metric, sudden shift from 10 m/s to 12 m/s baseline, dense report-card/bar visuals). **Fix:** Name "pattern match" qualitatively ("dropped sharply") and cut 0.8/0.6.

### 5. Visual-dependent & number-heavy lines (podcast lens)
- *"Inside, its numbers are laid out like a map. Every spot on the globe has its own set."* (grid)
- *"Look at the world now... six hours later... out to five days... a day ahead... ten metres a second... twenty miles an hour"* (6 numbers in `[Aurora]`).
- *"These dots are the spots it picked... They're scattered all over the world."* (visual deictic; dead in audio).
- *"This is Hurricane Florence... Here's Aurora's own forecast... And here's the same forecast..."* (purely visual).
- *"This is Hurricane Grace... Here's Aurora's forecast... And here it is with the patch."* (purely visual).
- *"Over more than a hundred satellite images, the miss... shrank, from twelve metres a second to about ten... If one is a perfect match, it fell from about point eight to about point six."* (6 numbers in two sentences). **Fix:** Cut 12→10 and 0.8→0.6; describe map differences verbally.

### 6. Zone-out point
First half of **`[Rivals]`** (*"First, the patch had a head start..."*). My mental model is already broken, and an ablation detour stalls momentum before the actual rival (the straight line) arrives. **Fix:** Delete that paragraph.

### 7. Plain-language summary
- **Problem:** Microsoft’s Aurora weather AI under-predicts peak winds in strong hurricanes (~20 mph low at 1 day).
- **Method:** Researchers tried manually boosting storm-correlated internal values, then inserting a small trainable adjustment inside Aurora trained on past peak-wind records, tested against a simple linear rescaling of the final wind output.
- **Result:** Manual boosting failed. The trainable adjustment cut peak-wind error ~25% and kept core pressure physically linked to wind (~8/10 cases), whereas linear rescaling matched or beat it on wind alone without fixing pressure. Satellite radar showed the adjustment smeared the storm’s tight wind ring into blocks, worsening spatial accuracy.
- **Still unproven:** Whether far more satellite training maps (or another internal method) can fix wind, pressure, and shape simultaneously, and whether any gain holds at multi-day evacuation lead times.
