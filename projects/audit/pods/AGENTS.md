# audit/pods

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (numbers, our checks, the three reviews checked, wording rules).

| name | what | length | voice, score |
|---|---|---|---|
| `episode` | Dials Inside a Weather Machine: one host; Patricia's three numbers (872 / 988 / 1,002) → inside GraphCast → names are associations → the mesh shows through → storms that stop short → the dial → turning it up, and the fair score → a blurry answer key → what an audit would need → back to the three numbers | 19:36 | `bella-nicole-heart`, `SPEED = 0.96`, `PACE` without `sentence`; `silencia`, no bed, `duck_db = 9` |
| `ab28`, `abmix`, `ab29` | A/B of the cold open + welcome at three pacings (episode 28 layout / the mix / episode 29's paced layout); they `exec` the episode script and keep its first two segments. Not for publishing; not committed | ~2 min each | as above |

Like the other extras, `project.py` sets `SHOW` and `ARTIST` (mahf708). The cover (`episode/cover.py`, a computed
icosahedral-mesh globe with lit coarse faces and the 12 original vertices, an illustration, plus a dial) says "the aigs
pod · episode 31". Closing questions are "to think about" (`'H?'`); no chimes.

## Pacing (Nov 26, 2026)

After listeners found episode 30's pauses robotic, and the owner judged episode 29 "not too bad" and 30 "obviously off
sync", this episode uses a mix of 28 and 29: `PACE = dict(same=0.5, turn=0.3, segment=1.3, question=0.35, rest=0.9)`
with no `sentence` key, so Kokoro voices each line whole and its intonation flows (episode 30 split every sentence and
put a fixed 0.45 s after each). Rests (`('~', 'rest')`) only at real turns, 6 in the episode. The owner picks by ear
from the `ab*` clips; if they prefer another, change the three settings and rebuild (lines that don't change stay
cached only if `SPEED` stays the same).

## Choices

- Story spine and the returning image: Patricia's three numbers, the real storm (NHC 872 hPa), the record (ERA5 ≈ 988,
  our read of Fig. 4) and the forecast (≈ 1,002), so the "blurry answer key" turn lands with numbers the listener holds.
- Our arithmetic and readings are said aloud as ours: why leave-one-out fails for convection, the Fig. 2a dose hint,
  the second storm in Fig. 3, the mesh-hierarchy guess. The paper gets its credit (pre-registration, code, candour).
- Off air, in the show notes: feature numbers, Table/Fig. references, the 1.50 vs 1.98 m discrepancy, NHC's report.

## What Whisper mishears here

"weather" after "AI" ("an AI weather model" → "an AI with their model"): say "an AI forecaster". "ascent" → "a scent":
say "rising air". "Haishen" → "Haitian", "Haiyan" → "Hayin": respelled `Hy-shen`, `Hy-yahn` in `SAY`, and the list of
seven storms names only the four hurricanes. "ERA5" is heard "ERA 5" (fails short lines): say "the record". A short
sentence of bare numbers ("872, 988, 1,002.") fails on "1,002" vs "1002": keep numbers inside longer sentences.

## Build

Built Nov 26, 2026: `episode/out/podcast/Audit_pod.mp3`, 19:36, 104 lines, 0 flagged, mix WER 0.006 over 2,984 words
(about 152 words a minute overall, 162 while speaking; 92 % speech), −16.2 LUFS. An independent fact-check before the
final build found three errors (our leave-one-out explanation, "the storm's picture fades" in Fig. 3, the Patricia
gap heard as closed by the dials) and eleven risky simplifications; all fixed, and carried into the topic notes and
the videos. Nobody has listened to the full episode yet.

## Published

Nov 26, 2026 as feed episode 31, "Can you audit an AI weather model by turning its dials?" (archive.org item
`audit-pod`, uploaded from the aigroup account, verified 200 / audio/mpeg / 28,235,311 bytes; `aigspod.github.io`
commit 838f6c1 with art `images/ep031.png` and `images/thumbs/ep031.jpg`; kept off /mull/ via `NOT_ON_DESK`, checked
locally). The owner approved publishing ("it's an extra; cover is ok ... upload to archive.org and then feed.xml").
