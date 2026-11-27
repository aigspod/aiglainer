# epiguide/videos

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (numbers, our checks, the reviews checked, wording rules;
never name the owner's group or projects). Both videos follow the journey structure (the channel's best retention).
Descriptions link the earlier epiplexity pieces (owner's request): https://youtu.be/JCLiEXVWQ7g,
https://archive.org/details/epiplexity-pod and arXiv:2601.03220.

| name | what | length | voice, score |
|---|---|---|---|
| `journey` | What Should a Model Read Next?: the paper end to end in 18 scenes. The lazy option (uncopyrighted Pile, PileCC 41 %; Fig. 3 bar labels redrawn) → the area above the floor (illustration of Fig. 1a) → the bet, the catch, stand-ins used twice → five shelves (Fig. 2 left redrawn, then Fig. 7's points: r ≈ 0.91 vs 0.88, our check; web text vs the exam, our reading) → the librarian (Eq. 3; links grid and scores are illustrations) → one more page, a sliver everywhere (App. C, our reading; ADO vs EpiSelect with no links, our arithmetic) → when one shelf is enough (Sec. 3.3, illustration) → Common Pile (Table 1 with seed whiskers) → reading half a point (per-task differences, BBQ, guessing levels; released code ~2/3 natural; Fig. 2 middle redrawn) → the map (Fig. 4 crop beside three of our seeded starting draws; counts 27/4/13 vs 90 % ranges) → writer and student (our zero-gradient point; Fig. 9 left redrawn) → two cheats (Table 2 on a log perplexity line) → the scrapbook (Eq. 6; cramming vs learning, our reading; Table 2 rows; writer ≈ GPT-2, our arithmetic) → what the student gained (Table 3 with CoLA's share; Table 2, Fig. 2 right, Fig. 10, Fig. 6) → what lands / what's open → questions → takeaway | 10:49 | `bella-nicole-heart`, `SPEED = 0.96`, PACE; `mysterium` |
| `writer` | Reward the Lesson, Not the Cram: the paper's second half (EpiGen) plus our toy run. Can a model write its own textbook? → two ends and the middle (illustration; the reward is a stand-in, Sec. 5) → writer and student, both GPT-2; REINFORCE in plain words → reading your own writing (our point: expected gradient zero; Fig. 9 left redrawn) → three rewards → our toy (12-letter Markov language, bigram models) → cheat one: loops (Table 2; toy "keeee…") → cheat two: gamed (Table 2 noise; toy loops "ifcifc…") → the scrapbook (Eq. 6; cramming vs learning, our reading) → scoreboard (Table 2; App. I; toy buffer arm) → taught, or kept still? (ours: ln 58.2 − 4.05 ≈ 0.01 nats/token; lr 1e-6; toy at the same writer lr) → did the student learn? (Table 3; CoLA split, our arithmetic) → real text (Table 2; Fig. 10 centre redrawn) → from nothing (Fig. 6) → what would settle it (ours) → questions | 10:10 | `michael-onyx`, `SPEED = 0.94`, PACE; `analog` |

Kits: `journey/guidekit.py` (the topic kit: Tables 1-3 typed, `figcard` crops of `data/figs/`, `loss_area` (the
epiplexity picture, illustration), `start_grid(seed)` (one Dir(10, 1, …) starting draw binned like Fig. 4, our check),
`draw_grid`, `shelf`, `vbar`, `tag`/`src`/`hdr`/`stamp`/`card`, Title/End cards; the shorts can use it with
`SOURCES = ['epiguide/videos/journey']`) and `writer/writerkit.py` (robots and pages are illustrations; `tag`, `src`, `letters` paints repeated 4-grams
amber; `loss_sketch`, `bars`, Title/End cards; `tdata()` reads the topic's `data/`). The writer video imports nothing
from `journey`.

## writer: caveats

- Our toy (`lab/writer_lab.py`, `data/ours_writer.json`) differs from the paper: bigram writer and student, a
  normalized advantage, 12 letters, 3 seeds × 3,000 rounds. Its one-batch arm found loops, not noise; the video says so.
- The "reading your own writing" point is ours (standard maths), labelled on screen; the frozen writer's student still
  gains on GLUE, and the video returns to that ("hold that thought").
- "Taught, or kept still?" is our reading (from Fable's review, checked): ln 58.2 = 4.06 vs entropy 4.05.
- Longer than planned (10:10 vs ~8 min), because of the added "kept still" scene and the corrections.
- Nobody has listened to it yet.

## writer: what Whisper mishears

"NeurIPS" → "NUR-IPS" and "Potapczynski" (names stay on screen only); "six thousand" vs "6,000" fails a short line
(write digits); "the easy-text one" → "won"; "More seeds" → "More seed".

## writer: build

Nov 27, 2026: `writer/out/narrated/reward_the_lesson_not_the_cram.mp4`, 609.6 s, 70 lines, 0 flagged, mix WER 0.004
over 1,358 words, −14.0 LUFS.

## journey: caveats

- Fig. 3 is redrawn from its printed bar labels (two decimals), Fig. 2 and Fig. 7 from their vector points
  (`data/fig2.json`, `data/fig7.json`), Fig. 9 from its vector curves. Fig. 4 is a crop.
- The three starting grids in `Map` use seeds 3, 11, 29 of our own generator (not the repo's PRNGKey(21)); they show
  22-24 strong diagonal cells, below Fig. 4's 27, which the narration says ("stronger than most guesses").
- The "share of the web shelf" scatter in `PileProblem` is an illustration of Sec. 3.3's sentence, not data.
- The released-code numbers (~2/3 natural tokens) are our arithmetic on github.com/eysu35/EpiSelect, said aloud as
  "in the released code, which may differ from the paper's runs".
- ADO is never said aloud (Kokoro + Whisper: "a DO", "a D-O"); narration says "the leading / older selector" while the
  screen says ADO.
- Nobody has listened to it yet. 10:49 is longer than the ~10 min target (the coordinator's corrections added lines).

## journey: what Whisper mishears

"ADO", even respelled 'A D O' ("a DO", "a D-O", "a D.O."): don't say it. "extra weighting terms" → "waiting":
say "extra correction terms".

## journey: build

Nov 27, 2026: `journey/out/narrated/what_should_a_model_read_next.mp4`, 648.6 s, 57 lines, 0 flagged, mix WER 0.008
over 1,523 words, worst late start 0.45 s, −14.0 LUFS, true peak −1.7 dBTP.

## Published (Nov 27, 2026, The AIGS Pod, public)

- `journey`: https://youtu.be/-4snOR8DvkE ("What Should a Model Read Next? Epiplexity-guided data selection and generation")
- `writer`: https://youtu.be/LsOSjQnKNm0 ("Reward the Lesson, Not the Cram: can an AI write its own textbook?")

Both with their description (links to the epiplexity video, ep 29 audio and arXiv:2601.03220), thumbnail,
captions.srt as English subtitles ("English by you"); not for kids, paid promotion No, altered content No; published
with "Publish anyway" during YouTube's check.
