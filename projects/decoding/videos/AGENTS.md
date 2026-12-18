# decoding/videos

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (fact sheet, accuracy notes, wording rules). Three ~5-minute videos on
arXiv:2610.24110, each with two shorts in `../shorts/`. Build with `make P=decoding/videos/<name>`. Shared graphics: `decokit.py` (lit
globes, glass panes, close-ups, from real map values recovered by `../extract_paper.py`); a change there changes every piece.

| name | title | angle | voice, score | look | length |
|---|---|---|---|---|---|
| `build` | Watch This AI Build a Forecast | Journey down GraphCast's sixteen stages: numbers nobody can read, a translator per stage, the forecast filling in, big shapes then detail | `bella-nicole-heart`, `cascade` | midnight blue, globe and glass panes | 4:47 |
| `skip` | They Skipped This AI's Whole Middle | Puzzle and explanation: lift out all sixteen stages and a forecast still comes out; a lone observer with two photos; what's left in the glass | `michael-onyx`, `dawn` | dusk plum, cut-away glass machine | 5:09 |
| `three` | Three AIs, One Way to Forecast | Net, funnel, small one: big shapes first, pressure before moisture, the wind rule; habit or reason? | `bella-nicole-heart`, `velours` | deep green triptych, wind particles | 4:37 |

Simplified on purpose: "air pressure, high up" stands for 500 hPa height, and "error" is squared error (both explained in the descriptions).
Anything between the paper's first and last maps is our blend, and says so on screen; `skip`'s no-middle map is brightened a little in the waves scene (on screen too).

Checks: scripts had a cold read (Gemini) and a fact-check (GPT-6.2 Sol), in `../reviews/`; 100 s of each mix had an AI listen (ship; it would lower
the whooshes 2-3 dB). Frames were looked at, not the full videos in motion. Nobody has listened yet.

## Published

Uploaded to The AIGS Pod on Dec 18, 2026, private until the scheduled time (Eastern), with our captions and thumbnails.

| Video | Link | Goes public |
|---|---|---|
| `build` | https://youtu.be/UVnikxpqOx8 | Dec 19 14:00 |
| `skip` | https://youtu.be/BbC2xBveKFk | Dec 22 14:00 |
| `three` | https://youtu.be/4HOM_l6RXVo | Dec 25 14:00 |
