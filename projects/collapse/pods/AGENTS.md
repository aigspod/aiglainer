# collapse/pods

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (numbers, the two routes, our re-run, wording rules).

| name | what | length | voice, score |
|---|---|---|---|
| `episode` | Warm the Ocean. Does the AI Notice?: one host, one picture kept throughout: a room, an iron stove and a guesser who predicts the thermometer. Cold open (watching vs turning the dial) → a tiny planet with an answer key (Lorenz-96) → it passes every test → the poke (34 %, about a tenth) → the stove leaves a mark (Route 1; the swap) → the window you can't see (Route 2; started right, trained wrong) → good ideas that fail (and the helper whose help gets cancelled) → roll the dice (shuffled X) → the catch (long-run overshoot; our re-run) → the real ones (signs, not proof) → questions → back to the room | 18:07 | `bella-nicole-heart`, `SPEED = 0.90`, `PACE` without `sentence`; `daylight` |

The cover (`episode/cover.py`) says "the aigs pod · episode 33". Closing questions are "to think about"; no chimes.

## Choices

- The room, stove, window, helper and dice are ours; the show notes map each to the paper's term (Route 1, Route 2, shuffled-X record).
- The window is a clue *at a given thermometer reading*. Our guess about the overshoot ("drafts settle into a pattern") is said aloud as a guess, and ours.
- Longer blocks in our re-run are **intact pieces of the ocean's history, shuffled**. The ocean keeps moving inside a piece: it is not held still. An early build
  said "holds still"; the video fork caught it, and the line and show notes were fixed before anything linked to the file.
- `SPEED = 0.90`: at the usual 0.96 this script (short words, short sentences) ran 180 words a minute while speaking.

## What Whisper mishears here

"That's a question about El Niño. It's a question about…" lost a word ("not"): rephrased. "what-if questions" came back "what? If questions": rephrased.
"toy version of an El Niño", "Edward Lorenz" → "Lawrence": passed, left as they are.

## Build

Dec 3, 2026: `episode/out/podcast/Collapse_pod.mp3`, 18:07, 103 lines, 0 flagged, mix WER 0.005 over 2,850 words (157 words a minute overall, 172
while speaking; 91 % speech), −16.2 LUFS, true peak −5.2 dBTP. Reviewed before the build by a cold reader (Gemini 4 Neon high), two fact-checks (GPT-6.2 Sol
high) and a story-and-claims read (Fable): [../reviews/](../reviews/). Nobody has listened to it yet.

## Published

Dec 3, 2026: archive.org item `collapse-pod` (`Collapse_pod.mp3`, 26,095,788 bytes); feed episode 33, "If you warm the ocean, does the AI notice?", art
`images/ep033.png` / `images/thumbs/ep033.jpg`, kept off /mull/ via `NOT_ON_DESK` (`ep33` and the arXiv link).
