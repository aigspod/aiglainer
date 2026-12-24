# inference/videos

Read [../AGENTS.md](../AGENTS.md) first (fact sheet, accuracy notes, wording rules). Build with `make P=inference/videos/<name>`.

| name | title | angle | voice, score | look | length |
|---|---|---|---|---|---|
| `finch` | The Bird That Sang Again | A songbird fools its scientists; an AI can fool its own; say the job first; two tests in mice | `bella-nicole-heart`, `silencia` | dark teal, a drawn zebra finch and a scrolling ribbon of song (`finchkit.py`) | 4:17 |
| `note` | The Note Nobody Read | Two facts, equally easy to find in one AI; rub each out and only one matters; a useless note kept anyway | `michael-onyx`, `encore` | light paper, wobbly ink doodles: a clerk, pinned notes, a rubber (`inkkit.py`) | 4:43 |
| `choir` | The Choir With No Soloist | The one who stands out may not matter; sometimes a few do; a part stops and the steps go on | `bella-nicole-heart`, `mysterium` | night navy, robed singers who light up as they sing (`choirkit.py`) | 4:22 |

Everything on screen is illustration and tagged so, except the bars in `note` (`TwoNotes`, `Erase`, `Tense`), which are measured numbers from the cited
tables; the paper itself has no data. Scenes in `note` and `choir` read their beat times from `narration.py`. The ribbon carries its own history: a note is drawn as it was sung, so damage
travels to the right.

Scene lengths come from the voiced lines (`aiglainer.narrated.scene_ends`), and offsets inside a line were set from word times transcribed from the
clips. If you reword a line, check the offsets again.

Built on a GPU node on Dec 24, 2026 (one shared GPU, about 6 min a video; all ten pieces of the set in 27 min). The cloud container (4 CPUs) needs about
25 min a video and was used for drafts and stills.

Checks on this build: cold read (Claude Sonnet) and fact-checks against the sources (Claude Opus; Grootswagers et al. could not be opened). GPT (codex)
watched all three with sound at 1-3 frames a second; Gemini (agy) watched an earlier build. 0 lines flagged. Left as they are: some pictures come
2-5 s before the words (`finch` 0:40, 2:00, 2:58; `note` 0:22, 0:46, 1:00, 2:34; `choir` 1:32, 2:00). No person has listened to this build.

## Published

Uploaded to The AIGS Pod on Dec 24, 2026, private until the scheduled time (14:00 Eastern), with our captions.

| Video | Link | Goes public |
|---|---|---|
| `finch` | [_BZhTLVoYUw](https://youtu.be/_BZhTLVoYUw) | Dec 29, 2026 |
| `note` | [5-7uENBROWA](https://youtu.be/5-7uENBROWA) | Jan 1, 2027 |
| `choir` | [h185QSdU-to](https://youtu.be/h185QSdU-to) | Jan 4, 2027 |
