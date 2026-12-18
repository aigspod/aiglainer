# mistic/pods

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (numbers, our reading, wording rules).

| name | what | length | voice, score |
|---|---|---|---|
| `episode` | The Five-Day El Niño: one host, two acts and a return. The push works (El Niño), the same approach fails (hurricanes), and the failure teaches us to ask who got the slips. One picture throughout: an orchestra seated like a map | 18:07 | `bella-vox`, `SPEED = 0.88`, `PACE` without `sentence`; `silencia` |

The cover (`episode/cover.py`) says "the aigs pod · episode 36". Sound motifs (`CUES`): `push` (a climbing note that others join) and `sink`
(a note that jumps, then settles lower: the painted map). v1 was reviewed by a cold reader (Gemini 4 Neon), a fact-check (GPT-6.2 Sol) and a
story read (Copilot), in [../reviews/](../reviews/); `script_v2.txt` is the revision.

## Build and lessons (Dec 17, 2026)

- `episode/out/podcast/Mistic_pod.mp3`, 18:07, 106 lines, 0 flagged, -16.2 LUFS, true peak -6.4 dBTP; 165 words a minute while speaking.
- VoxCPM2 rushes short punchy lines (the episode's key line ran at 203 words a minute). Splitting a line in two adds a pause but doesn't slow the words.
- The audio reviewer (GPT-6.3 Astra) was given three 130 s excerpts: it heard the first ("ship", with two slightly mechanical passages at 0:41
  and 1:25) and couldn't play the other two. Nobody has listened to the whole episode.
- "Philine Bommer" comes back from Whisper as "Felina Balmer" (accepted; a person should check it).

## Published

- archive.org, Dec 17, 2026: https://archive.org/details/mistic-pod (file: https://archive.org/download/mistic-pod/Mistic_pod.mp3,
  26,101,167 bytes, checksum matches the build). The feed entry (episode 36) is queued for Dec 18, 13:30 UTC
  on the site repo's `release/2026-12-18T1330Z-ep036` branch.
