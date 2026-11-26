# audit/videos

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (numbers, our checks, accuracy notes, wording rules). Both
videos follow the epiplexity video's journey structure (the channel's best retention, Nov 2026); no detective angle.

| name | what | length | voice, score |
|---|---|---|---|
| `journey` | Dials Inside a Weather Machine: the paper end to end in 21 scenes. Patricia's three numbers (872 / 988 / 1,002) → GraphCast and its mesh (computed) → a sparse rewrite → what a label is worth (rotation null; represent / influence / explain) → rotate the weather → the mesh shows through (Fig. 5 crops) → set to zero (19 %, only one of six) → our guess → storms that stop short → the dial (Eq. 1, the fixed disk) → removal (Fig. 2a redrawn) and the 2 % controls → dose-response (Table 1) → leave one out (Table 3, our picks table) → Fig. 4 (Ida, Goni after the window) → a blurry answer key (Fig. 3 crop, second storm) → three stories → can we predict the dose? (our Fig. 2a scatter, Table 2) → what an audit would need → questions → takeaway | 9:40 | `bella-nicole-heart`, `SPEED = 1.0`, no PACE; `mysterium` |
| `mesh` | The Mesh Shows Through: question one only. Six features that stay put → GraphCast's multimesh (computed: points per split, links per point by level) → machinery that isn't weather → the SAE and labels → the rotation test (s_f) → footprints (Figs. 5, 6) → switched off (Fig. 1, 5, 6; 1.50 vs 1.98 m; 2585's temperature bars) → zero is not neutral → our guess: bookkeeping → non-meteorological → what would settle it (our suggestions) → questions | 7:36 | `michael-onyx`, `SPEED = 0.94`, PACE; `analog` |

Kits: `journey/auditkit.py` (globe and icosahedral mesh, charts, crops, cards, OURS / ILLUS tags; the shorts import it
via `SOURCES = ['audit/videos/journey']`) and `mesh/meshkit.py` (the mesh video's own; independent). A change to a kit
changes every piece that imports it. Music: `duck_db` 9, `duck_ramp` 1.2, last scene hold ≥ 2.4 s.

Both scripts were written after an independent fact-check of the episode; its corrections were applied to both
(leave-one-out explanation, Fig. 3 "about halfway / most of the way", 872 "on record", the bias-correction hedge, 51 % as
the typical storm's drop, two lattices, the disk where the storm was when the forecast began, "these seven storms",
the simpler Haiyan reading of the dose hint). On screen, the journey chip on Table 3 reads "typical error: worse".

## Caveats

- `meshkit.F5_MAP` crop fractions for Fig. 5 were set by eye and confirmed only in previews.
- Journey: a few coarse mesh edges in `OurGuess` are drawn slightly past the globe's limb (minor).
- Nobody has listened to either video's mix by ear yet (the owner watched `mesh` and liked it).

## Published

- `mesh`: https://youtu.be/vuAA3ydb85s ("The Mesh Shows Through: hidden scaffolding inside an AI weather model"),
  Nov 26, 2026, The AIGS Pod, public; description, thumbnail, captions.srt as English subtitles ("English by you"); not
  for kids, paid promotion No, altered content No.
- `journey`: https://youtu.be/WRcH17em5rI ("Dials Inside a Weather Machine: auditing GraphCast's learned dynamics"),
  Nov 26, 2026, same settings (published with "Publish anyway" during YouTube's check, as the owner prefers).
