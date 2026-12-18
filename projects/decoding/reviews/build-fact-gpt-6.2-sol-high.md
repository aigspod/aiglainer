1. **Misleading — ColdOpen.** GraphCast uses two weather snapshots, six hours apart (paper §2a, p. 3). **Replace:** “Give GraphCast the weather now and six hours ago. It forecasts the next six hours.”

2. **Misleading — ColdOpen and End.** The researchers used a trained readout to extract forecasts from intermediate states (paper §2b, pp. 4–5). **Replace:** “The authors took the numbers from different steps and turned them into forecast maps.”

3. **Nit — Title.** The October 2026 date is correct. The supplied version establishes submission status, and peer-review status is unverified (paper p. 1). **Replace:** “Matthias Beylich and colleagues posted this preprint in October 2026.”

4. **Nit — Stages.** The paper confirms ERA5 training but gives no training span. It calls GraphCast’s sixteen updates *blocks* within one stage (paper §2a, p. 3 and §3b, p. 8). **Replace:** “GraphCast learned from past weather. Inside, sixteen steps each add a correction to its running numbers.”

5. **Misleading — Shorthand and Translator.** Fig. 3 shows one channel on the internal mesh at every other step, with no channel number given. Raw patterns can change for several reasons, and translation mixes channels (paper §2b, Eq. 3 and §3a, Fig. 3). **Replace:** “This pattern jumps around as the model changes how it stores information. The translators combine the numbers into a more consistent picture.”

6. **Nit — Translator.** The finished state already fits the decoder (paper §2b, Eq. 5, p. 5). **Replace:** “The authors trained a translator for each unfinished step. The final step goes straight to the map maker.”

7. **Wrong — Hero legend.** The colors show changes in the height of a fixed pressure level (paper Fig. 6 and Fact Sheet, “Accuracy notes”). **Replace:** “Blue means that pressure level is forecast to sit lower in six hours. Red means higher.”

8. **Misleading — Hero maps.** The first map uses a trained translator. The supplied text supports broad waves, but leaves the Antarctic storm identification unverified. The endpoints are redraws (paper Eq. 5 and §3c, Fig. 6; Fact Sheet, “Shared graphics”). **Replace:** “With a translator and zero processing steps, the broad waves already show up. We redrew the first and last maps from the paper and blended them for the animation.”

9. **Misleading — Score.** The percentages are shares of the do-nothing forecast’s *squared error*. The supplied text confirms about 42% for humidity at halfway. The 6% height reading requires the Fig. 5d curve (paper §3b, Eq. 14; Fact Sheet, “Skill by depth”). **Replace:** “The height forecast improves early. Halfway through, humidity still has about forty percent of the do-nothing forecast’s squared error.”

10. **Misleading — Strokes.** Each correction compares two separately decoded maps. The sevenfold difference compares approximate regional peaks in one example (paper §3d, Eq. 15 and Fig. 7). **Replace:** “Comparing neighboring maps, the strongest late height changes here are about one-seventh as large.”

11. **Misleading — Painter and Payoff.** The distances describe typical sizes of height *changes*. Early frontal detail is shown in wind, and initial skill varies by variable (paper Figs. 5–8). **Replace:** “Broad height changes show up first, around fifteen hundred kilometers across. The last adjustments are under three hundred. Some wind fronts already show up early.”

12. **Nit — End.** The Fact Sheet gives the arXiv address. The description itself is unverified. **Replace:** “You can find the paper on arXiv.”

**Checked and right:** Authorship, DeepMind attribution, forecast skill, millions of internal values, fixed six-hour target, direct-decoding artifacts, declining average error, later humidity gains, and the trained-readout caveat.
