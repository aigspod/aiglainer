# decoding/pods

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (numbers, accuracy notes, wording rules).

| name | what | length | voice, score |
|---|---|---|---|
| `episode` | The Half-Finished Forecast: one walk down a corridor of sixteen painters and back. You can't read the canvas (the translator); big brush, then small; send the painters home and there's still a forecast; two more corridors; do wind and pressure fit? | 18:11 | `bella-vox`, `SPEED = 0.88`, `PACE` without `sentence`; `berceuse` (first use) |

The cover (`episode/cover.py`) says "the aigs pod · episode 37": one globe, half with none of the blocks (softened by us), half finished. Sound motifs
(`CUES`): `paint` (a chord that fills in from low notes to high) and `bare` (only its three low notes: the empty corridor).

## Build and review (Dec 18, 2026)

- 103 lines, 0 flagged, mix WER 0.001, -16.2 LUFS; 169 words a minute while speaking.
- One cold read (Gemini 4 Neon) and one fact check (GPT-6.2 Sol) in [../reviews/](../reviews/), one revision. Main fixes: one yardstick in the empty
  corridor instead of error shares plus match scores; rooms carry news across the globe, said early; fewer specs for the other two models.
- GPT-6.3 Astra heard three 110 s excerpts: "ship" twice; "fix" once for a 1.7 s gap that is a planned segment break without music. It
  hears a uniform, synthetic cadence. "Beylich" comes out as "BYE-lick": a person should check it. Nobody has listened to the whole episode.

## Published

- archive.org, Dec 18, 2026: https://archive.org/details/decoding-pod (26,204,312 bytes, checksum matches the build). The feed entry (episode 37) is queued
  for Dec 19, 13:30 UTC on the site repo's `release/2026-12-19T1330Z-ep037` branch, which builds on episode 36's.
