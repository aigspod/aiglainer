# reroute/pods

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (numbers, our reading, wording rules).

| name | what | length | voice, score |
|---|---|---|---|
| `episode` | What If CO2 Had Stayed at 1940?: one host, one picture kept throughout: a house, an attic that kept getting more insulation, and a smart thermometer that predicts the next hour. Cold open (one Earth; the what-if pulls CO2 and the oceans apart on purpose; the land turns colder) → how AI atmospheres work → the house (the thermometer credits the insulation) → two ways out (random experiments vs knowing the first effect) → tape over the dial (three steps; the heat is added on top of the prediction; ask a what-if by changing only the heat) → the dye toy (about a tenth; the catch) → the physics answer key (four exams; +6 % on the mild one) → the real record (is zero right? a CO2-blind model also gives zero; the stratosphere check) → the fine print (two conditions; the house's bitter night; the leak; Lean) → questions → back to the house | 16:08 | `bella-nicole-heart`, `SPEED = 0.92`, `PACE` without `sentence`; `encore` |

The cover (`episode/cover.py`) says "the aigs pod · episode 34". Closing questions are "to think about".

## Choices

- The house, thermometer, insulation, tape and calculator are ours; the show notes map each to the paper's term (s0, Γ, Eq. 3.3, Fig. 1c).
- **The oceans warmed because of the CO2.** The cold open says so, and the house section names the one place the analogy differs (mild winters
  have nothing to do with the attic). Without it, "credit for warmth that came from outside" reads as "CO2 got credit for the oceans' warming" (Fable's
  biggest catch).
- **The heat goes on top of the prediction, not into the house** (v1 said "add it straight to the house"; the cover's arrow was redrawn the same way).
- A smart *thermometer* that predicts, not a thermostat (which holds a temperature: "the house got warmer" trips on it).
- Two of the theorem's conditions aloud (A.2-A.3 and A.5); A.4 goes to the show notes because the formal model has no ocean.
- Cut from the narration to the notes: the 2-4× residual error, the 18× compute claim, 51 quantities, plain retraining, cyclones.
- One collapse aside, one sentence, after the foundation.

## What Whisper mishears here

Nothing flagged. "what-if" comes back "what, if"; "Lean" → "lean"; both pass.

## Build

Dec 5, 2026: `episode/out/podcast/Reroute_pod.mp3`, 16:08, 87 lines, 0 flagged, mix WER 0.000 over 2,415 words (162 words a minute while speaking; 91 %
speech), −16.2 LUFS, true peak −5.1 dBTP. Reviewed before the build by a cold reader (Gemini 4 Neon high), a fact-check (GPT-6.2 Sol high) and a
story-and-claims read (Fable 5.2 high) of v1: [../reviews/](../reviews/) (`script_v1.txt`, `script_v2.txt` is what was built). Nobody has listened to it yet.

## Published

Dec 5, 2026: [archive.org/details/reroute-pod](https://archive.org/details/reroute-pod) (`Reroute_pod.mp3`, 23,238,872 bytes, checked with curl),
feed episode 34 "What if CO2 had stayed at 1940?" (site commit `40df832`, kept off the /mull/ desk via `NOT_ON_DESK`).
