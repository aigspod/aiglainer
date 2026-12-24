# inference/pods

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (facts, accuracy notes, wording rules).

| name | what | voice, score |
|---|---|---|
| `episode` | The House With No Labels: an evening with a wall of unlabelled switches, a bird that sang again, and five questions to ask of "we found the part that does this" | `bella-vox`, `SPEED = 0.88`; `velours` |

The cover (`episode/cover.py`) says "the aigs pod · episode 39" (38 was the latest on the feed on Dec 24, 2026; check again before release). It
borrows its drawing helpers from `videos/choir/choirkit.py`. Sound motifs (`CUES`): `off` and `on`, a light switch with a hum that stops or starts.

`bella-vox` (VoxCPM2) ran here on an NVIDIA GPU, on Perlmutter, through the PyTorch path in `aiglainer/backend.py`; elsewhere it needs a Mac.
