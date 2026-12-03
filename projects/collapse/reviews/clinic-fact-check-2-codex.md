1. **MORE DATA, narration and description:** “You get surer of the line, but you don't get closer to the truth.”
   - **Why:** Both examples actually move slightly closer: 2.85 → 3.36 in the clinic and 34.0% → 37.1% on the toy planet. More data can also resolve Route 1 in principle (Table 1; §4.3).
   - **Replacement:** “More records make you surer of the line, but they do little to remove this bias.”

2. **HIDE / LONG, HideMore:** “When this ocean is high, the hidden part of the air tends to push the other way.”
   - **Why:** The crucial relationship is conditional on the **same observed atmospheric state**, not simply a high ocean (§3.4.2). Without this distinction, the mechanism sounds like physical negative feedback rather than omitted-variable bias.
   - **Replacement:** “For the same visible state of the air, a higher ocean is a clue that hidden processes tend to push the other way.”

3. **LONG, HideMore:** “Show the model every detail, and it answers correctly, at about one hundred percent.”
   - **Why:** This holds for the one-snapshot network, but the two-snapshot network retains only 86.5% even with nothing hidden (§3.4.1, Fig. 14). Removing hidden information does not eliminate both mechanisms.
   - **Replacement:** “Show the one-snapshot model every detail, and it answers correctly.”

4. **LONG, SideEffect:** “Then it climbs past the truth, and stays there.”
   - **Why:** Your shuffled model's curve repeatedly dips below the true response, including around steps 783–788. Its overshoot is a long-run average (`ours_lab.json`; paper §4.1).
   - **Replacement:** “Then it overshoots, settling at a response that is too strong on average.”