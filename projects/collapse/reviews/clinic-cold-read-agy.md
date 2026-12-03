1. **After ~220 words (`Charts`)**
AI trained on past records underestimates a cause's true effect whenever an unrecorded confounder drives both cause and outcome; you should care because AI climate models trained on Earth's history may mispredict how a warmer ocean changes the atmosphere.

2. **After ~450 words (`AnswerKey`)**
Historical records can forecast accurately while failing intervention questions ("what if I change X?"), because X doubles as a proxy for an unrecorded confounder. AI atmosphere models face this trap in warming experiments, so the authors test them on an equation-based toy planet with a known one-step response.

Picture broke at:
- `"And in that record, the ocean is the pill."` No confounder ("sickness") is named for climate, so why ocean data misleads is opaque.
- `"A few slow numbers in the middle play the ocean. Many fast numbers around them play the air."` Needs a diagram, and doesn't explain how pushing "many fast numbers" collapses to one "100%."

3. **Transitions**
- Inside `FiveMore`: `"In this planet's history, the air also pushes back on the ocean."` Unannounced; `AnswerKey` never mentioned two-way feedback.
- `OldNews → HideMore`: Logical jolt. `HideMore` says `"Show the model every detail, and it answers correctly, at about one hundred percent."` If fixing Reason 2 alone gives 100%, Reason 1 (`OldNews`) isn't an independent cause.
- `HideMore → TellIt`: Abrupt. `"So why not just tell it the answer?"` Why test an approach requiring an answer we don't have?
- `TellIt → TheTrial`: Abrupt. `"Medicine met this problem long before AI did."` Doesn't signal a pivot to finding the answer *without* knowing it first.
- `RealTrial → Questions`: Abrupt jump from `"The authors suspect it's in all of them"` to `"Two questions to think about."`
Other moves worked.

4. **Undefined or circular terms**
- **"points"** (`Charts`): undefined unit.
- **"train / training"** (`AnswerKey`+): undefined ML verb.
- **"one model for the air and the ocean together"** (`FiveMore`): unclear how this differs from `StandIn`'s model (which already takes both).
- **"separate entrance into the network"** (`FiveMore`): `"network"` appears once, undefined; `"entrance"` is opaque.
- **"practice harder on the unusual moments"** (`FiveMore`): vague metaphor.
- **"ninety-four percent of the ocean's ups and downs"** (`OldNews`): undefined metric (variance?).
- **"average the air in pairs / groups of four / eight"** (`HideMore`): spatial or temporal?
- **"build it in"** (`TellIt`): unexplained mechanism.
- **"step" / "notch higher" / "true response"** (`AnswerKey`, `SideEffect`): unspecified timescale, magnitude, and air metric.

5. **Zone-out points & ~10% cuts**
I'd zone out in `FiveMore` (unexplained ML tweaks) and `TheTrial` (teaching scientists what an RCT is via 1948 envelopes).
Cut:
- `Title`: `"The clinic is our own way of explaining it."` (-9w)
- `MoreData`: `"Our clinic shows why... hardly any steeper."` → `"In our clinic, seventeen times the patients just makes the wrong line more certain."` (-15w)
- `FiveMore`: `"Use one model... Neither one helps."` → `"Four other modeling tweaks fare no better."` (-42w)
- `TheTrial`: `"In 1948... modern randomized trial."` (-36w)
- `SideEffect`: `"We trained a small version ourselves, to see this happen."` (-10w; blurs whose data follows)
- `Questions`: `"And where else... what happened?"` (-19w)
Total: ~131 words (~10%).

6. **Plain summary & smallest fixes**
- **Problem:** AI atmosphere models trained on historical data underestimate ocean-warming effects (34% of truth) because coarse-graining hides fine air detail, turning the slow ocean into a proxy for what's missing.
- **Method:** On an equation-based toy planet, standard data and model tweaks fail, so the authors shuffle the ocean history, re-run the air equations under it, and train a new AI on those synthetic experiments.
- **Result:** One-step response rises from 34% to 97%, but sustained warming overshoots to ~1.5x truth. Another team fixed a related CO₂-vs-ocean tangle using randomized physics-model runs.
- **Unproven:** Why long runs overshoot; how badly real AI climate models fail; whether ocean-shuffling works for real Earth; whether flawed physics models pass their flaws to the AI.

**Smallest fixes (preferring cuts):**
- **Missing confounder (`StandIn`):** Add: `"here, hidden fine-scale air detail plays the sickness."`
- **Toy-planet opacity (`AnswerKey`):** Replace `"in the middle / around them"` with `"a few slow ocean variables and many fast air variables"`; specify `"average push on the air"`.
- **`OldNews`/`HideMore` clash:** Cut `"There are two reasons"`; fold the 94% stat into `HideMore` to show predictability *plus* missing detail causes collapse. Specify `"neighboring air locations"` for averaging.
- **Detour & transitions (`TellIt`, `TheTrial`):** Cut `TellIt` (or open with `"Even if you knew the answer..."`) and cut the 1948 TB history so `HideMore` leads straight into randomizing doses.
- **Jargon/filler (`FiveMore`, `SideEffect`, `Questions`):** Apply the #5 cuts.
