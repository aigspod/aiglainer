# mundo/videos

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (fact sheet, accuracy notes, wording rules). Three ~5-minute videos on
arXiv:2611.30868, each with two shorts in `../shorts/`. Build with `make P=mundo/videos/<name>`. Shared graphics: `mundokit.py` (tilted Europe
with falling rain, stacks of hours, tanks of water, threads), from values recovered by `../extract_paper.py`; a change there changes every piece.

| name | title | angle | voice, score | look |
|---|---|---|---|---|
| `day` | This AI Imagines the Missing Hours | From one flat map to many possible days, and the rule that brings each one back | `bella-nicole-heart`, `nuit` | navy Europe, rain, stacked hours |
| `halves` | Watch This AI Split a Day | One tank of water cut again and again; what the cuts cost | `michael-onyx`, `dawn` | teal and copper water |
| `average` | The Average Day That Never Happened | Why the safest guess is too calm, and what many answers buy | `bella-nicole-heart`, `velours` | dusk violet threads |

On screen, every frame says whether it is redrawn from the paper or our illustration. Motion between the paper's shown hours is our blend.

**Checks (Dec 20, 2026).** `day` 4:36, `halves` 4:41, `average` 4:22. 0 lines flagged; mix WER 0.000, 0.002, 0.008 (Whisper hears "a rival" as "Arrival"). GPT-6.3 Astra
(medium, with the paper's full text) listened to all three: no must or should fixes left. No person has listened.

## Published

Uploaded to The AIGS Pod on Dec 20, 2026, private until the scheduled time (Eastern), with our captions and thumbnails.

| Video | Link | Goes public |
|---|---|---|
| `day` | https://youtu.be/AE3mRY1uEWs | Dec 21 10:00 |
| `halves` | https://youtu.be/YTZDh6ZJcg0 | Dec 23 14:00 |
| `average` | https://youtu.be/llxzyV-kUbc | Dec 26 14:00 |
