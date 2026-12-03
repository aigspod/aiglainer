1. **OldNews / MoreData — “There are two reasons.” / “Our clinic shows why.”** The clinic demonstrates **Route 2**, omitted-variable bias. It does not demonstrate **Route 1**, where two observed inputs contain redundant information. The blood-test analogy describes Route 1 honestly, but that blood test does not exist in the clinic simulation. Furthermore, Route 1 makes the correct sensitivity harder to learn; Route 2 makes the wrong sensitivity optimal for forecasting. That distinction is central to the paper (§§3.4.1–3.4.3).  
   **Add:** “In the first case, the right answer is hard to learn. In the second, the best forecast actually favors the wrong answer.”

2. **AnswerKey — “It gives thirty-four percent.”** Thirty-four percent of what? Newcomers could mistake this for forecast accuracy or the response of the entire atmosphere. It is the retained sensitivity of the regional mean air state to the local ocean forcing, averaged across test states (§2.3, Table 1).  
   **Replace:** “It gives just thirty-four percent of the true one-step sensitivity.”

3. **End — “For that, you need to know how the pill works. Or you need to roll the dice.”** A false dichotomy. Causal effects can sometimes be identified from observational data. Knowing the effect also does not require knowing the underlying mechanism. The paper explicitly distinguishes the two routes in this respect (§4.3).  
   **Replace:** “Sometimes, you have to go beyond the record and run an experiment.”

4. **MoreData — “More charts just make you more sure of the wrong answer.”** This conflates a biased causal estimate with a valid predictive estimate. Moreover, additional data can in principle overcome Route 1 (§§3.4.1, 4.3; `make_clinic.py`).  
   **Replace:** “More charts make the line more certain, but they don't tell us what the pill does.”

5. **HideMore — “The more you hide, the more the ocean becomes a clue about what's hidden.”** The paper demonstrates declining retained sensitivity with increasing coarsening, not increasing predictive information about the hidden state. Crucially, the hidden atmospheric processes tend to **oppose** the direct ocean forcing in this system (§3.4.2, Fig. 14).  
   **Replace:** “The ocean gives the model a clue about hidden processes that tend to cancel its push.”

6. **ColdOpen — “It gets very good at guessing how each patient will do tomorrow.”** The simulation fits a straight line. It contains no neural network or demonstrated individual forecasting skill. The hidden sickness and independent noise make individual outcomes uncertain (`make_clinic.py`).  
   **Replace:** “It learns to predict how patients do on average.”

7. **TwoQuestions — “Three points a pill really is your best guess.”** Three is the slope of the best-fitting **straight line**, not necessarily the optimal predictor for every dose. The dose-generating process includes rounding and clipping (`make_clinic.py`).  
   **Replace:** “Three points a pill is the best-fitting straight line.”

8. **RealTrial — “Their older AI atmosphere had learned from the recent past.”** The relevant ACE2-SHiELD emulator learned from physics-model simulations driven by historical conditions. The wording suggests it learned directly from observations (Clark, §§2.1.1, 3.2.2).  
   **Replace:** “Their older AI atmosphere had learned from simulations of the recent past.”

9. **SideEffect — “We trained a small version ourselves, to see this happen.”** Unverifiable from the supplied files. `make_clinic.py` does not implement Lorenz-96 or train an emulator. The paper itself documents the following behavior (§4.1, Fig. S6).  
   **Replace:** “Here's what happens in the paper.”

10. **SideEffect — “So it passed the test it was trained for.”** The shuffled-record emulator was trained to forecast, not directly to match the correct sensitivity. This matters because recovering sensitivity without explicitly prescribing it is the result (§§2.2, 3.5).  
    **Replace:** “So it gets the first step right. That doesn't mean it gets the long-term response right.”

11. **TellIt — “And the model learned to cancel more than half of it.” / Shuffle — “And thirty-four percent becomes ninety-seven.”** The extracted text confirms both qualitative results, but does not expose the numerical dots in Fig. 17. I cannot independently certify these magnitudes from the supplied text (§3.5, Fig. 17).  
    **Replace, if the figure values are unverified:** “And the model learned to cancel much of it.” / “And nearly all of the true sensitivity comes back.”

12. **TheTrial — “So the sickest patients end up spread out evenly.”** Randomization breaks systematic dose assignment; it does not guarantee exact balance among 400 patients (`make_clinic.py`).  
    **Replace:** “Now the sickest patients are no more likely to get a big dose.”

13. **TheTrial — “All we changed is who decides.”** The simulation also draws fresh outcome noise for the same patients. The dose-assignment mechanism is the only structural change (`make_clinic.py`).  
    **Replace:** “We broke the link between sickness and dose.”

14. **TheTrial — “Random numbers did, sealed in envelopes.”** Strictly, the envelopes contained concealed treatment assignments derived from random numbers, not the random numbers themselves. The 1948 date, randomization, sealed envelopes, and characterization as a landmark modern randomized trial are historically defensible ([original MRC trial, p. 770](https://www.bmj.com/content/bmj/2/4582/769.full.pdf#page=2)).  
    **Replace:** “Treatment was assigned at random, using sealed envelopes.”