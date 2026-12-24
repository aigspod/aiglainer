# AGENTS.md

Guidance for AI agents (and people) picking up work in this repo. Read this first, then
[docs/WORKFLOW.md](docs/WORKFLOW.md) (how a video is built and changed) and [docs/NEW_VIDEO.md](docs/NEW_VIDEO.md)
(how to make a new one). Making a whole set from one paper (videos, shorts, episode) in one session:
[docs/PLAYBOOK.md](docs/PLAYBOOK.md), lessons included. Putting it online (YouTube, archive.org, the feed):
[docs/PUBLISHING.md](docs/PUBLISHING.md).

## What this is

`aiglainer` (aigspod explainers) makes narrated 1080p60 motion-graphics explainer videos, entirely in code, for the
aigs pod journal club: papers first, books and other topics later. The audience is mostly **beginners**: every
video motivates its question, gives the background a newcomer lacks, follows a visible story spine, defines terms
as they appear, and ends with questions to think about *before* the meeting (the video prepares the discussion; it
doesn't replace it).

- `aiglainer/` is the engine (a Python package and the `aiglainer` command). It knows nothing about any one video.
- `projects/<topic>/{videos,shorts,pods}/<name>/` is one piece, and **[projects/AGENTS.md](projects/AGENTS.md) says how to organize
  and commit them**. Every level has an `AGENTS.md`: read the ones on your path. A video has `project.py` (settings), `narration.py`, `scenes*.py`, `margin_notes.py`,
  `thumbnail.py`, `eqs.py`, `data/`. `projects/lawful/videos/explainer/` is the complete reference video.
- Before writing any script (video, short or podcast), read [docs/CONTEXT.md](docs/CONTEXT.md): the owner's
  "context first" rule and the cold-reader pass.
- `aiglainer/template/` is the starter project copied by `make new`.
- A project with `KIND = 'podcast'` is an audio-only episode (`episode.py` instead of scenes); see
  [docs/PODCAST.md](docs/PODCAST.md). `projects/lawful/pods/episode/` is the reference episode.
- A project with `KIND = 'short'` is a 9:16 YouTube Short / TikTok (see [docs/SHORTS.md](docs/SHORTS.md)): it borrows
  scenes and data from `SOURCES` projects and shows them as crops, or draws native vertical scenes. Check its
  `out/narrated/qa/safe_*.png`: nothing that matters may fall in the red (the apps' buttons cover it).
- Score styles are picked with `MUSIC['style']` (or your own file, or `'none'`: docs/STYLES.md): `night` and `dawn` in `aiglainer/audio.py`, and, after music the
  pod loves, nine in `aiglainer/scores.py` (`daylight`, `encore`, `analog`, `silencia`, `mysterium`, and four piano-and-voice
  lullabies after ROUGGE: `velours`, `berceuse`, `cascade`, `nuit`) plus `lamplight`, for piano and string orchestra; all but
  `lamplight` were prototyped in
  `sketches/scores/` (its README says what each is after). Keep them separate tracks (never blend them), write
  original material only, and never use the recordings.
- **Listen to scores you change.** `make listen F=<audio> Q="..."` asks NVIDIA Music Flamingo (`aiglainer/listen.py`, also
  `python -m aiglainer listen`; a dev tool, never in a build) about a render: key, chords, mood, timbre and coarse rhythm are useful; tempo
  without a pulse is not. It is a check before a human listens, not instead of one. It may describe a reference
  recording's character (which instrument leads, how phrases breathe), never extract notes to copy.
- **Check pronunciation and pacing before a human listens.** `make pronounce P=...` lists the words Kokoro may say wrong
  (unknown to misaki, so guessed; homographs with the reading misaki chose in each sentence; numbers and acronyms): respell
  in `SAY` before synthesis, because Whisper's check quietly forgives mispronunciations. If the `agy` CLI is available,
  `make judge A=old.wav B=new.wav [START_A= START_B=]` asks Gemini (it sends the two clips to Google, so only our own or public-domain audio)
  which of two narrations paces more naturally, both orders, TIE allowed (`aiglainer/judge.py`; a dev tool). Calibrated on
  listener feedback, it is coarse: it tells stitched or mechanical rhythm from natural, not close variants; act only on a
  `firm` verdict, and only after listening. Without agy, skip it (the command says so and exits cleanly).
- Hosts are roles in scripts, defined once in `aiglainer/hosts.py`; how every host pronounces words like "aigs"
  ("aygs", rhyming with "plagues"; never spelled out) lives in `aiglainer/lexicon.py`. Don't respell those per project.

## Setup and commands

The reference platform is macOS 14.5+ on Apple Silicon (MLX narration, SF Pro glyph fallback). Linux works through
the README's pip route with the `tts-torch` extra (`aiglainer/backend.py`: PyTorch Kokoro and faster-whisper; audio
close to, not identical with, a Mac's), so build anything you publish or regression-check on a Mac. The supported
setup is [pixi](https://pixi.sh): if `pixi` isn't on PATH, install it ([instructions](https://pixi.sh/latest/installation/):
`curl -fsSL https://pixi.sh/install.sh | sh`, or `brew install pixi`), then `make setup`. That brings Python, ffmpeg,
tectonic and every library into `.pixi/envs/default` at the versions in `pixi.lock`, and the Makefile runs everything
from there. The README's "Install" section also covers a pip/venv route and a render-only install. Start any
session on a new machine with `make doctor`: it reports what's missing (and fixes espeak's data path if needed).
First narration run downloads Kokoro (~340 MB) and Whisper (~1.5 GB) from Hugging Face.

```sh
make setup                      # once: pixi install (+ commit guard, + doctor)
make doctor                     # what's installed / missing on this machine
make P=<topic>/<kind>/<name>                   # full build: tex, narration, video, audio, finish, verify, thumbnail (~4 min for LAWFUL)
make plan P=<topic>/<kind>/<name>              # timing plan, instant: use it after every narration edit
make preview P=<topic>/<kind>/<name> SCENE=X T="2 8 14"   # render one scene at authored times -> out/prev/X.png
make frames P=<topic>/<kind>/<name>            # one captioned frame per narration line -> out/narrated/qa/sheet_*.png
make new P=<topic>/videos/<name> TITLE="..."   # new project from the template
make inspect PDF=... PAGE=N     # find data curves, images and tick labels in a paper's figure
make help                       # everything else
```

Everything also runs as `pixi run aiglainer <command> -p <name>` (or `pixi run python -m aiglainer ...`).

## How to work here

- **Look at what you make.** After drawing or retiming anything, render it (`make preview`, `make frames`,
  `make thumbnail`) and open the PNGs. Most bugs in this repo were visual (overlaps, text off-canvas, a beat landing
  before its visual, glyph boxes) and no test catches them.
- **Never draw data by eye.** Charts are redrawn from numbers extracted from the source (`aiglainer/pdf.py`,
  `projects/lawful/videos/explainer/extract_paper.py`) or typed from tables with a comment naming the table. Label anything that is
  only an illustration as `illustration` on screen. Cross-check the paper's text against its tables and say so on
  screen when they disagree.
- **Narration is the spine.** Edit `narration.py`; beats are `(authored_time, text)`, pointed at the moment the
  visual appears. ~145 spoken words per minute; one idea per line; plain words; spell symbols out ("alpha", "tau").
  `make narration` fails if Whisper hears a line differently from the script: rephrase the line (or add a respelling
  to `SAY`) rather than loosening the check.
- **Animate from time.** Every scene draws from `ramp`/`window` of its authored time `t`, never from frame counters
  or state, so the narrated cut can time-warp it.
- **The style is a default.** The pod's own pieces keep the aigspod site's dark /mull/ look; anyone can change look, voice and
  music with settings: [docs/STYLES.md](docs/STYLES.md). The default: Fraunces headings with one `*amber italic*` word and a
  swash, Inter body text, lowercase Space Mono labels, Caveat handwriting only for asides (at most one per scene),
  the lamp and sticky-note doodles, colour tokens from `aiglainer/core.py` `PAL`. Data colours follow the source
  figure's colours.
- **Engine changes must not change existing videos** unless that's the point. Before touching `aiglainer/`, run
  `make fingerprint P=lawful/videos/explainer`; after, `make check P=lawful/videos/explainer` must print `IDENTICAL`. For audio, compare
  `out/narrated/audio.wav` with `cmp` before and after.
- **Done means verified.** A build is done when `make P=<topic>/<kind>/<name>` ends with `0 flagged` (narration) and a mix WER
  near zero (verify), the `make frames` sheets show each line's visual, and `out/thumbnail_sizes.png` still reads
  at the smallest size. Report anything you could not check: nobody has *listened* unless a human did.

## Things that will bite you

- **Whisper quirks.** Long-form transcription of the mix loops and drops words; `verify_mix.py` therefore
  transcribes line by line. It can still drop a lone opening word under music ("Limits.") that is plainly
  audible: retry with context before rewriting the line. Kokoro clips start with ~0.4–0.7 s of silence.
- **Sound effects mask words.** Whooshes go on scene cuts; pops/ticks near a word onset are dropped automatically.
  Don't add cues on narration onsets.
- **skia-python font variations.** Variation coordinates must stay referenced until `makeClone` returns or weights
  silently reset to regular (`core._var` handles it). Light Fraunces weights vanish at thumbnail size.
- **Missing glyphs.** Site fonts lack Greek and arrows; `core.runs` falls back per character. If you see boxes,
  something bypassed `text()`.
- **Imports.** A project's folder is put on `sys.path`, so its modules import each other plainly (`import walker`)
  while engine modules are imported as `aiglainer.<module>`. Don't name project modules after engine modules.
- **Environment.** pixi, configured in `pyproject.toml` under `[tool.pixi.*]`, locked in `pixi.lock`. Most packages
  come from conda-forge; skia-python, mlx-whisper and pymupdf come from PyPI (see the comments there for why).
  Keep PyTorch on conda-forge: a PyPI torch brings its own OpenMP runtime and crashes the process (`OMP: Error #15`).
  Don't add `spacy-curated-transformers`: conda-forge's build breaks spaCy's plugin loading and we don't use it.
  Bump the lock deliberately: pixels depend on skia and numpy versions, so run `make check` after.

## Git

- Never commit media, papers or build outputs: `.gitignore` covers them and `tools/hooks/pre-commit` (enabled by
  `make setup`) refuses media, PDFs and files over 1 MB. Don't bypass it with `--no-verify`.
- `lines.json`, `tex/*.png` and `data/*.json` are committed on purpose: a fresh clone builds without the paper PDF,
  tectonic or a fresh narration run.
- The repo is public (`aigspod/aiglainer`). Ask before pushing, and keep commits small and descriptive.
