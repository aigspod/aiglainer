# audit/shorts

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first. Five 9:16 shorts, one idea each, hook in the first line,
~90-120 words, headline and upload title 5-6 words, end on a question or a pointer to the full video. Native vertical scenes in
`auditshorts.py`, built on the journey video's kit (`SOURCES = ['audit/videos/journey']`, `from auditkit import *`). Each short links its
long video at upload (Related video + first description line).

| name | headline (= upload title) | the one idea | length, words | voice, score | links | facts |
|---|---|---|---|---|---|---|
| `mesh` | The mesh *shows through* | Spin the weather: six features stay on the mesh (illustration); their footprints (Fig. 5 crops) look like triangles, dots, a lattice (our reading); zeroed, the lattice adds 1.5 m (19 %), its denser twin −0.09 m; zero isn't neutral | 58.8 s, 118 | `michael-onyx` 0.94 + PACE, `analog` | mesh video vuAA3ydb85s | §3.1, Figs. 1, 5, 6, App. C |
| `hindsight` | A 51% fix, *in hindsight* | Table 1 convection curves, best settings circled (−51 %, picked after the fact); leave-one-out (Table 3): 7.43 vs 6.40, helps five a little, makes two much worse (+164 %, +317 %, our arithmetic) | 59.8 s, 128 | `bella-nicole-heart` 1.0, `mysterium` | journey WRcH17em5rI | Table 1, Table 3, §5 |
| `blurry` | The answer key is *blurry* | Patricia on one scale: 872 on record (NHC best track), ≈ 988 ERA5, ≈ 1,002 GraphCast (our reading of Fig. 4); the dials work on ~14, the key misses by ~116 | 57.3 s, 113 | `michael-onyx` 0.94 + PACE, `silencia` | journey | NHC TCR, Fig. 4, §5 |
| `whisper` | Multiply a whisper, *get a whisper* | Fig. 2a: removing convection's excess takes away a median 2.5 hPa, controls typically < 0.1; but controls fire at ~2 % in the storm and the dial multiplies the excess (bar heights: illustration) | 52.3 s, 113 | `bella-nicole-heart` 1.0, `encore` | journey | §3.2, Eq. 1, App. B, Fig. 2a |
| `dose` | Can a storm *tell the dose*? | Our reading: Fig. 2a removal vs best convection setting (Table 1): Haishen and Haiyan most removed, lowest best setting, they overshoot; simpler reading (Haiyan already nearly right); a hint, the paper's own §6 question | 52.0 s, 117 | `michael-onyx` 0.94 + PACE, `daylight` | journey | Fig. 2a, Table 1, §6 |

Built Nov 26, 2026: every short 0 flagged; mix WER 0.000-0.017. Lengths run 52-60 s (a little over the 35-50 s aim,
under YouTube's 60 s). Frames and `safe_*.png` checked: nothing important in the red. Each description's first line
links its long video (mesh https://youtu.be/vuAA3ydb85s; the rest https://youtu.be/WRcH17em5rI); at upload also set
Related video. Nobody has listened to them yet.

## What Whisper mishears here

"wrecks two" → "Rex too" (now "makes two of them much worse"); "two and a half" in a short line fails against
"2.5" (write 2.5). Storm names use the episode's respellings (`Hy-shen`, `Hy-yahn`).

## Published (Nov 26, 2026, The AIGS Pod, public)

youtube.com/shorts/<id>: `mesh` pSlwLXZXeoI (Related video: The Mesh Shows Through), `hindsight` FkTVGf6sgKQ,
`blurry` iO9sbrN8ldc, `whisper` AiM8evXiIlE, `dose` QpsGPcogQ4I (Related video: Dials Inside a Weather Machine). Each
has its description (first line "▶ The full story" links the long video), captions.srt as English subtitles, not for
kids, paid promotion No, altered content No. The owner asked to upload them straight and watch on YouTube.
