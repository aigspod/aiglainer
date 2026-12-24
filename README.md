# aiglainer

*aigspod explainers*: narrated, 1080p60 motion-graphics explainer videos in the aigspod site's dark /mull/ style,
and audio-only podcast episodes, about papers, books, or anything else worth a journal-club conversation.

Everything is generated locally, in code: skia-python draws the frames, LaTeX typesets equations, numpy
synthesizes the score and sound effects, Kokoro-82M ("Bella") narrates, Whisper checks every line, and ffmpeg
encodes.

```sh
make setup                                           # once: see Install below
make new P=mypaper/videos/main TITLE="Paper Title"   # a new video from the template
make P=mypaper/videos/main                           # build + verify -> projects/mypaper/videos/main/out/
```

## Install

**You need** a Mac with Apple Silicon (M1 or later) on macOS 14.5+, `git` and `make` (Xcode's command-line tools:
`xcode-select --install`), and about 6 GB of disk. That's the reference setup: narration runs on Apple's MLX.
**On Linux** use Option B with the `tts-torch` extra: narration then runs on the reference PyTorch Kokoro and
faster-whisper (on an NVIDIA GPU when there is one), and its audio is close to, not identical with, a Mac build.

### Option A: pixi (recommended)

[pixi](https://pixi.sh) installs everything (Python, ffmpeg, tectonic and every library) into the repo, at the exact
versions in `pixi.lock`, without touching the rest of your system. Install pixi first
([instructions](https://pixi.sh/latest/installation/)):

```sh
curl -fsSL https://pixi.sh/install.sh | sh          # or: brew install pixi
```

Then:

```sh
git clone https://github.com/aigspod/aiglainer.git
cd aiglainer
make setup          # pixi install, enable the commit guard, run `make doctor`
make P=lawful/videos/explainer       # build the LAWFUL video to check everything works (~4 min)
```

`make` uses the pixi environment automatically; `pixi run aiglainer ...` and `pixi shell` work too.

### Option B: pip (or uv) in your own virtual environment

Use this if you'd rather not use pixi. You provide Python 3.11+, ffmpeg and tectonic (e.g. `brew install python
ffmpeg tectonic`); versions aren't pinned, so output can differ slightly from the reference build.

```sh
git clone https://github.com/aigspod/aiglainer.git
cd aiglainer
python3 -m venv .venv && source .venv/bin/activate     # any Python 3.11+
pip install -e ".[tts]"                                # or: uv pip install -e ".[tts]"
pip install https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl
git config core.hooksPath tools/hooks                  # the commit guard
make doctor                                            # checks everything; fixes espeak's data path if needed
```

With the virtual environment active, `make` uses its `python3` (or pass `make PY=/path/to/python`).

On Linux, install from your package manager `ffmpeg`, the libraries skia needs and a font with Greek and arrows:
`libegl1 libgl1 libfontconfig1 fonts-liberation` on Debian/Ubuntu, `mesa-libEGL mesa-libGL fontconfig
liberation-sans-fonts` on Fedora, `Mesa-libEGL1 Mesa-libGL1 fontconfig liberation-fonts` on openSUSE. Then replace the `pip install` line with `pip install -e ".[tts-torch]"`.
Videos are encoded with `libx264`, which some distributions' own ffmpeg leaves out (openSUSE's, Fedora's
`ffmpeg-free`): there, take ffmpeg from Packman, RPM Fusion or conda-forge (`conda install -c conda-forge ffmpeg`, which
also works without root on HPC systems); `make doctor` checks. `tectonic` is only needed when an `eqs.py` changes (the rendered equations are committed); most distributions don't
package it, so get it from [its site](https://tectonic-typesetting.github.io) if you need it. The engine picks its
backend by itself; force one with `AIGLAINER_BACKEND=mlx|torch`, or another glyph font with
`AIGLAINER_FALLBACK_FONT=/path/to/font.ttf`. Linux renders text with FreeType, so frames differ from a Mac's at the
edges of glyphs: `make check` compares a machine with itself, not with a Mac.

### Option C: rendering only

`pip install -e .` (no `[tts]`) is enough to render frames, previews, thumbnails and the un-narrated cut, and to
work on scenes. Narrated builds stop at `make narration` until the `tts` extra is installed.

### What gets downloaded

| what | size | when | where |
|---|---|---|---|
| pixi environment (Python, PyTorch, ffmpeg, ...) | ~2.1 GB | `make setup` | `.pixi/` in the repo |
| Kokoro-82M voice model | ~340 MB | first narration run | Hugging Face cache (`~/.cache/huggingface`) |
| Whisper large-v3-turbo | ~1.5 GB | first narration run | Hugging Face cache |
| Music Flamingo (optional) | ~16 GB | first `make listen` | Hugging Face cache |
| Instrument samples (`lamplight` only) | ~210 MB | first use of that style | `~/.cache/aiglainer` |
| TeX packages | ~60 MB | first `make tex` | tectonic's cache |

Fonts ship with the repo. Papers aren't included: to re-extract figure data, put the PDF in the project's `paper/`
folder (see the project's `extract_paper.py`). Run `make doctor` any time to see what's installed and what's missing.

- **[docs/STYLES.md](docs/STYLES.md)**: make it your own: colours, background, typefaces, voices, your own music. The pod's look is only the default.
- **[docs/SHORTS.md](docs/SHORTS.md)**: 9:16 shorts for YouTube Shorts and TikTok (`KIND = 'short'`), reusing a video's scenes.
- **[docs/PODCAST.md](docs/PODCAST.md)**: audio-only episodes (`KIND = 'podcast'`): scripts, hosts, pronunciation, writing for the ear.
- **[sketches/scores/](sketches/scores/README.md)**: the prototypes of five score styles after music we love (Richter, Jarrett, Martin Roth, Hammock), now `MUSIC['style']` options.
- **[docs/NEW_VIDEO.md](docs/NEW_VIDEO.md)**: making a new video step by step (written for a paper; most steps apply to any topic).
- **[docs/CONTEXT.md](docs/CONTEXT.md)**: context first: keeping a newcomer with us (explanation plan, opening template, the cold-reader pass). Read before writing any script.
- **[docs/PLAYBOOK.md](docs/PLAYBOOK.md)**: one paper to a whole set (videos with different angles, shorts, an episode) in one session, and what we learned.
- **[docs/PUBLISHING.md](docs/PUBLISHING.md)**: uploading to YouTube and archive.org and adding the episode to the feed.
- **[AGENTS.md](AGENTS.md)**: orientation and ground rules for AI agents (and people) picking up the work.
- **[docs/WORKFLOW.md](docs/WORKFLOW.md)**: the pipeline, changing lines, timing and visuals, the pre-upload
  checklist, and the decisions behind it.

## Projects

Everything we've made, under `projects/<topic>/{videos,shorts,pods}/<name>/`. [projects/AGENTS.md](projects/AGENTS.md) says how
it's organized and how to commit; each folder has its own `AGENTS.md`. Build any of them with `make P=<path>`.

| topic | source | what's there |
|---|---|---|
| [`lawful`](projects/lawful/AGENTS.md) | *LAWFUL: Law-Aligned Witness for Faithful Use of Latents* (Chen, Parker & Arora, ICML 2026 MI workshop, [arXiv:2607.28672](https://arxiv.org/abs/2607.28672)) | a 7:52 video (`videos/explainer`, `make CUT=full` gives the original 9-min cut), a ~27-min episode and two pilots (`pods/`), five shorts |
| [`errors`](projects/errors/AGENTS.md) | *Rethinking Circuit Evaluation: Do Circuits Explain Model Errors?* (Zhang, Geng et al., 2026, [arXiv:2609.35686](https://arxiv.org/abs/2609.35686)) | three standalone videos and a six-minute cut, a ~24-min episode, seven shorts |
| [`dynamics`](projects/dynamics/AGENTS.md) | *A Mechanistic Analysis of Transformers for Dynamical Systems* (Duthé, Evangelou et al., 2025, [arXiv:2512.21113](https://arxiv.org/abs/2512.21113)) | three standalone videos and a six-minute cut, a ~21-min episode, six shorts |
| [`epiplexity`](projects/epiplexity/AGENTS.md) | *From Entropy to Epiplexity: Rethinking Information for Computationally Bounded Intelligence* (Finzi, Qiu, Jiang et al., 2026, [arXiv:2601.03220](https://arxiv.org/abs/2601.03220)); an aigs pod extra, not a journal-club paper | two ~10-min videos, a ~26-min episode, five shorts, and a small laptop lab (`lab/`) |
| [`weatherdreamer`](projects/weatherdreamer/AGENTS.md) | *WeatherDreamer: Learning a World Model from Multimodal Earth Observations* (Duffy, Penn, Ballard, Posch & Vandal, 2026, [arXiv:2611.18393](https://arxiv.org/abs/2611.18393)); an aigs pod extra | two videos (8:21 `loop`, 10:41 `trust`), a 22-min episode (ep. 30), five shorts
| [`audit`](projects/audit/AGENTS.md) | *Auditing Learned Dynamics in Weather Models* (Gu & Last, 2026, [arXiv:2611.25119](https://arxiv.org/abs/2611.25119)); an aigs pod extra | two videos (9:41 `journey`, 7:36 `mesh`), a 20-min episode (ep. 31), five shorts |
| [`epiguide`](projects/epiguide/AGENTS.md) | *Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization* (Su, Potapczynski et al., 2026, [arXiv:2608.11746](https://arxiv.org/abs/2608.11746)); an aigs pod extra, sequel to `epiplexity` | two videos (10:49 `journey`, 10:10 `writer`), an 18-min episode (ep. 32), five shorts, our checks and a toy run |
| [`collapse`](projects/collapse/AGENTS.md) | *Causal collapse in autoregressive AI emulators of the coupled Earth system* (Barnes, Howard and McKinnon, 2026, [arXiv:2612.03601](https://arxiv.org/abs/2612.03601)); an aigs pod extra | two videos (9:43 `stove`, 10:31 `clinic`), an 18-min episode (ep. 33), nine shorts, our own small re-run |
| [`reroute`](projects/reroute/AGENTS.md) | *Counterfactual Predictions in Scientific Emulators Without Controlled Experiments* (Yao et al., 2026, [arXiv:2610.02252](https://arxiv.org/abs/2610.02252)); an aigs pod extra | two videos (9:10 `earth`, ~9:48 `tape`), a 16-min episode (ep. 34), eight shorts |
| [`examples`](projects/examples/AGENTS.md) | how to use the engine | `videos/light`: a different look from settings alone |
| [`decoding`](projects/decoding/AGENTS.md) | *Interpretability of AI weather models via intermediate decoding* (Beylich, Tempest, Selz & Craig, 2026, [arXiv:2610.24110](https://arxiv.org/abs/2610.24110)); an aigs pod extra | three ~5-min videos (`build`, `skip`, `three`), an 18-min episode (ep. 37), six shorts |
| [`inference`](projects/inference/AGENTS.md) | *Mechanistic Interpretability Needs a Logic of Inference* (Hu, Jiang, Xie, Ratan Murty & Varma, 2026, [arXiv:2611.14483](https://arxiv.org/abs/2611.14483)); an aigs pod extra | three ~5-min videos (`finch`, `note`, `choir`), an episode, six shorts |
| [`mundo`](projects/mundo/AGENTS.md) | *MUNDO: a multiresolution generative framework for temporal downscaling* (Delefosse, Tavernier, Keisler, Charantonis & Béréziat, 2026, [arXiv:2611.30868](https://arxiv.org/abs/2611.30868)); an aigs pod extra | three ~5-min videos (`day`, `halves`, `average`), a ~20-min episode (ep. 38), six shorts |

## Layout

```
aiglainer/           the engine (topic-agnostic); python -m aiglainer <command> -p <project>
  core.py, kit.py    type (site fonts + fallback), LaTeX, shapes, easing; headers, captions, axes, pills
  notes.py           handwriting, sticky notes, lamp, swash
  timeline.py        sequencing, time warps, background, HUD, story tracker
  narrated.py        time-warps scenes so their beats land on the narration
  render.py, audio.py, finish.py    frames → H.264; score + narration + ducking; loudness, captions, description
  tts.py, verify_mix.py, voices.py  Kokoro synthesis + Whisper checks; mix verification; voice auditions
  podcast.py         audio-only episodes: lines end to end, theme/stings/chimes, -16 LUFS MP3 with chapters
  hosts.py, lexicon.py              the hosts (voice, name, accent); how every host says words like "aigs"
  short.py           9:16 shorts: crops of 16:9 scenes or native vertical scenes, burned-in word captions, safe zones
  thumbnail.py, pdf.py, scaffold.py thumbnails; figure-data extraction helpers; `new`
  doctor.py, fingerprint.py         machine check (`make doctor`); regression check (`make fingerprint` / `make check`)
  fonts/             Fraunces, Inter, Space Mono, Caveat (OFL)
  template/          a complete four-scene example video, copied by `make new`
  listen.py          `make listen`: ask NVIDIA Music Flamingo about a render (a dev tool, never in a build)
projects/            <topic>/{videos,shorts,pods}/<name>/, an AGENTS.md at each level (see projects/AGENTS.md)
tools/setup.sh       pixi install (Python, ffmpeg, tectonic, all libraries, package editable), commit guard, doctor
tools/hooks/         pre-commit: refuses media files and anything over 1 MB
```

Paper explainers here are unofficial, not produced by the papers' authors. Each topic's `AGENTS.md` keeps its accuracy notes.

## License

Code: MIT ([LICENSE](LICENSE)). Bundled fonts (Fraunces, Inter, Space Mono, Caveat) are under the SIL Open Font
License; see `aiglainer/fonts/OFL-*.txt`. Figure data under `projects/*/data/` is extracted from the cited papers
and remains credited to their authors.
