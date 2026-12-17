# climflow/pods

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (numbers, our reading, wording rules).

| name | what | length | voice, score |
|---|---|---|---|
| `episode` | Poke the Forecaster: one host. **Experiment first, machine second:** cold open (no music) on the question (can a rainforest move a plateau's weather half a world away?) → far apart, linked → the forecaster → the experiment (two copies, one nudge) → the relay → inside the room (46 delegates, two seating plans, a notebook passed one way; their own checks) → three suspects (the ocean, the notebook, the yardstick) → verdict ("a list of leads, not a map of the wiring") → two questions → back to the forest | 13:54 | `bella-vox`, `SPEED = 0.88`, `PACE` without `sentence`; `cascade` (duck 9 dB, ramp 1.2 s) |

The cover (`episode/cover.py`) says "the aigs pod · episode 35". Closing questions are "to think about".

## Experiments in this episode (for the owner's feedback)

- **A sound motif for the experiment** through the new per-episode `CUES` hook (`docs/PODCAST.md`): `nudge` (a pluck
  on the left, its echo on the right 0.55 s later: "poke here, listen there"), `relay` (left, centre, right) and
  `silent` (the pluck alone: a check where nothing should move). They are synthesized in `episode.py` and replace a spoken
  "imagine a map".
- **Suspects as structure:** the audit half is three named suspects, each with one plain test we'd want to see.
- **bella-vox at SPEED 0.88:** at 0.92 the VoxCPM2 clone ran 165 words a minute while speaking, and one dense line ran at
  234. At 0.88 it runs at 160.
- **GPT-6.3 Astra as an audio reviewer** ([../reviews/audio-review-gpt-6.3-astra.md](../reviews/audio-review-gpt-6.3-astra.md)):
  it found the fast line, the overall pace, and a relay note 8 dB too quiet. On a 13-minute file it measured more than it listened.

## What Whisper mishears here

"seating plans" sometimes comes back "seeding plans" (accepted). "Kexuan Zhang" is heard as "Kush Wen Zhang" (the
VoxCPM2 respelling is in `VOX_SAY`; a person should check it).

## Build

Dec 17, 2026: `episode/out/podcast/Climflow_pod.mp3`, 13:54, 91 lines, 0 flagged, mix WER 0.006 over 1,982 words (160
words a minute while speaking; 88 % speech), −16.2 LUFS, true peak −6.0 dBTP. Reviewed before the build: a cold reader
(Gemini 4 Neon high), a fact-check (GPT-6.2 Sol high) and a story read (Copilot) of v1, in [../reviews/](../reviews/)
(`script_v1.txt`; `script_v2.txt` is the reviewed revision, then pacing edits). Nobody has listened to it yet.

## Published

Dec 17, 2026: [archive.org/details/climflow-pod](https://archive.org/details/climflow-pod) (`Climflow_pod.mp3`, 20,027,696
bytes, checked with curl), feed episode 35 "Can poking an AI forecaster map the planet?" (site commit `f904646`, kept off
the /mull/ desk via `NOT_ON_DESK`).
