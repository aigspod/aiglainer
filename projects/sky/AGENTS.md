# sky

*Representational Similarity Across AI Weather Models*, Kirsten I. Tempest, Matthias Beylich, Luis Peralt, George C. Craig (LMU Munich). arXiv:2612.30599v1, 18 December 2026, a preprint.
[arxiv.org/abs/2612.30599](https://arxiv.org/abs/2612.30599). These pieces are unofficial and not made by the authors. Layout and commit rules: [../AGENTS.md](../AGENTS.md).

**An aigs pod extra**: no "/mull/", "journal club" or "see you at the desk". Add the paper's link and its `ep<N>` key to `NOT_ON_DESK` in the site.

## The paper in one breath

Six AI weather forecasters turn the same weather into six private codes. You can compare the codes without reading them, by asking each which places look alike. But any two will match on "cold with cold, warm
with warm", so you first measure that easy match by turning one globe, and subtract it. What's left is partial: large between siblings, small between strangers, about zero between strangers that were never trained.
Inside one AI, the picture changes smoothly or in jumps, depending on how it was built.

## Facts, and where they come from

Scores in the paper run 0 to 1; we say them out of 100. "Raw" is the score as measured; "kept" is after the null calibration. The main measure is CKA. Values marked † were read from the PDF's vector
drawing (line positions or cell colours), not printed: extract them again with an `extract_paper.py` when the charts are drawn.

**The six** (Table 1, A.1): GraphCast Small, Standard, Operational (Google DeepMind; 16 steps, 512 numbers a place); AIFS-CRPS (European weather center, ECMWF; 16 steps, 1,024); Aurora (Microsoft; 48 steps,
4,096); ArchesWeather-M (research model; 32 steps, 3,072). GraphCast, Aurora and ArchesWeather train on ERA5 from 1979; the paper gives no training record for AIFS-CRPS, so "most of them". Places: 10,242.

**How it's compared** (2.2, A.3): for every pair of places, are their number lists alike? Compare the two tables of answers.

**The spin** (2.2.1, A.4): turn one representation in longitude by 2 to 180 degrees, either way, 200 times. The level that about 5 % of turns beat is the new zero; a perfect match stays 100. For windows over five days, a shift in time is added.

**One moment, 1 June 2020, 18 UTC, whole globe, CKA** (Fig. 13; untrained Fig. 25), raw -> kept:
| pair | trained | never trained |
|---|---|---|
| GraphCast Small - Standard | 90 -> 81 | 98 -> 0 |
| GraphCast Small - Operational | 93 -> 84 | 98 -> 7 |
| GraphCast Standard - Operational | 91 -> 84 | 98 -> 0 |
| AIFS - GraphCast (Small, Std, Op) | 54, 54, 60 -> 29, 32, 34 | 43, 42, 42 -> 0 |
| Aurora - GraphCast | 42, 32, 46 -> 13, 10, 13 | 19, 16, 18 -> 1 |
| AIFS - Aurora | 54 -> 10 | 29 -> 1 |
| Arches - AIFS / Aurora / GraphCast | 31 / 29 / 33-36 -> 6 / 3 / 11-12 | 26 / 78 / 14-17 -> 0 / 18 / 0 |
- Second date, 24 January 2020: same picture (Fig. 14).
- By region, CKA, kept: Aurora - GraphCast 56-66 in the tropics (10S-10N), 31-36 in the midlatitudes; AIFS - GraphCast 28-30 and 40-48. The whole-globe scores are the low ones: say which one is meant.
- Five measures. Every pair above zero on all five. GraphCast's nearest stranger is AIFS on CKA, RSA and distance correlation; Aurora on second-order cosine and Procrustes.
- Arches-Aurora, 18 untrained and 3 trained: the paper calls the 18 an exception (shared 3D Swin U-Net design) but doesn't remark on the fall. That is our reading of Figs. 13 and 25, and the measures split: down on CKA, RSA and distance correlation, up on the other two. Not used in the scripts.

**An AI against itself over time** (Fig. 3, anchor 3 July 2020 12 UTC, a Friday)†: GraphCast Standard, kept: 1 day later 31, 2 days 20, 5 days 14, then flat for weeks. The paper: "changing little after approximately five days".
ArchesWeather months away: raw about 85, kept about 75 (text; line 73-81†). Authors: a persistent part of its latent, or a limit of the spin.

**Months of 2020** (Figs. 5, 15)†: whole globe flat. North, 40-60 degrees: AIFS - GraphCast Standard 67 in March, 52 in July, 65 in October. South, same pair: 71 to 75 all year.

**Inside one AI** (Fig. 6)†: GraphCast neighbours 95-99 until the last step or two; last against first 37, 29, 31 (Small, Std, Op). Aurora: falls at steps 6->7 (22), 16->17 (6), 32->33 (28), 42->43 (21);
last page against pages 1-6: 64-66, against 7-42: 2-28; pages 43-48 against 1-6: 42-49. ArchesWeather last against first: 4.
- Aurora's falls are at its two shrinking and two enlarging stages (A.1.2). End of stage 1 is added back after the last enlarging and joined on again at the very end (Beylich et al. 2026, arXiv:2610.24110, Fig. 2, for code v1.8.0, the version used here).
- ArchesWeather shrinks once, enlarges once, and has one such copy, but it goes in before the last four steps, which rework it (A.1.3). In Aurora half of the final page's channels are the copy itself. That this explains 4 against 65 is our inference.
- With translators (Fig. 7; trained to map each step to the last): lowest kept score GraphCast 92, 86, 84; Aurora about 58; ArchesWeather about 7. None exists for AIFS.

**Behaviour** (Craig et al. 2026, arXiv:2605.23778): AI models' forecast errors, 2021-2025, rise and fall together more than with physics models'. A confounder they name: the AIs all start from the same analysis. They argue it doesn't explain the 5-day result.
Small disturbances fail to grow, largely whatever the design (Selz & Craig 2026, as cited in the paper; not read by us).

## Where the paper disagrees with itself, or needs care

- Text: GraphCast's scores across steps stay "above approximately 0.45". Fig. 6's colour bars go down to about 0.37, 0.29 and 0.31. We use the figure and say "about 30".
- Text: the summer dip in the midlatitudes "arises in the Northern Hemisphere". True for ArchesWeather and AIFS pairs. But Aurora's big dip (with GraphCast Small, both bands together, 73 in April, 43 in July†) is
  barely there in either half alone (north 77 -> 70, south 77 -> 75†). It probably comes from how the two halves relate (our inference). The hemispheres alone don't explain its size. So the July short uses AIFS - GraphCast, north only, never Aurora.
- The spin doesn't remove fixed things that vary with longitude (land, mountains). The paper bounds this as small, except for ArchesWeather.
- Similar pictures are not shown to cause similar errors: the paper raises it and leaves it for later.
- "Learned" is not "true": the study can't separate "that's how weather works" from "they had the same textbook". That framing is ours.
- Reasons for the July dip (big storms, small storms) are our guess: say so.
- The south shows no dip in its own summer, which counts against that guess: say that too.
- Zero means "didn't beat the globe test", not "nothing in common". Small turns (from 2 degrees) still overlap real weather, so the test is strict.
- The globe test is adapted from Groeger et al. 2026 (arXiv:2602.14486); the turn is the new part.
- A score out of 100 is not a percentage of anything.
- The team's own earlier, uncorrected score for GraphCast - Aurora was above 73 (Craig et al., single places through a year): a different setup, so don't compare it with the 10-13 here.

## Wording rules

"Representation / latent" = "notebook", "page", "picture"; "null calibration" = "the globe test"; "untrained" = "blank", "hasn't learned anything"; "skip connection" = "a copy handed across"; "CKA", "latent", "embedding", "architecture", "null": not in narration.
Ours, not the paper's: the notebooks, the logbooks, London over Winnipeg, the flipbook, the music boxes.

## The set (Dec 26, 2026)

| piece | question | one experiment |
|---|---|---|
| `videos/six` | Do AI weather forecasters picture the weather in the same way? | six characters, each with its own invented handwriting |
| `videos/globe` | How do you tell real agreement from the easy kind? | a pause where the viewer guesses the number |
| `videos/flipbook` | What happens to the weather inside an AI, step by step? | the whole video is a flipbook |
| `pods/episode` | How would you find out if two strangers had seen the same sky? | a tune against itself, in step and then slid along |
| `shorts/*` | one idea each, two per video | |

Voice for all: `bella-nicole-heart`.

## Published where

YouTube: scheduled on The AIGS Pod, Dec 26, 2026. Times are Eastern. Long videos and shorts all go out at 5 PM, clear of the inference and owl sets, which overlap this one.

| date | piece | link |
|---|---|---|
| Dec 30 | `videos/six`, Six AIs, One Sky | https://youtu.be/g7NUT8iFL0Y |
| Dec 31 | `shorts/sky-notebooks` | https://youtube.com/shorts/0Imt_39YR8A |
| Dec 31 | `shorts/sky-july` | https://youtube.com/shorts/Gm_5F8JeNho |
| Jan 2 | `videos/globe`, The Spinning Globe Test | https://youtu.be/pWHVtxl-ufY |
| Jan 3 | `shorts/sky-98` | https://youtube.com/shorts/_sXks-gRcrI |
| Jan 3 | `shorts/sky-friday` | https://youtube.com/shorts/uHb1fXhDbGg |
| Jan 5 | `videos/flipbook`, The Last Page Looks Like the First | https://youtu.be/sdAbKextlHQ |
| Jan 6 | `shorts/sky-redraw` | https://youtube.com/shorts/RmUEyHw_A2M |
| Jan 6 | `shorts/sky-copy` | https://youtube.com/shorts/lTiOJTU8dtk |

Episode 41, "Do six weather AIs see the same sky?" (cover: The Two Logbooks): https://archive.org/details/sky-pod, in the feed Jan 1, 2027, 8:30 AM. Its release branch is built on episode 40's, so if 39 or 40 changes, rebuild it.
To do: each short's Related video, once its long video is public.

## Reviews

Cold read of all ten scripts by Claude Sonnet and fact-check by Claude Opus, both applied (Dec 25, 2026). GPT (codex, Astra, medium) then reviewed the second build of all ten (whole soundtrack, a frame every 1.5 to 2 s), and Gemini (agy, Neon,
medium) the long pieces; their claims were checked against the paper. Taken: what still matches after a spin is *mostly* the easy part, and zero means no better than a lucky spin, not nothing in common;
"what they really share, they learned" got its "most of"; the final page is drawn as strips, since the copy is half the numbers in every place, not half the Earth; that the copy explains Aurora's last page is said
as a maybe; ArchesWeather is named as the exception; the poles and tropics are allowed for, not left out; ERA5 counts back from 2015, where most of the training stops. Not done: any listening by a person.
