I read all 42 pages of the manuscript, including Appendices A–D, and checked all three videos, six shorts, the podcast, all nine requested descriptions, and `AGENTS.md`. I also independently counted the relevant results in the appendix tables and checked the extracted figure data.

**The principal numerical results hold up.** The remaining problems concern what those numbers establish, which model produced them, and how confidently the scripts describe uncertainty.

No files were edited.

## 1. Must fix

### 1. The coverage experiment still implies a result specifically at 90%

**`videos/halves/narration.py:67–68`**

> “Say it's ninety percent sure the answer is in this range. Is it really in there, nine times out of ten?”
>
> “The one-go version missed more often than it promised. With five splits, the answer landed inside the range almost exactly as often as it should.”

**`shorts/halves-honest/narration.py:9–14`**

> “An AI tells you it's ninety percent sure. Should you believe it?”
>
> “Guessing in one go, its promises were off by nearly ten points. Guessing in five small steps, just two.”

**Paper — Appendix C.5, Eq. 29, Table 8.** The reported coverage error is the **mean absolute discrepancy across eleven confidence levels**, from 10% through 99%. It falls from 9.5 to 2.0 percentage points. Neither value is the result specifically at 90%. The metric also discards the direction of each discrepancy.

The 90% example is an excellent explanation of coverage. The transition into the experimental result needs to distinguish it from the example.

**Video replacement**

> “They checked a whole range of promises like that. In one go, the average miss was nearly ten percentage points. With five splits, just two.”

**Short replacement**

> “Across all the ranges they checked, the average miss was nearly ten points in one go. With five small steps, just two.”

### 2. The podcast assigns the splitter's negative-rain result to the one-go model

**`pods/episode/episode.py:141,143`**

> “Before they dealt with it, more than one in four of its hourly rain values came out below zero.”

> “The other systems had the same trouble, a little less often.”

**Paper — Appendix B.3, Table 16.** The episode introduces the splitter as a second version at line 168. At this point listeners have been following the original, one-go writer.

| Daily averages kept | Negative pixel-hours |
|---|---:|
| MUNDO, one go | 23.9% |
| MUNDO, splitter | 27.9% |
| Flow matching | 20.0% |
| FlowDPS | 20.4% |
| SimVP | 21.0% |
| Denton–Cholette | 16.6% |
| CDF-t | 0% |

“More than one in four” is false for the one-go version. Some other methods avoided negative rain entirely.

**Replacement**

> “Before they dealt with it, about one in four hourly rain values came out below zero.”

> “Several other systems had the same trouble, a little less often.”

### 3. The podcast ending contradicts its own example of the optimal guess

**`pods/episode/episode.py:212`**

> “You can write one safe day, with a little rain all the way through. It'll get good marks, and it never happened.”

**Paper — §3.3, Eqs. 6–7.** The optimal squared-error answer is the conditional average. In the episode's morning-or-evening example, that means two smaller storms. Uniform drizzle would require a different distribution of possible storm times. The notebook's total alone also cannot establish that drizzle never happened.

**Replacement**

> “You can write that safe day, with half a storm in the morning and half in the evening. Good marks. Wrong day.”

### 4. The fact sheet incorrectly declares a clean sweep

**`AGENTS.md:55,64–65`**

> “MUNDO one go has the lowest error on all four in the main setting.”

> “The ‘wins all four fluids’ line is only the main (benchmark) tier.”

**Paper — Table 4(d), §4.2.** In benchmark Gross–Pitaevskii disaggregation, the recursive model scores **0.1202**, beating the one-go model's **0.1249**. One-go MUNDO beats every external baseline on all four systems and both tasks. It wins seven of the eight comparisons when recursive MUNDO is included.

The manuscript makes this distinction correctly.

**Replacement**

> “In the main tests, the one-go version beat every outside rival. It also beat the splitter in seven of the eight comparisons.”

### 5. The fact sheet misinterprets the jumpiness statistic

**`AGENTS.md:52`**

> “Flow's curves jitter: 1.74 times the true step-to-step change, MUNDO 0.99-1.00.”

**Paper — Table 2, Appendix C.5, Eq. 32.** The ratio is calculated using averages of **square roots of absolute changes**. A score of 1.74 does not establish that the changes themselves were 74% larger. These particular numbers also belong to the snapshot experiment.

**Replacement**

> “With snapshots kept, the rival's jumpiness score was 1.74. Both versions of MUNDO scored about one, the target.”

## 2. Should fix

### 6. The day video's headline comparison needs its scope in the narration

**`videos/day/narration.py:66–67`**

> “On that score, its error was about thirty percent lower than the best rival AI, the kind that works more like an image maker.”

> “And it's quick. About half a second for a whole day over Europe. The rivals need about three.”

**Paper — Tables 3, 13 and 16, Appendix C.4.** The 30% calculation is correct for recursive MUNDO versus FlowDPS, across all seven weather variables. For precipitation alone, the corresponding improvement is about 26%. Recursive MUNDO also has four times the parameters of the flow models.

The three-second comparison applies to the two flow-based rivals. SimVP requires just 6 milliseconds, although it produces a single deterministic answer.

The video already supplies the seven-variable and model-size qualifications in an on-screen source note. The spoken claim remains broader.

**Replacement**

> “Across seven kinds of weather, the larger version of this AI scored about thirty percent better than the best rival.”

> “It took half a second per day. The two rivals that also imagine many days took about three seconds each.”

### 7. Agreement between generated days still becomes unknowability

**`videos/day/narration.py:75`**

> “And where they differ, you get a sense of what nobody can know.”

**Paper — §§3.2–3.4, Table 3, Eq. 30.** The observation leaves information unresolved, but disagreement between samples estimates the model's uncertainty. It cannot establish the limits of anybody's knowledge. The splitter's spread-to-error ratio of 0.79 demonstrates that it still understates uncertainty.

**Replacement**

> “And where they differ, you get a sense of what the AI is unsure about. Even that can be an underestimate.”

### 8. The average can be a perfectly ordinary possible day

**`videos/average/narration.py:32,36`**

> “Safe, smooth, and not like any real day.”

> “You see it whenever part of a record is missing.”

**Paper — §3.3, Eq. 7.** The theorem establishes a variance deficit across cases for quantities whose values remain uncertain. It does not establish that the conditional mean is impossible, or that every missing-record problem produces a smoother-looking answer. The two-storm illustration is a particular case where the mean is impossible.

**Replacement**

> “So that's what the AI learns to draw. Safe, often smoother, and sometimes unlike any day that could happen.”

> “You can see the problem when part of a record goes missing.”

The opening storm example itself is fine once the grading rule is explained.

### 9. The storm short omits the condition that makes its answer safest

**`shorts/average-storm/narration.py:10–13`**

> “Guess the morning, and if you're wrong, you're wrong twice.”

> “So the safest guess is a bit of both.”

**Paper — §3.3.** The conclusion requires squared-error grading. Counting wrong hours does not establish it. With absolute error, for example, guessing the morning and splitting the storm can tie.

The description correctly specifies squared error, but the standalone spoken explanation does not.

**Replacement**

> “Say a mistake twice as big costs four times as much. Guess the wrong time, and you've made two big mistakes.”

> “So your safest bet is half a storm at each time. And that day never happened.”

### 10. Several shorts leave the impression that one rain measurement is the entire input

**`shorts/halves-cut/narration.py:9`**

> “All you've got is one day's rain, in one tank.”

**`shorts/halves-cut/project.py:17`**

> “One number for a whole day, and twenty-four hours to fill in.”

**`shorts/day-twodays/narration.py:9–10`**

> “This is a whole day of rain over Europe, squashed into one map. The hours are gone. So an AI made some up.”

**Paper — §4.1, Appendices B.5 and C.3.** The ERA5 experiment includes seven weather fields, adjacent days' observations, calendar information and geographical maps. The tank is a valid illustration of the arithmetic. The problem is presenting it as the complete information available to the AI.

The `day-twodays` description already supplies the missing context. The `halves-cut` description does not.

**Halves replacement**

> “Here's one day's rain in a tank. With some clues from the surrounding weather, can you fill in twenty-four hours?”

**Two-days replacement**

> “The hours are gone. So an AI used this map, and other weather clues, to imagine them.”

**Description replacement**

> “One day's rain, a few extra weather clues, and twenty-four hours to fill in.”

### 11. The ocean result needs a clearer distinction between an average cycle and individual days

**`videos/average/narration.py:53–54`**

> “Inland, it draws the cold night and the warm afternoon, at about the right size.”

> “No drama where there wasn't any.”

**`shorts/average-ocean/narration.py:9–14`**

> “An AI gets the day's average weather, and has to fill in the temperature, hour by hour.”

> “It draws almost nothing.”

**Paper — Appendix D.3.4, Fig. 16.** These curves are averages across test days, using one generated member per day. The maritime mean cycle is nearly flat, but individual days can have substantial changes. The grey ERA5 band is evidence of that distinction.

The current scripts partly address this through “the average day” and their chart labels. The inference that there was no atmospheric variation remains too strong.

**Video replacement**

> “Average its answers over the test days. Inland, you see the cold morning and warm afternoon, at about the right size.”

> “Over the Atlantic, that average line is nearly flat. The AI gets that right too.”

**Short replacement**

> “Average its answers across many days. Inland, there's a cold morning and a warm afternoon.”

> “Out over the Atlantic, the average line is nearly flat.”

### 12. The podcast blurs how the two MUNDO versions enforce consistency

**`pods/episode/episode.py:131–133`**

> “Here, there's one thing that can't go wrong, because the arithmetic won't let it.”

> “You can make other systems keep that rule too, by tidying up at the end, and the team did that, to be fair to them.”

**Paper — §3.5, Appendices B.3 and C.4.** The one-go model is trained without projection and its generated outputs are corrected afterward. The splitter trains on projected outputs at every level. All learned baselines also receive the final consistency correction.

The arithmetic guarantee is real. The distinction between MUNDO and its competitors is misleading as currently narrated.

**Replacement**

> “The one-go writer gets that arithmetic check at the end, just like its rivals. Another version, which we'll meet in a minute, builds it into every step.”

### 13. The podcast overstates what a preprint establishes about review

**`pods/episode/episode.py:95`**

> “It's a preprint, so it hasn't been through review.”

**Paper — title page.** The manuscript identifies itself as a preprint. That alone establishes neither the absence of prior peer review nor its submission history.

**Replacement**

> “It came out in November 2026, and the version we're reading is a preprint.”

### 14. The podcast's calibration explanation implies more than the measurement supports

**`pods/episode/episode.py:182–184`**

> “If it was only there seven times out of ten ...”

> “On the fluid, the one-go version had that problem.”

> “Further from the truth, on average. But much better at telling you how far.”

**Paper — Appendix B.4, Table 8, Eqs. 28–30.** The seven-in-ten example is hypothetical. The study reports neither that particular coverage nor the signed error at 90%. And the higher CRPS measures worse probabilistic performance, without separately establishing greater average distance of individual guesses from the truth.

The splitter's spread-to-error ratio remains 0.70 despite its good coverage result.

**Replacement**

> “On the fluid, they checked eleven different promises like that. The average miss fell from nearly ten percentage points to two.”

> “So its overall score got worse, but its ranges were much more trustworthy.”

### 15. The fact sheet generalizes the single-pass property to recursive MUNDO

**`AGENTS.md:24`**

> “One pass through the network per version.”

**Paper — §3.5, Table 13.** Single-step MUNDO uses one network evaluation. Recursive ERA5 MUNDO uses four, and the main Lorenz-96 recursive model uses six.

**Replacement**

> “One pass for the one-go version. One pass per split for the step-by-step version.”

### 16. The fact sheet overstates the conditional-mean result

**`AGENTS.md:27`**

> “Best single guess = the average of all possible days: matches the record exactly, yet always varies too little.”

**Paper — §3.3, Eqs. 6–7.** This is the probability-weighted conditional mean under squared error. The deficit vanishes for quantities determined by the observation.

**Replacement**

> “When big misses are squared, the safest guess is the average of the possible days, weighted by how likely they are. It loses the variation the record leaves unresolved.”

### 17. The fact sheet turns a simulation result into a weather conclusion

**`AGENTS.md:56–57`**

> “Steps win on error when the weather is hardest to predict and only the average is kept.”

**Paper — Appendix D.2, Tables 17–27, Table 3.** ERA5 was not stratified by predictability. The controlled comparisons are simulated systems. Even among the hardest simulations, recursion does not consistently win. In Table 17, it improves on one-go MUNDO for advection-diffusion, but loses on Gray–Scott and Navier–Stokes.

**Replacement**

> “In some of the least predictable simulations, splitting helped when only averages were kept. On European weather, it helped overall.”

### 18. The 23-of-44 result needs the averaging qualifier everywhere

**`AGENTS.md:66`**

> “Coverage is better with steps in only 23 of 44 fluid settings (the spread-to-error ratio in 37 of 44).”

**`shorts/halves-honest/project.py:22`**

> “Across the paper's fluid settings, splitting improved coverage in 23 of 44.”

**Paper — Appendix D.2, Tables 4 and 17–27.** I independently counted the printed table entries.

| Test | Better coverage with steps | Better spread-to-error with steps |
|---|---:|---:|
| Averages kept | 23/44 | 37/44 |
| Snapshots kept | 35/44 | 25/44 |

The 23/44 result applies specifically to disaggregation. The long video's description already gets this right.

**Replacement**

> “With averages kept, splitting improved coverage in twenty-three of forty-four simulation settings.”

### 19. The day description attributes sampling timings to hardware the paper does not specify

**`videos/day/project.py:43`**

> “Time per version: 0.5 s against about 3.2 s on one H100 (Table 13).”

**Paper — Table 13.** The caption specifies H100 GPU-hours for **training cost**. It does not explicitly establish that the ERA5 sampling measurements used one H100.

**Replacement**

> “On the authors' timing test, about half a second per version against roughly three seconds for the two flow-based rivals.”

## 3. Optional accuracy improvements

These are genuine distinctions, but I would not hold publication for them alone.

| File and quoted wording | Paper and concern | Suggested replacement |
|---|---|---|
| `videos/halves/narration.py:51–53` — “past weather over Europe … moved more like real weather” | §4.2, Appendix C.3. ERA5 is a reconstruction. The description explains this, but the spoken version never does. | “They raced them on a reconstruction of past weather over Europe.” |
| `videos/halves/project.py:41` — “network sizes within 10% of each other” | Appendix B.4, Table 8. The reference is the five-level model. The smallest and largest configurations are 11.4M and 13.7M parameters, about 20% apart. | “The authors kept total model size close to that of the five-level version.” |
| `shorts/day-negative/project.py:21` — “Rivals: 17 to 21%.” | Table 16. Correct for the listed rivals with negative values. CDF-t produced none. | “Several rivals were between 17 and 21%. One produced none.” |
| `AGENTS.md:48–49` — “other methods 17-21 % … Applied to all methods.” | Appendix B.3, Table 16. This describes the averaging experiment. Snapshot reconstruction only requires clipping, and CDF-t has no negative values. | “With daily averages kept, several rivals scored 17–21%. CDF-t had none. For snapshots, simply cut negatives to zero.” |
| `AGENTS.md:51`; `pods/episode/episode.py:193`; `videos/average/project.py:39` — “36 numbers round a ring” | Appendix C.1, Eqs. 22–23. There are 36 observed slow variables, each coupled to 32 hidden fast variables. | “Scientists follow thirty-six numbers around a ring, with faster changes hidden underneath.” |
| `AGENTS.md:69` — “what's new is learning it for many variables at once” | Appendices A.1–2, Table 5. Multivariable approaches already exist. The stronger contribution is the combination of learned sampling, exact constraints, two observation types and a multiresolution hierarchy. | “This approach learns how several weather variables change together, while keeping every split consistent.” |

## 4. Earlier review — resolution of every issue

Numbering follows `reviews/scripts-fact-check-gpt-6.3-astra-medium.md`. I distinguish fixes in the spoken script from qualifications supplied only in descriptions or on screen.

### Day

| Earlier issue | Status | Current assessment |
|---|---|---|
| 1. Inevitable flooding | Fixed | L32 now says “can flood.” |
| 2. No right answer | Fixed | L38 says many different days fit. |
| 3. Numerical exactness | Fixed | The absolute emphasis is gone. The description supplies the tolerance. |
| 4. Adjacent days' hourly information | Fixed | L45 explicitly says averages. |
| 5. ERA5 as actual observation | Fixed | L59 explains that scientists pieced it together. |
| 6. Attributing agreement to the average | Fixed | L60–61 describe the maps without claiming what caused the agreement. |
| 7. Negative-rain denominator | Fixed | L50 says hourly rain values. |
| 8. Scope and size of 30% comparison | Partial | The graphic and description clarify it. The narration still needs the qualification. Finding 6. |
| 9. Climate projections as definite next step | Fixed | L71 says the team wants to do it. |
| 10. Disagreement as knowledge of uncertainty | Partial | L75 still says “what nobody can know.” Finding 7. |

The earlier **Score** concern is fixed. L65 now explains both parts of the score.

### Halves

| Earlier issue | Status | Current assessment |
|---|---|---|
| 1. Additional inputs | Fixed | L32 supplies nearby averages, season and landscape. |
| 2. First network thinks only about morning versus afternoon | Fixed | L43 describes the resolution of each task. |
| 3. Every split has two children | Fixed | L42 and L46 handle the final three-way split. |
| 4. ERA5 and jumpiness interpretation | Partial | The incorrect percentage interpretation is gone. ERA5 could be named as a reconstruction in speech. |
| 5. Only split count changed | Fixed | L62 says approximately equal size. |
| 6. Empty suspense | Fixed | Removed. |
| 7. Confidence nearly matched truth | Partial | L68 now concerns coverage, but still implies a particular range and direction. Finding 1. |
| 8. Generalizing benefits of splitting | Fixed | L73 says “can help.” |

The earlier **Why** concern is addressed. The additional-input explanation is brief and leads directly into the split.

### Average

| Earlier issue | Status | Current assessment |
|---|---|---|
| 1. Squared-error condition | Fixed | L31 gives the twice-as-big, four-times-as-costly rule. |
| 2. Always too calm | Partial | L42 correctly says across many days. L32 and L36 still overgeneralize. Finding 8. |
| 3. Every individual member equally lively | Fixed | L48 says “Together.” |
| 4. Agreement proves the record determines the answer | Fixed | L49 attributes confidence to the AI. |
| 5. Seventy percent too much movement | Fixed | Removed. The description correctly defines the score. |
| 6. Unqualified honesty comparison | Fixed | L64 specifies daily averages and spread relative to mistakes. |
| 7. Temperature inputs and averages | Partial | Daily weather averages and the average day are now mentioned. The residual overclaim is in finding 11. |

The earlier **Nervous** recommendation remains editorial. The scene is still before **Honest**, but its factual problem has been corrected.

### Podcast

| Earlier issue | Status | Current assessment |
|---|---|---|
| 1. Unsupported leadership attribution | Fixed | L95 identifies shared first authorship. |
| 2. Flood and heat detour | Fixed | L105 uses illustrative consequences. |
| 3. Squared error and drizzle | Partial | L116–122 are corrected. The drizzle problem returns at L212. Finding 3. |
| 4. Projection of one-go model and rivals | Partial | The rivals' correction is acknowledged. The one-go model's correction remains unclear. Finding 12. |
| 5. Proper days and agreement as knowledge | Fixed | L134 establishes reconstruction, and L157 attributes confidence to the AI. |
| 6. Each pair averages | Fixed | L168–169 correctly describe three-way splitting and pieces. |
| 7. Jumpiness percentage and controlled comparison | Fixed | L171–173 remove both incorrect claims. |
| 8. Negative-rain percentage and competing methods | Partial | The limitation is explained well, but the percentage still belongs to the wrong variant. Finding 2. |
| 9. Specific 90% coverage claim | Partial | L183 now says “on average,” but still connects the observed result to the hypothetical undercoverage example. Finding 14. |
| 10. Usually helped and rival generalization | Fixed | L186 and L193 use “often” and “one of.” |
| 11. Ocean temperature | Fixed | L196–197 explicitly establish averaging across test days and air temperature. |
| 12. Confidence in the crowd | Fixed | L186 and L205 explicitly acknowledge overconfidence and collective error. |

The earlier podcast sequencing concern is fixed. Negative rain now follows **Giving and taking**, leaving the fluid comparison together.

---

**Bottom line:** Of the earlier 37 numbered issues, **27 are fixed and 10 are partially fixed**. The most important remaining spoken corrections are the interpretation of coverage, the podcast's negative-rain attribution, and its closing drizzle example. I would also correct the fact sheet before using it as the source for another round of scripts.