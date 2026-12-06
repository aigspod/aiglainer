# reroute/videos

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (numbers, our reading, wording rules). Two journey-style
explainers of the same paper with different spines, so a viewer can watch either alone. Shared drawing code is
`earth/rrkit.py` (house, emulator box, globe, calendar, bars, title card, figure crops from `earth/data/`); `tape/tapekit.py`
builds on it. A change to `rrkit.py` changes both videos and all eight shorts.

| name | title (= upload title) | spine | length | voice, score | link |
|---|---|---|---|---|---|
| `earth` | Hold CO2 at 1940, and This AI Cools the Land. Why? | the 1940 what-if → how AI atmospheres learn → CO2 as a calendar → the costly fix → the trick (tape, heat on top) → the physics answer key and scoreboard (Fig. 3) → what's missing → the real record (Fig. 4) → is zero right? (our reasoning, stratosphere check) → cyclones (Fig. 8) → fine print → verdict, questions | 9:10 | `michael-onyx`, `SPEED 0.94` + PACE; `analog` (arp from AnswerKey to IsZeroRight) | [-zQIXhQHVHA](https://youtu.be/-zQIXhQHVHA) (Dec 5) |
| `tape` | Why Does This AI Think CO2 Is a Calendar? | the calendar hook → how they learn → the house and smart thermometer → two ways out → tape over the dial (three steps; what-if = change only the heat) → why it works ("if the calculator is right") → the dye toy → the promise (two conditions, Lean) → the leak (our reading) → what it bought (four exams) → questions | 9:47 | `bella-nicole-heart`, `SPEED 0.96` + PACE; `mysterium` | [qKWd1fEEB98](https://youtu.be/qKWd1fEEB98) (scheduled Dec 8) |

Fork notes for `tape`: [tape/NOTES_FOR_PARENT.md](tape/NOTES_FOR_PARENT.md).

## Choices

- The calendar, tape, house and thermometer are our pictures; each description's notes map them to the paper (s0, Γ,
  Eq. 3.3, Fig. 1c). The 1940/2019 ppm values on the calendar are rounded real-world numbers, labelled "our picture".
- Both cold opens say the oceans warmed *largely because of* the CO2, and that the what-if pulls the two apart on purpose.
- The heat goes **on top of the network's prediction** (Eq. 3.3), never "into the house".
- `earth` says "much of the land colder", never a number of degrees read off the colour scale; the thumbnail said
  "freezes" once and was changed to "cools the land".
- "Is zero right?" is said aloud as our reasoning (all three paper reviewers agree), with the +6 % mild-test callback.
- Not aloud: 2-4× residual error, the 18× compute claim, per-quantity results; they are in the description notes.
- Whisper drops "Thanks for watching": the end line is "That's all for now. The paper is linked in the description."

## Build

Dec 5, 2026. `earth`: `out/narrated/hold_co2_at_1940.mp4`, 9:10, 0 flagged, mix WER 0.004 over 1,223 words; frames and
thumbnail sizes looked at. `tape`: frames and thumbnail looked at; see the fork notes (mix WER 0.006 over 1,407 words; worth one listen for "Caltech").
Reviewed as scripts by Fable 5.2 high (story and claims), GPT-6.2 Sol high (facts) and Gemini 4 Neon high (cold
reader): `../reviews/`. Nobody has listened to either yet.

The `tape` description was 5,725 characters and YouTube refused it (limit 5,000): notes were trimmed in `project.py` to 4,854.
