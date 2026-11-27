# epiguide/shorts

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first. Five 9:16 shorts, one idea each, hook in the first line,
~90-120 words, headline and upload title 5-6 words, end on a pointer to the full video. Native vertical scenes in
`guideshorts.py` (self-contained: engine helpers only, no SOURCES; data from the topic's `data/`, the Fig. 4 crop from
`data/figs/`, so run `../extract_paper.py` on a fresh clone). Each short links its long video at upload (Related video
+ the description's first line, `LONG_VIDEO_URL` until then) and the ep 29 video (owner's request).

| name | headline (= upload title) | the one idea | length, words | voice, score | links | facts |
|---|---|---|---|---|---|---|
| `lazy` | Just read the *web pages* | The uncopyrighted Pile: web text is 41 % (other shelves' widths: illustration); trained on it alone, 0.43 vs ADO 0.42 (Fig. 3); a test one shelf can match can't rank selectors | 50.7 s, 108 | `michael-onyx` 0.94 + PACE, `analog` | journey | Sec. 3.3, Fig. 3 |
| `map` | Learned, or just the *first guess*? | Fig. 4 crop; three of our simulated starting grids (App. B's Dirichlet); 27 / 13 vs 20-27 / 10-21; "can't show what was learned" | 47.8 s, 109 | `bella-nicole-heart` 1.0, `mysterium` | journey | Fig. 4, App. B, check 1 |
| `ownwriting` | Can you learn your own *writing*? | Two identical GPT-2s; zero expected gradient (our point, standard maths); Fig. 9 curves (frozen flat, trained falls); yet the frozen writer's student gained on tests | 51.2 s, 106 | `michael-onyx` 0.94 + PACE, `encore` | writer | Sec. 4, Fig. 9, Table 3 |
| `cheats` | Two ways to cheat a *teacher* | Our toy run's text: easy-text reward → "keeee…", one-batch reward → crammable loops (unlike the paper's noise, said aloud), scrapbook → stays natural; then Table 2's repeats / perplexity | 54.2 s, 122 | `bella-nicole-heart` 1.0, `daylight` | writer | Table 2, check 17 |
| `cola` | Where did the gain *come from*? | Table 3 gains split CoLA vs the other six (our arithmetic): ~80 %; every student gains; "small next to the noise" (the paper) | 41.2 s, 91 | `michael-onyx` 0.94 + PACE, `silencia` | writer | Table 3, check 8 |

Built Nov 27, 2026: every short 0 flagged; mix WER 0.000-0.022. `safe_*.png` checked: nothing important in the red.
Nobody has listened to them yet.

## What Whisper mishears here

"lessons" → "lessens" (now "learning that sticks, not cramming"); "writer" → "rider" in a short list (now "taught by
the frozen model", "by looping text"). `GPT-2` is in `SAY` as "G P T two".

## Published (Nov 27, 2026, The AIGS Pod, public)

youtube.com/shorts/<id>: `lazy` hKTj0c5mR9A, `map` 6etzf55lIdI (Related video: What Should a Model Read Next?),
`ownwriting` 5KuRbku6IUs, `cheats` o4FTV8KGE8s, `cola` P9xw3SLr0ws (Related video: Reward the Lesson, Not the Cram).
Each description's first line links its long video; captions as English subtitles ("English by you").
**Caption gotcha:** YouTube's subtitle editor silently refuses to save a file with a cue under about half a second
(`map`'s "shelf.", 0.42 s, showed red and the row stayed "English by YouTube (automatic)"). The uploaded files merged
any cue under 0.8 s into the one before it (map 15 → 13 cues, ownwriting 13 → 12); `captions.srt` in `out/` is the
unmerged original. Shorts also open with YouTube's automatic transcript already in place: Edit → ⋮ → Upload file.
