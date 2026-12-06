# ReRoute podcast, script_v1: story-and-claims read

Reviewer: Fable 5.2 (high). Read against the paper text (appendices included, figures not rendered), the topic notes
and the house rules. L-numbers are lines of `script_v1.txt`. The script has 2,668 spoken words; with the edits in
section 3 applied to a scratch copy it comes to 2,485.

**Verdict.** The spine is good and the house is the right picture. Three things need fixing before it is built: the
script never says the oceans warmed *because of* CO2, so a beginner can leave thinking the AI over-blamed CO2 for
warming that "really came from the oceans"; step two of the trick is drawn wrong (heat goes onto the prediction, not
into the house); and it speaks 17 caveats where the house rule allows 2-3, most of them stacked in two stretches that
sag.

## 1. Story

1. **The what-if is never framed as artificial. This is the biggest risk in the script.** L8 ("as if most of the
   warming over land had come from carbon dioxide alone"), L35 ("credit for warmth that came from outside"), L61 ("give
   a cause the credit for something else") and L94 ("the warming that came from the oceans") all work in the house,
   where mild winters have nothing to do with the attic. On Earth the oceans warmed because of the CO2. The run asks a
   narrower thing: with the oceans pinned to their history, what does the gas do to the air directly? Without one
   sentence saying so, the takeaway is "CO2 got credit that belonged to the oceans", which is wrong and sounds like a
   contrarian talking point. Say it in the cold open (edit 1).
2. **Hook yes, expectation and stakes no.** "We only get one Earth, and it only ran once" is a strong open. But the
   twist (land a lot colder) arrives before the listener knows what to expect, so "that's very likely too much" is
   taken on trust. And nothing says why a what-if matters. One line each (edits 1, 3).
3. **The question changes between the open and the close.** L9 asks "can you fix a model like that without running a
   single new experiment, if you know how carbon dioxide first acts on the air?": it is phrased in terms of a solution
   and an "experiment" the listener hasn't met. L124 asks the better one: "can you get an honest what-if out of one
   tangled history?" Use that wording at both ends (edit 1).
4. **The turn is real, late and unplanted.** "But is no difference the right answer?" (L95) and "simply stopped
   listening" (L98) are the best lines in the script. They land around word 1,800 and rest on a fact first given at L96
   (the house would still be a little cooler). Plant it at L35, when the what-if is first asked in the house. Then the
   listener can catch the problem themselves when the rerouted map shows "almost no difference" (edits 4, 9).
5. **A promised callback never comes.** L80: "remember it, because it comes up again." It doesn't. The payoff belongs
   in the real-record section: the one graded exam that asks the same kind of question (CO2 held, history's oceans) is
   the one where rerouting did not beat the original (edit 9).
6. **Sag one: L78-87.** Four results, then four caveats in a row ("though… though… and… one more thing"), five numbers
   in about 150 words. This is the "peer review aloud" pattern from CONTEXT.md. Also "three tests" (L63) and then "four
   tests" inside the second (L78) collide by ear: call the inner ones exams.
7. **Sag two: L105-120.** 409 words of theorem, worries and cost after the turn: the wind-down is longer than the
   turn. The two sections also fail to meet: L107 states the condition "the same in every situation", and L116 says
   clouds and moisture change the heating, which is that condition failing, but the script never connects them. Merge
   into one section built on two conditions (edit 10). A second "One. Two. Three." list (L107-109) so soon after the
   first (L50-52) also blurs by ear.
8. **The ending pays off the house**, and "a world that never happened" answers the first line. But the last sentence
   aims at the wrong thing: "nobody has checked their answer" points at whoever worked out the heat. The heat is the
   checkable part. What can't be checked is the what-if (edit 11).

### The analogy, part by part

| house | paper | verdict |
|---|---|---|
| thermostat that predicts next hour | emulator `G(x, s, z)`, six-hour steps | Right. But a thermostat holds a house at a set temperature, so "the house got warmer over forty years" trips on the one thing people know about thermostats. "Smart thermometer" removes the problem with a one-word swap. |
| mild winters | sea-surface temperature and sea ice (`z`) | Right as a prescribed outside condition. Misleads on cause: winters are independent of the attic, the oceans are downstream of CO2 (item 1). |
| insulation reading | global-mean CO2, one number (`s`) | Right. |
| "the record can't tell them apart" (L31) | Sec. 1: "relying too strongly on CO2 as a proxy" | Slightly too strong. Every summer and winter at one attic thickness tells them apart a little; it is the slow drift that is tangled. Low priority. |
| what-if: no insulation, mild winters | CO2 at 1940, history's oceans (Sec. 4.2.2) | Right. In the house a true answer exists; on Earth nothing can grade it. |
| builder's calculator | `Γ`: RRTMG run once on a climatological-mean state, scaled by log(s/s0) (App. E.1) | Right, and its flaw is the paper's flaw. Real insulation keeps in more heat on a bitter night than a mild one, so one number "every hour" (L44) is wrong for a house in the same way a state-independent `Γ` is wrong for air. The script hides this at L44 and then explains the worry in atmosphere terms at L116. Use the house (edits 5, 10). |
| "add it straight to the house" (L51) | `+ Γ(s0, s)` on the output, Eq. 3.3 | **Wrong picture.** The records are the real house with its real attic. Nobody heats it. The number is added on top of the thermostat's prediction, and the sum is what gets compared with the record. A listener who pictures a heater in the house double-counts the insulation and can't see why retraining on the same records makes sense. |
| "it has felt heat from the sun, the furnace, the walls" (L54) | topic notes, "our reading" | Ours, not the paper's, and unlabelled. Strains where the notes say: CO2 cools the upper air, which no furnace does. |
| (missing) | Fig. 1c: backbone stays at `s0`, only `Γ(s0, s′)` changes | The script never says how you *ask* the what-if once the dial is taped. A beginner will wonder. One sentence (edit 6). |

### Is "taping over the reading" accurate for Eq. 3.3?

Yes for the first term, `G(x, s0, z)`. The backbone gets the same number every time, so the reading carries no
information, and the script says it correctly at L50 ("always told the attic is at one fixed, ordinary thickness").
"Tape the needle down" is closer than "tape over", since the network still receives a number. Three gaps:

- The second term is added to the prediction, not to the world (table above).
- The "extra heat" is measured from the taped thickness, and it is negative when the real attic is thinner. For the
  1940 question the hand-in is less than ordinary, not zero. Say "compared with that ordinary attic" once.
- "It can't even see the insulation anymore" (L53) is true of the dial and false in spirit. The weather is nearly a
  calendar, so the thermostat can still guess the attic. L53's "nothing left for it to wrongly pin on the insulation"
  is trivially true once the dial is taped. The claim that matters is that nothing is left over that moves with the
  insulation, and that holds only if the calculator is exact. L53 says "handed in, exactly", which L116 then takes
  back. Make it an "if" at L53 and pay it off later (edits 5, 10).

## 2. Claims

Numbers check against the paper: about a tenth (0.0082 vs 0.0784), six percent worse, eighteen percent, about a
third, the cyclone counts, two GPUs under a day, three assumptions matching Thm. 3.1. Problems, worst first:

1. **L110, "like four times the carbon dioxide": wrong example.** In the paper's 4x exam the model had trained on 4x
   climates (Table 1), and 1940 CO2 is inside the real record. In both climate tests the *value* was seen; the
   *combination* is new. The authors' "data alone can't check it" is about targets outside the record (Remark A.2,
   regime 3). Cut the example.
2. **L125, "Where there's an answer key, that helped, most of all far from history": overstated.** It helped on three
   of four climate exams and was slightly worse on the one closest to the headline question.
3. **L53, "handed in, exactly"**: not for climate. It is the first effect only, computed on one average atmosphere.
4. **L15, L85, L98, "outside reviewers"**: a listener hears human experts. They are three AI models (I am one). Say so
   once at L15 and drop the two later attributions; the points stand on their own.
5. **L108, condition two (A.4), should not be spoken.** After ten minutes of "CO2 and the oceans moved together", "the
   cause goes up and down independently" sounds like a contradiction the script doesn't resolve. It is one: the
   paper's causal model has no ocean in it (the notes already send this to the show notes). Say "two of the conditions
   matter here". Also L106: "the what-if question" should be "a what-if", because the theorem's what-if lets
   everything downstream respond and the tested one pins the oceans.
6. **L57, "the response of a simple ocean … is left to the AI"**: only the 4x exam has a slab ocean; everywhere else
   the oceans are handed in, which is the premise of the episode. Cut.
7. **L82, "jumping around at random, unlike anything in training"**: the paper says only that CO2 "varies
   independently of SST over a wide forcing range", and "4x IC3" is unexplained. Say "set at random, with no tie to
   the oceans".
8. **L8, "most of the warming"**: the paper says "much" and "a substantial portion".
9. **L80, "I'd call it a small step back"**: the text gives no spread for that bar, so neither "comparable" nor "step
   back" can be judged. State the six percent, keep the authors' word, drop ours.
10. **L84, "two to four times"**: my number from the paper review, and soft. The 4x score is member-wise over 90 days
    and carries weather noise; the factual score is a multi-year mean. Cut.
11. **L120, eighteen times**: it compares a fine-tune (backbone cost excluded, App. D) with training the other model
    outright, and the paper never shows the figures. Cut the claim; keep "less than a day on two graphics chips" where
    it is a story beat (L57).
12. **L43, "They carry the physics model's own assumptions"**: the paper's point, but the rerouted model's heating
    also comes from a physics code, and so does the answer key. Cut rather than hedge.
13. **L62, the collapse aside**: three sentences about another paper's toy, not checkable from this paper. The house
    rule allows one light aside. Keep the first sentence.

**Ours, to be flagged as ours:** L54 (the "already knows heat" picture); L96-97 (small cooling, not zero: the paper
treats near zero as the goal, Fig. 4 caption); L99 (the upper-air check); L117 (already flagged, good); L119
("radiation is physics we know well", "much fuzzier").

**Caveats: 17 spoken, keep these.** (a) The real-record map can't tell right from "stopped listening", with "not
zero" as its setup. (b) The one graded exam of the same kind did not improve. (c) The handed-in heat is approximate
and a wrong path was never tested. Keep one line each for: the toy was given the whole one-step answer; no
head-to-head with the expensive-runs model; the records must pin down the answer; the Lean line. Cut from the
narration, to the show notes: 2-4x, plain retraining, 51 quantities, cyclones (claim and hedge both), A.4, the other
sciences, 18x.

**Not understated anywhere that matters.** The 4x gain is well outside the member spread (0.162 ± 0.012 to
0.132 ± 0.010); "eighteen percent less error" is fair as it stands.

## 3. Line edits

1. **L6-9, cold open.** After L6 add: "On the real Earth, the oceans warmed because of the carbon dioxide. This
   what-if pulls the two apart on purpose." After "it'll give you an answer." add: "You'd expect a small change. The
   oceans are just as warm." Then:
   "As if most of the warming over land had come from carbon dioxide alone, even with the warm oceans still right
   there." → "As if much of the warming over land hung on the carbon dioxide number alone."
   "So today's question: can you fix a model like that without running a single new experiment, if you know how carbon
   dioxide first acts on the air?" → "And this model had passed its ordinary tests. So today's question: can you get
   an honest what-if out of a model that has only ever seen one history?"
2. **L15.** "We checked their numbers, and we asked a few outside reviewers to pick at it" → "We checked the numbers,
   and had three AI models pick the paper apart".
3. **L24.** Add at the end: "What-ifs are what climate models are for. What happens if we emit more, or less?"
4. **L35.** "It predicts a cold house. Much colder than it would really be. Because it gave the insulation credit…" →
   "The true answer is a slightly cooler house. The insulation did do something. But the thermostat predicts a cold
   one. It gave the insulation credit for warmth that came from outside."
5. **L42-53.**
   "while the ocean does something else" → "whatever the ocean is doing".
   Cut "They carry the physics model's own assumptions."
   "keeps in, every hour." → "keeps in, each hour, on a typical day."
   "and add it straight to the house." → "compared with that ordinary one, and add it on top of the thermostat's
   prediction."
   "The insulation's part of the warming has already been handed in, exactly. … So there's nothing left for it to
   wrongly pin on the insulation. It can't even see the insulation anymore." → "The insulation's first job is already
   done. What's left to explain is the weather, and how the house responds to heat. So if the calculator is right,
   nothing is left over that rises and falls with the insulation. Hold on to that if."
6. **L54-57.**
   "And it already knows how a house responds" → "Here's how I picture why that can work. The thermostat already
   knows how a house responds".
   After "something it understands." add: "And to ask a what-if, you leave the tape on. You only change the heat you
   hand in, to match the attic you're asking about."
   Cut ", the response of a simple ocean". After "the same old data." add: "That took less than a day, on two
   graphics chips."
7. **L62.** Cut from "In that paper's toy planet" to "ReRoute hides the input."
8. **L76-87.**
   "graded against them." → "graded against them, with one overall score across dozens of quantities."
   "four tests" → "four exams".
   "I'd call it a small step back, and remember it, because it comes up again." → "Remember this exam. It asks the
   same kind of question we started with."
   "jumping around at random, unlike anything in training" → "set at random, with no tie to the oceans".
   Cut L84, L86 and L87. L85 → "One comparison is missing. The paper never shows the model that was trained on the
   expensive random runs, on these same exams. So you can't tell whether the cheap fix gets you all the way there, or
   part of the way."
9. **L95-101.**
   After "But is no difference the right answer?" add: "The paper doesn't ask. This part is our reasoning."
   L96 → "Go back to the house. Skip the insulation, and the true answer was a slightly cooler house. Not an unchanged
   one."
   "So climate scientists would expect" → "So you'd expect".
   "And there's a sharper problem, which one of our reviewers spotted. A model that ignored carbon dioxide completely
   would also show exactly zero difference." → "And there's a sharper problem. Tape the dial and hand in nothing at
   all, and you'd also get exactly zero difference."
   After L98 add: "And remember the one exam with an answer key that asked this same kind of question. Carbon dioxide
   held, oceans following history. There, rerouting didn't beat the original."
   Cut L101 (cyclones).
10. **L103-120, replace both sections with one, "The fine print":**
    > The paper also makes a promise, in mathematics. In plain words: if certain conditions hold, the answer to a
    > what-if is fixed by ordinary records, plus the known path. Two of those conditions matter here.
    > The first. The cause touches the system only through the door you supplied, and what it adds there is the same
    > in every situation.
    > In the house, that already fails. Insulation keeps in more heat on a bitter night than on a mild one. The
    > calculator's typical day is only typical.
    > The atmosphere is the same. The authors worked out the heating once, on one average atmosphere. But clouds and
    > moisture change how much carbon dioxide heats the air.
    > So a piece of carbon dioxide's effect is left over in the records. And the network can still see the ocean
    > temperatures, which rose along with carbon dioxide. In our reading, it can pin the leftover on the oceans. A
    > smaller version of the very same mistake.
    > The authors say plainly that the method needs near-exact knowledge of how the cause enters. But they never test
    > a deliberately wrong path. That's the experiment I'd most like to see.
    > The second condition. What the records show has to be enough to pin down the answer at the setting you're asking
    > about. For a setting the records never contained, the authors themselves say that's an assumption the data alone
    > can't check.
    > They also had the core argument checked by a computer, in a proof language called Lean. That means the
    > conclusion really does follow from the conditions. It can't tell you whether the real atmosphere meets them. A
    > proof checked by machine is not a climate model checked by machine.
11. **L125, L133.**
    "that helped, most of all far from history." → "that helped on the extreme exams, and not on the mild one."
    "Just remember that somebody had to work out that heat, and nobody has checked their answer against a world that
    never happened." → "Just remember two things. Somebody worked out that heat for a typical day. And the attic you're
    asking about was never built, so nobody can check the answer."
12. **Optional, throughout:** "thermostat" → "thermometer"; at L54 "the furnace" → "the stove".

## Not checked

- Figures were not rendered: what Fig. 4 looks like rests on its caption and the text.
- The collapse-paper sentences (L62) and the design of the random-CO2 runs (Clark et al. 2026) are not in this paper.
- "Small cooling over land, warmer upper air" is standard fixed-ocean physics from my own knowledge, not from the
  paper.
- Nobody has heard any of this: the edits were word-counted on a scratch copy, not listened to.
