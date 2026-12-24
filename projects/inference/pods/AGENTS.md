# inference/pods

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (facts, accuracy notes, wording rules).

| name | what | voice, score |
|---|---|---|
| `episode` | The House With No Labels: an evening with a wall of unlabelled switches, a bird that sang again, and five questions to ask of "we found the part that does this" | `bella-nicole-heart`, 0.96; `velours` |

The cover (`episode/cover.py`) says "the aigs pod · episode 39" (38 was the latest on the feed on Dec 24, 2026; check again before release). It
borrows its drawing helpers from `videos/choir/choirkit.py`. Sound motifs (`CUES`): `off` and `on`, a light switch with a hum that stops or starts.

The usual episode voice, `bella-vox`, runs on a Mac or (being tried) an NVIDIA GPU; the first build used `bella-nicole-heart`.
