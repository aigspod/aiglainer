## Adversarial fact-check

Ordered by seriousness. **A** = factual error; **B** = misleading simplification or inference; **C** = nit. Line numbers refer to `script.txt`.

### Major issues

1. **[B] The window analogy misses Route 2's defining condition (L68–73).**

   > “When the stove runs hot, they tend to crack a window.”

   Paper, §3.4.2: “At fixed observed Y, the X input offers a clue about the hidden tendencies.”

   The comparison must be between rooms at **the same temperature**. Otherwise, ordinary negative feedback is being confused with omitted-variable bias. Also, the hidden variable in Lorenz-96 is internal atmospheric dynamics, not a separate component responding deliberately to the ocean.

   **Replace L68–72:** “Imagine two rooms at exactly the same temperature. One has a hotter stove, but also a hidden draft. Looking through the training record, the guesser notices that hotter stoves tend to come with stronger drafts. So it learns to expect less warming. Turn up the stove without changing the draft, though, and that expectation is wrong. On the toy planet, the hidden details of the air play the part of the draft.”

2. **[B] The dice analogy suggests the window mechanism disappears (L91).**

   > “Nobody has time to answer it by opening a window.”

   Paper, §S2.4: shuffled forcing “preserves the distribution and spatial structure of the X states but removes their time ordering.”

   Randomization breaks the association between current forcing and the existing hidden state. It does not switch off atmospheric dynamics. The analogy risks implying that the training experiment removes physics.

   **Replace:** “The room and its drafts still behave as before. But neither tells you what number the dice just rolled. To predict the effect of the new stove setting, the guesser has to pay attention to it.”

3. **[B] The proposed explanation of equilibrium overshoot is speculative and potentially wrong (L105).**

   > “The model never learns that people do.”

   Paper, §4.1: “its cause remains an open question.”

   The dice-trained atmosphere still evolves continuously, including its hidden dynamics. It may learn different statistics of those dynamics, not fail to learn their existence entirely.

   **Replace:** “Our room suggests one possibility. Perhaps the drafts that develop under steady heating are different from those in the dice experiment. The paper leaves this question open.”

4. **[A] The forecast improvement is misstated unless the error metric is identified (L49).**

   > “Its forecast error drops, by more than five times.”

   Table S1 reports one-step **MSE** of \(1.0\times10^{-3}\) versus \(1.8\times10^{-4}\). The corresponding RMSE improvement is approximately 2.4-fold.

   **Replace:** “Its typical next-step error falls by more than half.”

5. **[A] “All those percentages” conflates different experiments (L100–102).**

   > “All those percentages are about the very next step.”

   §2.3 defines sensitivity as a derivative of the regional response. §4.1 reports a finite perturbation experiment with first-step responses of 38% and 12%, rather than the earlier 34% and 11.5%.

   **Replace L100–102:** “So far we've focused on immediate sensitivity. But what happens if you keep the ocean warmer? The ordinary models eventually recover sixty and eighty-one percent of the true response. The dice-trained ones overshoot instead: by fifty and twenty-five percent.”

6. **[B] The conclusion incorrectly confines the harm to interventions (L63).**

   > “It only hurts when you reach for the dial.”

   Paper, §4: “incorrect causal sensitivities are shown to result in out-of-distribution behaviour in emulator setups with feedbacks.”

   Incorrect sensitivity can damage ordinary predictions once components are coupled. This is a major result, omitted elsewhere in the script.

   **Replace:** “It's useful for forecasting from a familiar record. But it can hurt when we change the forcing, or when the model has to interact with an ocean of its own.”

7. **[B] Route 1 is presented as having virtually no learning signal (L58–61, L66).**

   > “If ignoring the stove costs almost nothing, nothing pushes the model to look.”

   §3.4.1: “Route 1 merely weakens the signal.” With full-resolution inputs, the one-state emulator recovers approximately 100% sensitivity despite 98% imprinting.

   Route 1 is a weak-signal problem, not inherently a biased optimum.

   **Replace L61:** “The stove contains little new information. Learning its separate influence may barely improve the forecasts.”

   **Replace L66:** “If that were the whole story, better training might eventually solve it.”

8. **[B] The history-input explanation attributes too much to Route 1 (L62).**

   > “That's also why two moments of air make things worse.”

   §3.4.2 finds substantial Route 2 effects; §3.1 also explains that history “partly recovers this hidden fine-scale state.”

   Two snapshots provide both more imprint and more information about hidden dynamics. The net sensitivity change cannot be assigned exclusively to Route 1.

   **Replace:** “Two thermometer readings give the guesser another clue about the stove: how quickly the room has been warming.”

### Scope and interpretation

9. **[A] The held perturbation is not a constant ocean state (L100).**

   > “Turn the ocean up and hold it there.”

   §S3.4: X is held “d units above its record value at every step.”

   **Replace:** “Keep the ocean one notch warmer than it would otherwise have been.”

10. **[A] Full resolution does not literally eliminate equilibrium overshoot (L104).**

    > “Give the model every detail, and the overshoot goes away.”

    §S3.4 reports 103% and 101% for full-resolution shuffled-X emulators.

    **Replace:** “Give the model every detail, and the overshoot nearly disappears.”

11. **[B] The successful interventions are incompletely represented (L84–87).**

    > “There's even a seventh.”

    §3.5 also reports a successful sensitivity penalty. Moreover, knowing a coupling sensitivity does not mean knowing the complete dynamics.

    **Replace L84:** “They also try building the correct ocean influence directly into the model.”

    **Replace L87:** “Another fix penalizes the model for getting that influence wrong. Both need the sensitivity in advance.”

12. **[B] Physics-based simulation is presented as the only solution (L95, L120).**

    > “You have to run the world again, and for that you need a model built from physics.”

    §4.3 distinguishes interventions from observational data and explicitly allows outside information. Route 1 alone is theoretically correctable with appropriate training.

    **Replace:** “Shuffling the existing records won't recreate the missing experiments. Here, the authors use the original equations to generate them.”

    **Replace L120:** “What helps is information about what happens when we intervene.”

13. **[B] The architecture result is overgeneralized (L52).**

    > “Every one kept less than half of the true response.”

    True for the coarse emulators in Fig. 7, false across the paper's experiments; full-resolution results are counterexamples (Table S5).

    **Replace:** “Changing the network design didn't rescue the blurred-data models. All retained less than half the true sensitivity.”

14. **[B] The real-world evidence is dismissed too absolutely (L110).**

    > “Nobody has shown it cleanly.”

    §4.2 reports several real-emulator sensitivity deficiencies and discusses diagnostic work. What remains uncertain is how much these specific mechanisms explain them.

    **Replace:** “There are signs of weak sensitivity in real emulators. How much causal collapse explains them remains unclear.”

15. **[B] The script overstates ordinary forecasting performance (L40, L118, L126).**

    > “You would sign off on this model.”
    >
    > “That makes it a superb forecaster.”

    §3.1 evaluates specific forecast and statistical diagnostics; it does not establish overall fitness for deployment.

    **Replace respectively:** “On these tests, nothing suggests this problem.” / “That can make for good forecasts.” / “The guesser is still there, making good short-term predictions.”

### Nits and precision

16. **[C] L60:** “Ninety-four percent of the ocean's ups and downs.”

    §3.4.1 measures explained variance, reconstructing X at the same time, not forecasting it.

    **Replace:** “From the blurred air alone, the network explains ninety-four percent of the variation in the ocean.”

17. **[C] L53:** “The model carries on as if nothing had happened.”

    §S4.4 and Fig. 9 show an averaged response for the standard one-state emulator at a particular cell.

    **Replace:** “On average, the standard model keeps following the old trajectory for about fifty steps.”

18. **[C] L21:** “Nobody tells them any physics.”

    Too broad; §4.2 explicitly discusses hybrid NeuralGCM.

    **Replace:** “In these experiments, the network learns its predictions from examples.”

19. **[C] L38–39:** “By the right amount” and “warm spell.”

    §3.1 evaluates a regression slope and composites of high-X events, not necessarily sustained warm spells.

    **Replace:** “Does it reproduce the usual relationship between ocean and air? Yes. Does the air look right during unusually high ocean states? Yes again.”

20. **[C] L80–82:** “Slightly worse” and “No change.”

    Table 1 reports 34% versus 26.1% for the joint model and 33.6% for AMIP-style training.

    **Replace:** “The joint model did worse.” / “Almost no improvement.”

**OURS_PLACEHOLDER (L106):** Excluded from fact-checking because it is unwritten. Any reconstruction results introduced there need to be distinguished from the paper's findings.
