# inference/videos

Read [../AGENTS.md](../AGENTS.md) first (fact sheet, accuracy notes, wording rules). Build with `make P=inference/videos/<name>`.

| name | title | angle | voice, score | look | length |
|---|---|---|---|---|---|
| `finch` | The Bird That Sang Again | A songbird fools its scientists; an AI can fool its own; say the job first; two tests in mice | `bella-nicole-heart`, `silencia` | dark teal, a drawn zebra finch and a scrolling ribbon of song (`finchkit.py`) | 4:11 |
| `note` | The Note Nobody Read | Two facts, equally easy to find in one AI; rub each out and only one matters; a useless note kept anyway | `michael-onyx`, `encore` | light paper, wobbly ink doodles: a clerk, pinned notes, a rubber (`inkkit.py`) | ~4:40 |
| `choir` | The Choir With No Soloist | The one who stands out may not matter; sometimes a few do; a part stops and the steps go on | `bella-nicole-heart`, `mysterium` | night navy, robed singers who light up as they sing (`choirkit.py`) | ~4:25 |

Everything on screen is illustration and tagged so, except the bars in `note` (`TwoNotes`, `Erase`, `Tense`), which are measured numbers from the cited
tables; the paper itself has no data. Scenes in `note` and `choir` read their beat times from `narration.py`. The ribbon carries its own history: a note is drawn as it was sung, so damage
travels to the right.

Built in a cloud container (4 CPUs, no GPU; PyTorch Kokoro, faster-whisper), not on a Mac: rebuild on the Mac before publishing, or decide the cloud build is good enough.

Checks: cold read (Claude Sonnet) and fact-check against the paper (Claude Opus), both applied; Opus also reviewed frames of the first render
(its notes are fixed). Final mix: 30 lines, 0 flagged, mix WER 0.000. Not reviewed by GPT or Gemini. Nobody has listened yet.

Times in the cloud: voice and Whisper check 4.5 min, render 13 min, mix and finish 2.5 min, verify and frames 3 min.
