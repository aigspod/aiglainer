### 1. After ~220 words (through "formally reviewed it yet")
Fast AI weather models that scientists want to use for "what-if" climate experiments—like warming the ocean—can forecast weather accurately while barely responding to the ocean at all, which would make their climate predictions untrustworthy. (No guessing on the stakes; I am guessing *how* a model can ignore an input it's given.)

### 2. After ~450 words (end of *The room and the stove*)
AI weather models learn by trial-and-error next-step guessing from past records, with no built-in physics—like someone guessing a room's temperature one minute ahead from a thermometer and stove. Being great at passive forecasting ("watching") doesn't guarantee you know what happens when you actively change a variable ("acting").

My picture didn't fully break, though it snagged at: *"What happens if I reach over and turn the stove up?"* A heavy iron stove doesn't have a quick dial, and I don't yet see *why* someone watching the stove thousands of times wouldn't know its effect—though that feels like an intentional cliffhanger.

### 3. Section by section
- **Cold open:** Understand the paradox (good forecasts, bad ocean-warming experiments). *Question:* Why listen? *Supplied:* What "AI weather models" roughly are. *Transition:* Start.
- **Welcome:** Understand authors, preprint status, roadmap, and host mini-replication. *Question:* Who did this and where are we going? *Supplied:* Nothing. *Transition:* Clear.
- **The room and the stove:** Understand trial-and-error learning and watching vs. acting. *Question:* How do these models learn? *Supplied:* Why passive watching fails at acting (deferred). *Transition:* Promised in Welcome.
- **A tiny planet:** Understand they use chaotic Lorenz equations (8 slow ocean numbers, fast air numbers) and blur the air so ground truth is computable. *Question:* How do you test this without a spare Earth? *Supplied:* Why the numbers are "in a ring" and how "blur" maps to real climate grids. *Transition:* Promised.
- **Passing every test:** Understand the model passes standard tests yet hiding the ocean barely hurts forecasts. *Question:* Does it look fine by usual metrics? *Supplied:* Why "better than assuming nothing changes" is a respectable bar—sounds flimsy. *Transition:* Logical, though unannounced.
- **The poke:** Understand nudging the ocean gives 34% response; two air timesteps cut error 5x but drop response to 11%; ocean swaps lag 50 steps. *Question:* How badly do interventions fail? *Supplied:* What "chatbot network" means and how long 50 steps is. *Transition:* Clear.
- **The stove leaves a mark:** Understand cause #1 (imprint): 94% of ocean state is already encoded in blurred air, so the ocean input is redundant. *Question:* Why ignore the ocean? *Supplied:* How two snapshots encode ocean trend better than one. *Transition:* Clear.
- **The window you cannot see:** Understand cause #2 (omitted-variable bias): hidden fine-scale air opposes the ocean, so training pulls even a 100%-correct model down to 58%. *Question:* Why doesn't more training fix it? *Supplied:* *Why* fine-scale air opposes the ocean (asserted, not explained). *Transition:* Clear.
- **Six good ideas:** Understand 17x data, joint modeling, one-way ocean, and even a hard-coded ocean rule (if the ocean stays visible) all fail. *Question:* Do obvious fixes work? *Supplied:* What the other three ideas were and how a model "subtracts" a built-in rule. *Transition:* Clear.
- **Roll the dice:** Understand re-running the physics with a randomized ocean restores 1-step response (97%), like an RCT. *Question:* What works? *Supplied:* Whether random jumps destabilize the physics equations. *Transition:* Clear.
- **The catch:** Understand under sustained warming, normal models recover to 60–80% while the dice model overshoots to 150%, possibly missing hidden-variable adjustment. *Question:* What does the fix break? *Supplied:* Wait—are the "windows" part of the true answer now? *Transition:* Promised.
- **What about the real ones?:** Understand unproven in real Earth AI models; some suggestive flaws and one promising CO2/ocean-separation fix. *Question:* Does this hit real climate models? *Supplied:* What coupling to a "full ocean model" involves. *Transition:* Clear.
- **Watching and acting:** Understand the recap and broader caution against trusting observational models for interventions. *Question:* What's the takeaway? *Supplied:* Nothing. *Transition:* Clear.

### 4. Undefined (or circularly defined) technical terms
- **network** (*The poke* onward): abruptly replaces "AI model" without definition; "kind of network behind today's chatbots" defines it via another black box.
- **chaotic / chaos theory**, **El Niño**, **climate model**: assumed known (borderline acceptable for this audience).
- **run / runs** (*The poke*, *Six good ideas*): simulation jargon, never introduced.
- **passes through the data** (*The window you cannot see*): ML jargon for epochs.
- **random state** (*Roll the dice*): mild math/physics jargon.
- **full ocean model** and **training data** (*What about the real ones?*): suddenly swap in for "ocean" and "past record."

**Worse in the second half?** Slightly. The first half stays disciplined; from *The poke* onward, ML and modeling shorthand ("network," "runs," "passes," "training data") creeps in.

### 5. Lines demanding a mental figure or >2 numbers
- **Mental diagram:** *"It has just eight slow numbers, arranged in a ring. Those play the ocean. Each one drives a crowd of fast, jittery numbers around it."* (Spatial geometry I can't hold while driving.)
- **Number pileup 1:** *"They let it see two moments of air instead of one, now and just before, which many of the best weather models do. And its forecast error drops, by more than five times. Its response to the ocean drops too. To about eleven percent."* (Coming straight off 100%, 34%, and a third.)
- **Number pileup 2:** *"The authors try six sensible ideas. I'll give you three."* (Followed by "seventeen times," "half," "seventh"—needless bookkeeping.)
- **Number pileup 3:** *"In the end it gets to sixty percent of the true response, or about eighty for the version that sees two moments. And the dice-trained model, the one that was right at step one? It sails past. It ends up at about one and a half times the true response."* (Five numbers in two sentences.)

### 6. Where I'd zone out or stop
1. ***Six good ideas***: A list of failed tweaks after I already get why passive data fails, made worse by "six… I'll give you three… even a seventh" and the opaque "ocean fixed in advance" climate-model inside baseball.
2. ***The catch***: Right after the natural climax of *Roll the dice*, you dump five percentages, say "the authors don't know why," and flip the meaning of the windows. While driving, I'd tune out here.

### 7. Plain-language summary
- **Problem:** Fast AI weather models trained on historical records can forecast accurately yet fail to show how the atmosphere actually responds if you intervene on the ocean.
- **Method:** Using a small chaotic toy system with known equations—and feeding AI models only blurred air—the authors perturb or swap the ocean, diagnose the failure, and test fixes including re-running the equations with a randomized ocean.
- **Result:** Standard models capture only ~34% of the true next-step push (dropping to 11% with two air snapshots despite 5x better forecasts) because the ocean's history is already imprinted in the air and hidden fine-scale air details create omitted-variable bias that actively trains the model away from truth. Passive fixes fail. Randomizing the ocean fixes one-step response (97%) but overshoots sustained warming by ~50%.
- **Still unproven:** Whether and how strongly this happens in real AI climate models, what actually causes the sustained-warming overshoot, and whether mixing a few physics perturbations into historical data fixes both timescales.

---

### Analogy audit & smallest fixes
The analogy mostly holds, but **breaks in three places**:
1. **Heavy iron stove vs. instant dice rolls:** A stove that "warms up slowly" can't jump to a random temperature every minute.
   - *Fix (Roll the dice):* Replace `"Every minute, roll dice, and set the stove to whatever comes up."` → `"Forget the slow warm-up—every minute, roll dice and snap the stove straight to a new heat."`
2. **"Rule on the wall" breaks when you hide the stove:** If the guesser can't see the stove, they can't use a rule written on the wall either.
   - *Fix (Six good ideas):* Cut the wall metaphor. Replace `"Write the true rule on the wall. Build the correct push from the ocean right into the model, so it can't be missed. But leave the stove in view."` → `"Build the true push from the ocean right into the model, while still letting the rest of the model see the ocean."` And replace `"Take the stove out of view, so the rule on the wall is all it has, and then it works."` → `"Hide the ocean from the rest of the model, so only that built-in rule can use it, and then it works."`
3. **Windows flip from "confounder" to "part of the true answer":** In *The window you cannot see*, true warming means nobody touched the window; in *The catch*, true evening warming includes people opening windows.
   - *Fix (The catch):* Replace `"In the dice house, the stove never stays hot long enough for anyone to open a window. So the model never learns that people do."` → `"Over a whole evening, people really do open the windows, limiting the warming. In the dice house, the stove never stays hot long enough for that, so the model never learns the pullback."`

**Other smallest script fixes (cuts preferred):**
- *A tiny planet* (drop ring geometry): Replace `"It has just eight slow numbers, arranged in a ring. Those play the ocean. Each one drives a crowd of fast, jittery numbers around it."` → `"It has just eight slow numbers for the ocean, driving a crowd of fast, jittery numbers for the air."`
- *Passing every test* (keep temperature anchor): Replace `"When the ocean is high, is the air high too"` → `"When the ocean is warm, is the air warm too"`.
- *Six good ideas* (cut list bloat): Replace everything from `"The authors try six sensible ideas."` through `"None of the six gets past half of the true response. There's even a seventh, and I love it."` → `"The authors try six sensible fixes—including seventeen times more data, and one model for ocean and air together. None gets past half of the true response. One test is even wilder."`
- *The catch* (cut excess stat): Replace `"In the end it gets to sixty percent of the true response, or about eighty for the version that sees two moments."` → `"In the end it climbs to about sixty percent of the true response."`
- *Jargon scrub:* Replace `"network"` → `"model"`, `"passes through the data"` → `"rounds of practice"`, and `"training data"` → `"past record"`.
