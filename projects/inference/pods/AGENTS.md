# inference/pods

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (facts, accuracy notes, wording rules).

| name | what | voice, score |
|---|---|---|
| `episode` | The House With No Labels: an evening with a wall of unlabelled switches, a bird that sang again, and five questions to ask of "we found the part that does this" | `bella-nicole-heart`, 0.96; `velours` |

The cover (`episode/cover.py`) says "the aigs pod · episode 39" (the feed was at 38 when it was queued on Dec 24, 2026). It
borrows its drawing helpers from `videos/choir/choirkit.py`. Sound motifs (`CUES`): `off` and `on`, a light switch with a hum that stops or starts.

The owner chose the Kokoro blend (`bella-nicole-heart`) for this set and as the plan for future ones (Dec 24, 2026), episodes included. `bella-vox` also runs
on an NVIDIA GPU through the PyTorch path in `aiglainer/backend.py` (tried on `finch`: all 30 lines passed the Whisper check first time).

Built on a GPU node on Dec 24, 2026: 19:56. GPT (codex) heard the whole episode in the build before this one, and 8:45-9:45 of this one, where the only
script change was made. No person has listened to it.

## Published

`episode`: "What can you learn from a light switch with no label?" (19:56), episode 39. Audio: https://archive.org/details/inference-pod. Queued for the feed for
Dec 29, 2026, 8:30 Eastern (a timed release, site branch `release/2026-12-29T1330Z-ep039`).
