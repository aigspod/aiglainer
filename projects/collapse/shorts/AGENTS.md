# collapse/shorts

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first. Nine 9:16 shorts (five for `stove`, four for `clinic`), one idea each, hook in the first line,
headline and upload title at most 6 words, each ending on a pointer to the full video. Native vertical scenes in
`collapseshorts.py` (self-contained: engine helpers only, no SOURCES) and, for `clinic`, `clinicshorts.py` (needs `SOURCES` = both videos). Every charted number comes from the topic's
`data/paper_figs.json`; the planet, room and cards are illustrations and say so. Percentages are for the one-snapshot
(1-state) model unless the short says two snapshots. At upload, replace `LONG_VIDEO_URL` and `N-minute` in the
description's first line and set the Related video. Upload `out/narrated/captions_yt.srt` (from `captions_yt.py`: cues
under 0.8 s merged), not `captions.srt`.

| name | headline (= upload title) | the one idea | voice, score | facts |
|---|---|---|---|---|
| `swap` | New ocean. The AI didn't *notice* | The ocean is swapped mid-run; the true air plunges, the AI follows the old path for ~50 steps | `michael-onyx` 0.94 + PACE, `mysterium` | Fig. 9 (mean of 492 swaps) |
| `worse` | Better forecaster, worse *experimenter* | A second snapshot: squared error 5.5× lower (typical error more than halved, our arithmetic), response 34 → 11.5 % | `bella-nicole-heart` 1.0, `encore` | Table S5, Figs. 5, 7 |
| `stove` | Right forecast, wrong *answer* | Our analogy for Route 2: a roaring stove and only 18° hint at an unseen open window; good forecast, wrong "what if" | `michael-onyx` 0.94 + PACE, `analog` | Sec. 3.4.2, Fig. 7 |
| `cancel` | The AI canceled its own *physics* | A helper adds the exact push; with the ocean still in view the AI cancels it to 43.9 %; hide the ocean, 100.1 % | `bella-nicole-heart` 1.0, `daylight` | Fig. 17 |
| `dice` | Why they scrambled the *ocean* | Shuffle the ocean's history and re-run the air's equations: 34 → 96.6 %; kept one notch higher it overshoots, 151 %, cause open | `michael-onyx` 0.94 + PACE, `silencia` | Figs. 17, S6, Sec. 4.1 |
| `pill` | The pill that looked *useless* | Our clinic: charts say +3 a pill, the truth is +10; the AI's ocean answer is a third of the right one | `bella-nicole-heart` 1.0, `encore` | our clinic, Table 1 |
| `dials` | Warm the ocean, land gets *colder*? | Trained where ocean temperature and CO2 rose together; random CO2 runs fixed it | `bella-nicole-heart` 1.0, `analog` | Clark et al. 2026 |
| `moredata` | 17× more data. Still *wrong* | 34 → 37 %; more charts make you surer of a wrong line | `bella-nicole-heart` 1.0, `daylight` | Table 1, our clinic |
| `hide` | Hide the details, lose the *answer* | Average the air in pairs, fours, eights: ~100 → ~80 → 34 → ~20 % | `bella-nicole-heart` 1.0, `mysterium` | Fig. 14 |

Suggested release order, strongest hook first: swap, cancel, worse, stove, dice (about a day apart).

## Wording (from the fact-checks)

- `worse`: 5.5× is mean *squared* error. Aloud: "typical forecast error drops by more than half".
- `stove`: the hot stove is a *clue* at a given thermometer reading. Don't say people open the window because it's hot.
- `dice`: the hidden air still exists; it just no longer tells you the ocean's next state.

Nobody has listened to them yet.

## Published (The AIGS Pod)

Each with its description (first line links the long video), Related video `stove` (the last four: `clinic`), and `captions_yt.srt` ("English by you"). The first went out with the long
video; the rest are scheduled at noon US Eastern, a day apart.

| short | link | public |
|---|---|---|
| `swap` | https://youtube.com/shorts/MnXd9Zh3qnU | Dec 3, 2026 |
| `cancel` | https://youtube.com/shorts/vbRrDMeEjSE | Dec 4, 2026, 12:00 PM (scheduled) |
| `worse` | https://youtube.com/shorts/tkEi4Et6Kbw | Dec 5, 2026, 12:00 PM (scheduled) |
| `stove` | https://youtube.com/shorts/AMm-f2aSN2U | Dec 6, 2026, 12:00 PM (scheduled) |
| `dice` | https://youtube.com/shorts/T_lILfd8_iQ | Dec 7, 2026, 12:00 PM (scheduled) |
| `pill` | https://youtube.com/shorts/dR5SSSIUmnI | Dec 8, 2026, 12:00 PM (scheduled) |
| `dials` | https://youtube.com/shorts/rKZTPZNLJGc | Dec 9, 2026, 12:00 PM (scheduled) |
| `moredata` | https://youtube.com/shorts/5T_9uGkt8kU | Dec 10, 2026, 12:00 PM (scheduled) |
| `hide` | https://youtube.com/shorts/tpZP1t4Ogwc | Dec 11, 2026, 12:00 PM (scheduled) |
