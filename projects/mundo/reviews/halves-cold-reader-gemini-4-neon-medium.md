**1. Stop at ~220 words (mid-*Cascade*)**
This is about reconstructing missing hourly weather from daily averages—which farmers and flood planners need because storage limits discard hourly data—by repeatedly splitting the day into smaller chunks. No guessing needed, though I don't yet know why splitting beats guessing all at once.

**2. Stop at ~450 words (end of *Fluid*)**
Instead of guessing all 24 hours at once, separate programs divide the day step-by-step (halves, quarters, eighths, hours) while keeping the overall average exact. It beat a one-shot rival on European weather, but was four times larger; in a size-matched fluid test, splitting actually increased error.
Picture broke at: *"So here's a fairer one. Swirling fluid, in a computer."* Suddenly we're in a simulated fluid with five splits instead of four, with no clue whether we're splitting space or time, or what "error" means when many answers are valid.

**3. Section-by-section**
* **ColdOpen:** Understand: iteratively split a day's rain into 24 hours. Q: What's the hook? Supplied: volume vs. rate. Transition: N/A.
* **Title:** Understand: Paris preprint, Nov 2026. Q: Who/when? Supplied: preprint = unreviewed. Transition: No—*"One split at a time."* → *"It comes from a team in Paris."* Kills momentum. **Fix:** Cut; put in description.
* **Why:** Understand: archives store daily averages; users need hours; many days fit. Q: Why is weather missing? Supplied: nothing. Transition: No—*"November 2026."* → *"Why would weather go missing?"* (Fixed by cutting *Title*.)
* **Cut:** Understand: first split creates two conserved, non-deterministic halves. Q: How does a split work? Supplied: stochastic sampling. Transition: Yes—*"fit the same average."* → *"So, the first split."*
* **Cascade:** Understand: 2→4→8→24 hours, one AI per level. Q: How do we reach 24? Supplied: how an AI "decides." Transition: Yes—*"average out to the day."* → *"Now do it again."*
* **Promise:** Understand: zero-sum splits preserve the exact daily average. Q: Why does it work? Supplied: whether the one-shot rival breaks this (never stated). Transition: Weak—*"one hour against the next."* → *"And here's what makes it work."* **Fix:** Cut "here's what makes it work"—you never prove conservation caused the win.
* **Race:** Understand: splitter had 12% lower error and smoother hour-to-hour changes over Europe. Q: Does it beat one-shot? Supplied: what "error" measures on random samples. Transition: Yes—*"day's number back. Exactly."* → *"But is it better?"* **Fix:** Cut the "fifth too much" line; name the error in two words (e.g., "average error").
* **Catch:** Understand: 4 splits = 4× bigger model, confounding the win. Q: Was the race fair? Supplied: why they didn't shrink each AI to 1/4 size on weather. Transition: Yes—*"almost spot on."* → *"But there's a catch..."*
* **Fluid:** Understand: size-matched fluid test makes 5 splits 23% worse on error. Q: What happens at equal size? Supplied: how fluid splits map to weather. Transition: Jarring—*"That race can't tell you."* → *"So here's a fairer one. Swirling fluid..."* **Fix:** Cut the five-split detail; frame it in four words ("a simpler flow simulation").
* **Honest:** Understand: multiple runs yield uncertainty ranges; splitting is better calibrated. Q: Why isn't higher error fatal? Supplied: spread = confidence interval; 23% worse isn't "a little." Transition: Yes—*"It isn't."* → *"Because this AI gives you many versions..."* **Fix:** Cut *"A little further off"* (contradicts 23%).
* **Payoff:** Understand: splitting trades accuracy for calibrated uncertainty. Q: When to split? Supplied: nothing, though *"usually"* overclaims from one toy test. Transition: Yes—*"more honest about it."* → *"So should you guess..."* **Fix:** Replace *"usually"* with *"can."*
* **End:** Understand: closing thought experiment + link. Q: Takeaway? Supplied: nothing. Transition: Yes—*"Then go finer."* → *"Here's a question..."*

**4. Undefined terms/metrics**
*Preprint*; *AI* (treated as a countable size unit: "four AIs," "four times bigger"); *error* (undefined for multi-answer generation); *jumped around about a fifth too much* (unnamed metric); *swirling fluid* (unnamed benchmark). **Worse in second half?** Yes—the first half stays concrete; the second relies on unnamed metrics and an unexplained simulation.

**5. (Podcast) Visuals / >2 numbers**
It's a video, so animation carries the tank, but *Cascade* still piles six numbers into one breath: *"Two halves become four quarters, six hours each. Four become eight. Three hours each. And the last split is in three."* **Fix:** Cut the hour arithmetic; let the animation show it.

**6. Likely drop-off**
*Fluid*: After three minutes pitching a weather tool, you admit the weather test was unfair, jump abruptly to a fluid simulation, and reveal splitting lost by 23%. Feels like a bait-and-switch. **Fix:** Cut *Race* to one sentence or warn upfront that the weather test was oversized.

**7. Plain-words summary**
* **Problem:** Reconstructing plausible hourly weather from daily averages.
* **Method:** Separate models recursively split the interval while conserving the average.
* **Result:** A 4×-larger splitter beat a one-shot model on European weather; in a size-matched fluid test, splitting had 23% higher error but much better-calibrated uncertainty.
* **Unproven:** Whether size-matched splitting works on real weather (for accuracy or honesty), whether exact conservation caused the calibration gain, and whether the preprint survives peer review.
