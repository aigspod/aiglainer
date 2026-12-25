# owl/videos

Read [../AGENTS.md](../AGENTS.md) first (fact sheet, accuracy notes, wording rules). Every scene is drawn and timed to a draft
voicing (`lines.json`); no full build has been made and nobody has listened. Doodles shared by all three videos and the shorts are in `numbers/owlkit.py`, on top of `inference/videos/note/inkkit.py`.
Cues hang on words: `AT(scene, line, 'words')`. After a script change: `make narration`, then set the beat times again from `lines.json`.

| name | title | angle | score | look |
|---|---|---|---|---|
| `numbers` | The Owl in the Numbers | a search that keeps coming up empty | `lamplight` (first use under a voice) | warm ivory ledger, ink digits, a lamp and a magnifier |
| `twin` | A Message for a Twin | two students, one start apart | `cascade` | a split screen from start to end; fog, a hill, two walkers |
| `cat` | The Cat It Loved and Hated | a questionnaire, asked both ways | `analog` | a typed form with ink doodles |

Lengths of the draft voicing: `numbers` 4:34, `twin` 4:21, `cat` 3:22.

Measured on screen: `numbers` Result, Controls, Shuffle, WhyCare (`numbers/data/nature.json`, from `extract_paper.py`); `twin` ColdOpen, Pair (same file); `cat` ColdOpen (Table 20, one copy), CatLover, Hater,
Messy, Payoff (`cat/data/table19.json`, from `extract_table.py`). Everything else is tagged as an illustration.
