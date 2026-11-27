# epiguide/videos

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (numbers, our checks, the reviews checked, wording rules;
never name the owner's group or projects). Both videos follow the journey structure (the channel's best retention).
Descriptions link the earlier epiplexity pieces (owner's request): https://youtu.be/JCLiEXVWQ7g,
https://archive.org/details/epiplexity-pod and arXiv:2601.03220.

| name | what | length | voice, score |
|---|---|---|---|
| `journey` | What Should a Model Read Next?: the paper end to end in 18 scenes. The lazy option (uncopyrighted Pile, PileCC 41 %; Fig. 3 bar labels redrawn) → the area above the floor (illustration of Fig. 1a) → the bet, the catch, stand-ins used twice → five shelves (Fig. 2 left redrawn, then Fig. 7's points: r ≈ 0.91 vs 0.88, our check; web text vs the exam, our reading) → the librarian (Eq. 3; links grid and scores are illustrations) → one more page, a sliver everywhere (App. C, our reading; ADO vs EpiSelect with no links, our arithmetic) → when one shelf is enough (Sec. 3.3, illustration) → Common Pile (Table 1 with seed whiskers) → reading half a point (per-task differences, BBQ, guessing levels; released code ~2/3 natural; Fig. 2 middle redrawn) → the map (Fig. 4 crop beside three of our seeded starting draws; counts 27/4/13 vs 90 % ranges) → writer and student (our zero-gradient point; Fig. 9 left redrawn) → two cheats (Table 2 on a log perplexity line) → the scrapbook (Eq. 6; cramming vs learning, our reading; Table 2 rows; writer ≈ GPT-2, our arithmetic) → what the student gained (Table 3 with CoLA's share; Table 2, Fig. 2 right, Fig. 10, Fig. 6) → what lands / what's open → questions → takeaway | 10:49 | `bella-nicole-heart`, `SPEED = 0.96`, PACE; `mysterium` |

Kits: `journey/guidekit.py` (the topic kit: Tables 1-3 typed, `figcard` crops of `data/figs/`, `loss_area` (the
epiplexity picture, illustration), `start_grid(seed)` (one Dir(10, 1, …) starting draw binned like Fig. 4, our check),
`draw_grid`, `shelf`, `vbar`, `tag`/`src`/`hdr`/`stamp`/`card`, Title/End cards; the shorts can use it with
`SOURCES = ['epiguide/videos/journey']`).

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
