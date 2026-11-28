# epiguide/pods

An aigs pod extra and the sequel to episode 29: read [../AGENTS.md](../AGENTS.md) first (numbers, our checks 1-17,
the three reviews checked, wording rules).

| name | what | length | voice, score |
|---|---|---|---|
| `episode` | What Should a Model Read Next?: one host; the lazy option (one shelf matches the selector) → the area above the floor (recap of ep 29) → five shelves (r = 0.88 on five points; web text looks like the exam; Fig. 2 vs Fig. 7) → the librarian (forecasts, the fitted grid, "learning speed × pages read") → a fairer library (Pile → Common Pile; Table 1) → reading half a point (BBQ, guessing levels, the released code's 2/3 natural mix, Fig. 2 middle) → a map that looks like its first guess (Fig. 4 vs our prior draws) → the writer (zero expected gradient; two cheats) → lessons that stick (the scrapbook; or it just holds the writer still) → what the student gained (CoLA, every student gains, Fig. 10, Fig. 6) → wrap and questions → back to the lazy option | 17:46 | `bella-nicole-heart`, `SPEED = 0.96`, `PACE` without `sentence`; `encore` (ep 29's score), no bed, `duck_db = 9` |

Like the other extras, `project.py` sets `SHOW` and `ARTIST` (mahf708). The cover (`episode/cover.py`: a falling loss
curve with the area above its floor shaded, over a shelf of thirty spines with one lit; an illustration) says "the
aigs pod · episode 32". Closing questions are "to think about" (`'H?'`); no chimes. The show notes link episode 29
(audio and video) and the earlier paper, at the owner's request.

## Choices

- Story spine: the lazy option (Fig. 3) as the cold open and the closing image ("what made those pages worth
  reading?"); the recap re-plants ep 29's one picture (area above the floor); two acts (librarian, writer), each with a
  turn (the map looks like its starting guess; a model can't learn its own writing, yet every student gains).
- Our arithmetic and readings are said aloud as ours; code facts as "in the released code, which may differ from what
  produced the table". Credit: the Pile critique, the buffer, the authors' own hedges.
- Off air, in the show notes: equations, our prior simulation's ranges, the code's blend schedule, Table 3 shares.

## What Whisper mishears here

"ADO" (said as a word or spelled "A D O") comes back "a DO" / "a due" / "Adoo": the script names it once as
"Adaptive Data Optimization" and then says "the older selector". "pretrained" was heard "portrayed" once ("what a
pretrained model already holds"): rephrased. "EpiSelect" passes in long lines (heard "Epi Select", not counted as
an error); `GPT-2` is in `SAY` as "G P T two". "weighting" → "waiting": avoided.

## Build

Built Nov 27, 2026: `episode/out/podcast/Epiguide_pod.mp3`, 17:46, 90 lines, 0 flagged, mix WER 0.006 over 2,730
words (about 154 words a minute overall, 165 while speaking; 92 % speech), −16.2 LUFS, true peak −5.0 dBTP. An
independent fact-check before the final build found five errors (the zero-gradient point stated as "teaches
nothing", the lazy option compared with EpiSelect, "behaved" for "scored", "two changes" vs ADO, Fig. 10's 25 %) and
seventeen risky simplifications; all fixed, carried into the topic notes and forwarded to both video forks. Nobody
has listened to it yet.

## Owner's feedback (Nov 27, 2026)

"The context was lacking... we not assume they follow or understand" (same as for the `journey` video). Two outside
reviews of this transcript (Gemini 4 Neon high, GPT-6.2 Sol high) are in [../reviews/](../reviews/); what we changed
is in [docs/CONTEXT.md](../../../docs/CONTEXT.md). In short: the twist came before the stakes ("good text is running
out" only at 1:29), "this one's a sequel" in line two, next-word prediction never explained, the area, the sliver and
the grid described by shape for a listener who can't see them, and minutes 4-10 read as a peer review (about fifteen
caveats, lists of decimals), with jargon returning in the last third (fine-tuning, zero-shot, random weights,
perplexity). What held up: the scrapbook, "cramming vs learning", "rich, or does it just look like the exam?", and
the closing return to the lazy option.

## Published

Nov 27, 2026: archive.org item `epiguide-pod` (uploaded from the aigroup account; `Epiguide_pod.mp3`, 25,609,820
bytes, verified 200 / audio/mpeg on the storage server); feed episode 32, "What should a model read next?", with art
`images/ep032.png` / `images/thumbs/ep032.jpg`, kept off /mull/ via `NOT_ON_DESK` (`ep32` and the arXiv link). The
feed description links episode 29 (audio and video), at the owner's request.
