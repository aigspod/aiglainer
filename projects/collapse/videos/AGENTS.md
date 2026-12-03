# collapse/videos

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (numbers, the two routes, our re-run, wording rules; never name
the owner's group or projects).

| name | what | voice, score |
|---|---|---|
| `stove` | Warm the Ocean. Does the AI Notice? One thread, two pictures: a room with an iron stove (meaning) and the toy planet as a ring (evidence). Watching vs acting → the toy planet → the usual exam (Fig. 5a) → the poke (Table 1, Fig. 7) → the swap (Fig. 9b) → the mark (Fig. 12; our readout) → the hidden window (Route 2, our analogy) → pulled away (Fig. 15) → six ideas and the helper (Table 1, Fig. 17) → dice (Sec. 2.4, Fig. 17e, Fig. 9b) → coupled (Fig. 19a-c) → the catch (Fig. S6; our re-run) → the real Earth (Sec. 4.2) → questions → the guesser turns to the stove | `michael-onyx`, `SPEED = 0.94`, PACE; `daylight` |
| `clinic` | Six Fixes Failed. Then They Shuffled the Ocean. An AI reads old hospital charts and thinks a good pill hardly helps, because the sickest got the most pills. Our made-up clinic → forecast vs "what if" → an AI that plays the air → the toy planet's answer key → more data and five more ideas (Table 1) → why 1: old news (Fig. 12) → why 2: what the record leaves out (Fig. 14) → just tell it (Fig. 17b-c) → the 1948 trial and dice in the clinic → shuffle the ocean (Fig. 17e) → the side effect (Fig. S6; our re-run) → a trial inside a climate model (Clark et al. 2026) → questions | `bella-nicole-heart`, `SPEED = 0.96`, PACE; `mysterium` |

Kit: `stove/stovekit.py` (`ring`, `room`, `globe`, `die`, `hbar`, `tag`/`src`/`hdr`, Title card, question cards). Shorts can use it with
`SOURCES = ['collapse/videos/stove']`. Data made here: `make_ring.py` → `data/ours_ring.json`, `make_fig19.py` → `data/fig19.json`.

## stove: caveats

- The moving ring is our own run of the two-scale Lorenz-96 equations, played back and forth over 240 frames. The dashed
  curve in `TheMark` is our simple readout (R² ≈ 0.86 held out), not the paper's network (94 %); screen and narration say so.
- The window is a clue at a *given* thermometer reading; don't reword it as "people open the window when it's hot".
- Fig. 5's numbers are mean squared error (5.5× lower; the root error about 2.3×). The narration says only "far smaller".
- "Less than half" holds for models that see the blurred air (Fig. 7); the source line on screen says so.
- `PulledAway`: the model was first held near the right answer, then released to train on the ordinary record. It draws only the start and end of Fig. 15's slide (97 → about 58 %); the motion between is animation.
- `Coupled` redraws Fig. 19's histogram cells. Brightness is the luminance of the paper's colours (its scale is logarithmic), not
  counts. The dashed lines are the extremes of the truth panel's cells. The panels are the two-snapshot emulators.
- `TheCatch`: first-step values there are 38/12 and 101/102 % (Fig. S6), not 34/11.5. The cause of the overshoot is open
  per the authors; the video offers no guess.
  The second half is our own re-run (`data/ours_lab.json`, 1-state): B is the length of the intact pieces of ocean history
  that are shuffled, so say "longer pieces", not "held longer". Small dots are the 3 seeds; the long-run numbers are noisy.
- The shuffled cards in `Dice` are an illustration of Sec. 2.4.
- `eqs.py` holds one equation that is never drawn, because `make tex` fails on an empty `EQS`.
- Nobody has listened to it yet.

## stove: what Whisper mishears

"We re-ran a small version" → "reran" (flagged; now "When we trained our own small version, it overshot too");
"dice-trained" → "Diestrain" (now "trained on dice"). Not flagged, left as they are: "Karen McKinnon" → "Corinne", "Lorenz" →
"Lawrence", "snapshot of the air" → "of the error", "Though one" → "The one". Worth a listen: the third, since the line before is about error.

## stove: build

Dec 3, 2026: `stove/out/narrated/warm_the_ocean_does_the_ai_notice.mp4`, 582.8 s (9:43), 69 lines, 0 flagged, mix WER 0.004 over
1,364 words, worst late start 0.26 s, −14.0 LUFS, true peak −2.0 dBTP. Frames and thumbnail looked at.
Two caption cues under 0.5 s were merged by hand in `out/narrated/captions.srt` (YouTube refuses them); a rebuild brings them back.

## clinic: caveats

- The clinic is ours: `make_clinic.py` → `data/clinic.json`, 400 simulated patients, every pill adds 10. Best line through the charts 2.85 (6,800
  patients: 3.36); same patients and same luck with random pills 9.72 (s.e. 0.43); on top of a built-in +10 the fit learns −7.15. It stands for Route 2.
  The blood-test picture stands for Route 1.
- `make_shuffled.py` → `data/ours_shuffled.json`: our own run of the toy planet under a shuffled ocean.
- "Show *this* model every detail": true for one snapshot (102.6 %), not two (86.5 %). Pairs (~80 %) and eights (~20 %) are read off Fig. 14.
- `SideEffect` curves are our re-run (139 % in the long run); the narration's "one and a half times" is the paper's (151 %).
- `RealTrial`: compared with the physics model, not the real Earth. The two curves are illustrations.
- Reviews: `../reviews/clinic-*.md` (cold read, two fact-checks). Nobody has listened to it yet.

## clinic: build

Dec 3, 2026: `clinic/out/narrated/six_fixes_failed_then_they_shuffled_the_ocean.mp4`, 631.0 s (10:31), 67 lines, 0 flagged, mix WER 0.002 over 1,588
words, worst late start 0.46 s, −14.0 LUFS, true peak −2.1 dBTP. Frames and thumbnail looked at. Cues under 0.8 s were merged for YouTube.

## Published (Dec 3, 2026, The AIGS Pod, public)

- `clinic`: https://youtu.be/8UMHjRyCLHM ("Six Fixes Failed. Then They Shuffled the Ocean. Why AI climate models get "what if" wrong")
- `stove`: https://youtu.be/bwMufISrhTM ("Warm the Ocean. Does the AI Notice? Causal collapse in AI climate models")

With its description, thumbnail and `captions.srt` ("English by you"); not for kids, paid promotion No, altered content No.
