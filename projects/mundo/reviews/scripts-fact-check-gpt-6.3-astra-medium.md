I checked all four scripts against the manuscript, including the appendices and figures. **The headline numbers hold up.** The biggest problems are what the scripts infer from those numbers, especially about uncertainty, and what the AI supposedly knows from an average alone.

Line numbers refer to the supplied scripts. Unlisted claims passed or are clearly illustrative.

## day.txt

1. **RISKY · L12** “One waters the garden. The other floods the street.” Possible consequences presented as inevitable. (§1) → “One might water the garden. The other could flood the street.”

2. **RISKY · L17** “There isn't one right answer.” There was one actual day. (Fig. 1) → “Many different days fit.”

3. **RISKY · L21** “Not even a little.” Mathematically exact, numerically tested to a tolerance. (Eq. 9, App. C.5) → Cut this sentence.

4. **RISKY · L23** “And the days before and after.” Could imply access to their hourly weather. (App. C.3) → “And the averages for the days on either side.”

5. **ERROR · L31** “This is what really happened.” ERA5 is itself a reconstruction. (§4.2, Fig. 6) → “Here's the original weather reconstruction beside the two imagined days.”

6. **RISKY · L32–33** “The average gave that away … Nobody could know.” Fig. 6 supports the visual comparison, but cannot establish which inputs explained the agreement or whether the showers were unpredictable. → “All three show that northern band. Down by the Mediterranean, the showers land in different places.”

7. **RISKY · L37** “About a quarter of the hours came out negative.” The denominator is individual locations at individual hours. (Table 16) → “About one in four hourly rain estimates came out negative.”

8. **RISKY · L41–42** “This one's error was about thirty percent lower.” Correct for recursive MUNDO across seven variables, potentially heard as rain alone. The comparison also gives MUNDO four times the capacity. (Tables 3, 13, 16) → “Across all seven kinds of weather, this larger AI scored about thirty percent better.”

9. **RISKY · L46** “The team says that's next.” One proposed application among several. (§5) → “That's something the team would like to try.”

10. **RISKY · L50** “Together they show you what we know, and what we don't.” Understates overconfidence. (Table 3) → “Their differences give us some idea of what's uncertain.”

**Weakest scene — Score.** Three statistics arrive without explaining what earns a good score. Replace the generic opening with “Do the imagined days come close to the original, and do they differ enough from each other?”

## halves.txt

1. **RISKY · L11–15** “Just one number per day … The AI decides how the water shifts.” Leaves newcomers believing the tank is its entire input. (App. C.3) → “It also sees nearby days' averages, other weather, the season and the landscape.”

2. **RISKY · L22** “The first one only thinks about morning against afternoon.” Each network handles entire fields with additional information. (Eq. 11, App. C.3) → “The first divides days into halves. The last divides three hours into single hours.”

3. **ERROR · L25** “What one side gains, the other side loses.” The final split has three children. (Table 1) → “Whatever one piece gains has to come from the others.”

4. **RISKY · L29–31** “Real weather … jumped around about a fifth too much.” ERA5 is reconstructed weather. The statistic averages **square roots** of absolute changes, so 1.19 does not mean changes were 19% larger. (Table 3, Eq. 32) → “On reconstructed weather over Europe, the one-go version was too jumpy. The splitter was almost spot on by that measure.”

5. **ERROR · L38** “The only thing that changes is the number of splits.” Network widths and split order also vary. (App. B.4, Table 8) → “They changed the number of splits while keeping the total size roughly the same.”

6. **NIT · L40** “That sounds like the end of the story. It isn't.” Empty suspense. → Cut.

7. **RISKY · L43–45** “Its confidence nearly matched the truth.” Coverage error fell to 0.020, but spread-to-error remained 0.70. (Table 8, Eqs. 29–30) → “With five splits, the truth landed inside those ranges much closer to as often as promised.”

8. **RISKY · L49** “Small steps usually do better.” Coverage improved in only 23 of 44 fluid settings and worsened in six of eight Lorenz averaging settings. (Apps. D.1–2) → “Small steps can help.”

**Weakest scene — Why.** Generic exposition interrupts an excellent opening puzzle. Keep the extra-input sentence and get straight to the first split.

## average.txt

1. **RISKY · L5, 11–12** “The safest drawing … Big misses cost the most.” The average is optimal specifically under squared error. (§3.3) → “Suppose missing by twice as much costs you four times as many points. Then your safest guess is the average.”

2. **RISKY · L15, 20** “Whenever … always too calm.” The deficit can vanish for quantities determined by the record. It describes variation across cases. (Eq. 7) → “Across many days, the average answer loses the variation the record couldn't settle.”

3. **ERROR · L25** “Every one of them is as lively as the real thing.” An aggregate statistic cannot establish this individually. (Fig. 3, Table 2) → “Together, they have about the right amount of movement.”

4. **RISKY · L26** “The record pins the answer down.” Agreement can reflect model overconfidence. (Table 2) → “Where they bunch together, the AI is more confident.”

5. **ERROR · L30** “Moves about seventy percent too much.” Same square-root issue as halves. (Eq. 32, Table 2) → “Its score for jumpiness is about seventy percent too high.”

6. **RISKY · L34–35** “The more honest one.” Specify the averaging experiment and metric. Flow matching narrowly wins snapshot coverage. (Table 3) → “Starting from daily averages, this AI's spread came closer to matching its mistakes.”

7. **ERROR · L41–42** “Only the day's average temperature … hardly changes all day.” Multiple inputs, and these are average daily cycles across test days. (App. C.3, Fig. 16) → “Give it daily weather maps and a few clues about the place and season. Average its answers across the test days. Inland, you see the afternoon warmth. Over the Atlantic, barely a ripple.”

**Weakest scene — Nervous.** Abrupt switch to snapshots and a rival AI before the audience has understood the fan. Cut it or move it after Honest.

## pod.txt

1. **NIT · L13** “Led by Aymeric Delefosse and Manon Tavernier.” Equal contribution is documented, leadership isn't. (p. 1) → “With Aymeric Delefosse and Manon Tavernier sharing first authorship.”

2. **RISKY · L22** “Goes through your front door … heat that hurts people.” Unsubstantiated detour. (§1) → “A daily average can hide a downpour or a sweltering night.”

3. **RISKY · L32–39** “Big misses cost you the most … turned it into drizzle.” Specify squared error as above. Half a storm needn't be drizzle. (§3.3) → “You've written two smaller storms.”

4. **RISKY · L46–48** “It's built in … can be made to keep that rule.” One-go MUNDO and learned rivals actually receive the correction afterward. (Apps. B.3, C.4) → “The split version builds that rule in. The one-go version and its rivals get corrected afterward.”

5. **RISKY · L56–60** “Each one is a proper day … the notebook knew something.” Physical plausibility isn't guaranteed. ERA5 isn't direct observation. (Fig. 6, Table 16) → “Each fits the notebook. Where they agree, the AI is more confident.”

6. **ERROR · L70** “Each pair averages.” → “Each little group averages.” (Table 1)

7. **ERROR · L72, 74** “Changed about a fifth more … only changed the number of splits.” Use halves corrections 4–5.

8. **RISKY · L77–84** “Bug … more than a quarter … other systems.” A known limitation, 27.9% specifically for recursive MUNDO. (Table 16) → “The splitter gave negative rain in twenty-eight percent of its hourly estimates. Several rivals did too.”

9. **ERROR · L94** “When it said ninety percent, it very nearly meant ninety percent.” Only average coverage error across eleven levels is reported. (Eq. 29, Table 8) → “Across all the ranges they checked, the average miss fell from nearly ten percentage points to two.”

10. **RISKY · L97, 103** “Usually helped … static-cleaners.” → “Often helped” and “one of the static-cleaners.” (Apps. D.1–2)

11. **ERROR · L106–108** “The sea hardly warms … knows when nothing happened.” Fig. 16 measures air temperature two metres up, averaged across days. → “Over the Atlantic, the average daily swing in air temperature was tiny. The AI got that too.”

12. **RISKY · L114–123** “The truth is in the crowd … you can be fairly sure.” Overconfidence again. (Table 3) → “The crowd gives you a sense of the uncertainty. Even so, it can agree and be wrong.”

**Weakest passage — L75–90.** The rain detour interrupts the fluid experiment halfway through its payoff. Move negative rain immediately after Giving and taking. Keep the fluid error and honesty results together.