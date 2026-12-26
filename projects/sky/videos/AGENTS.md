# sky/videos

Read [../AGENTS.md](../AGENTS.md) first (fact sheet, accuracy notes, wording rules). Drawn Dec 26, 2026.
Shared by all three videos, the shorts and the cover: `globe/skykit.py` (globes and maps of real weather, the six forecasters, four invented handwritings, score bars), on top of
`owl/videos/numbers/owlkit.py` and `inference/videos/note/inkkit.py`. `flipbook/flipkit.py` adds the flipbook page and the step charts.
Cues hang on words: `AT(scene, line, 'words')`. After a script change: `make narration`, then set the beat times again from `lines.json`. In `globe`, scene Guess keeps an extra 2.8 s of silence
for the viewer's guess (`smax=1.0` lets it play in full).

| name | title | angle | score | look |
|---|---|---|---|---|
| `six` | Six AIs, One Sky | six notebooks nobody can read | `daylight` | warm ivory; each forecaster has its own handwriting |
| `globe` | The Spinning Globe Test | 98 out of 100, and it means nothing | `nuit` | cool paper; one globe inside another |
| `flipbook` | The Last Page Looks Like the First | one AI edits, one redraws | `berceuse` | the whole video is a flipbook, redrawn ten times a second |

Data, all in `globe/data`: `paper.json` (`extract_paper.py`: cell colors and line positions read from the PDF's vector figures), `weather.npz` and `land.json` (`extract_weather.py`: ERA5 2 m temperature and cloud
from WeatherBench 2 for 1 June, 3, 4, 5 and 8 July and 24 January 2020; Natural Earth coastlines). Credit ERA5 as "Contains modified Copernicus Climate Change Service information".
Typed, not extracted: the tropics score "about 60" (`six`, Strangers; Fig. 4) and the translated scores 86 and 58 (`flipbook`, Handwriting; the ends of Fig. 7's color bars).

Not measured, and tagged so on screen: what the AIs' pages look like. Their colors, signs and coarse squares are ours; the weather under them is real.
