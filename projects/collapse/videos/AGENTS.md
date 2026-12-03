# collapse/videos

An aigs pod extra: read [../AGENTS.md](../AGENTS.md) first (numbers, the two routes, our re-run, wording rules; never name
the owner's group or projects).

| name | what | voice, score |
|---|---|---|
| `stove` | Warm the Ocean. Does the AI Notice? One thread, two pictures: a room with an iron stove (meaning) and the toy planet as a ring (evidence). Watching vs acting → the toy planet → the usual exam (Fig. 5a) → the poke (Table 1, Fig. 7) → the swap (Fig. 9b) → the mark (Fig. 12; our readout) → the hidden window (Route 2, our analogy) → pulled away (Fig. 15) → six ideas and the helper (Table 1, Fig. 17) → dice (Sec. 2.4, Fig. 17e, Fig. 9b) → coupled (Fig. 19a-c) → the catch (Fig. S6; our re-run) → the real Earth (Sec. 4.2) → questions → the guesser turns to the stove | `michael-onyx`, `SPEED = 0.94`, PACE; `daylight` |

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

## Published (Dec 3, 2026, The AIGS Pod, public)

- `stove`: https://youtu.be/bwMufISrhTM ("Warm the Ocean. Does the AI Notice? Causal collapse in AI climate models")

With its description, thumbnail and `captions.srt` ("English by you"); not for kids, paid promotion No, altered content No.
