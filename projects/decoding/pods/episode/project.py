"""Intermediate decoding (Beylich et al., arXiv:2610.24110): a single-host audio episode (an aigs pod extra; see the topic's AGENTS.md).
Script in episode.py; build with: make P=decoding/pods/episode"""
KIND = 'podcast'
TITLE = 'The Half-Finished Forecast'
OUTPUT_NAME = 'Decoding_pod.mp3'
SHOW = 'decoding · an explainer'     # ID3 album; an extra must not use the pod's show name
ARTIST = 'mahf708'
SUMMARY = ('Interpretability of AI weather models via intermediate decoding (Beylich, Tempest, Selz, Craig): stop an AI weather forecaster '
           'partway through its work and pull out the map it has so far. Big patterns come first, detail later. And if you skip the whole '
           'middle, there is still a forecast. An unofficial explainer.')
BED = 0                     # talk on silence; music only in the theme, stings and outro
MUSIC = dict(style='berceuse', duck_db=9, duck_ramp=1.2)

DESCRIPTION = """The Half-Finished Forecast. An unofficial explainer of "Interpretability of AI weather models via intermediate decoding".

AI now makes some of the best weather forecasts in the world, in steps nobody can read. The authors found a way to stop the machine partway and turn its half-finished numbers into a weather map. We picture its inside as a corridor of sixteen painters, passing one canvas from room to room, and walk down it: the rough picture that is there from the start, the big brushes and then the small ones, and what happens when you send all the painters home. Then two more machines, built very differently, and the old forecaster's test: do the wind and the pressure fit together?

Paper: Matthias Beylich, Kirsten I. Tempest, Tobias Selz, George C. Craig. Interpretability of AI weather models via intermediate decoding. arXiv:2610.24110v1 (October 2026; a preprint, submitted to a journal of the American Meteorological Society). https://arxiv.org/abs/2610.24110
Code: https://github.com/MatthiasBey/intermediate-decoding

Chapters
{chapters}

A question to think about
{questions}

Notes
• The corridor, the painters and the island are our picture, not the paper's. In the paper: the painters are the processor blocks (16 in GraphCast, 48 in Aurora, 32 in ArchesWeather); the people at the two ends are the encoder and the decoder; the canvas is the latent state; the translator is an affine map for each depth, the same at every place on the map (a "tuned lens", after Belrose et al. 2023).
• Scores are averages over 48 runs: the 10th of each month of 2020, at 00, 06, 12 and 18 UTC (Fig. 5). The map we describe is valid at 12 UTC on 10 March 2020.
• "Nearly every room": the last block of Aurora's first stage made the loss slightly worse, in all runs (Section 3b).
• "Halfway, humidity was still lagging far behind": in GraphCast, specific humidity at 500 hPa had about 42% of the do-nothing error left after block 8, against about 6% for the height of the 500 hPa surface and 11% at the end for humidity (our reading of Fig. 5d).
• Sizes: corrections to 500 hPa geopotential shrink from up to about 300 to about 40 m²/s² (Section 3d). The average wavenumber of the corrections rises from 13 to 71 in GraphCast; as half-wavelengths, about 1,500 km and 280 km (our arithmetic). For the near-surface east-west wind it rises from 50 to 69.
• The empty corridor: error relative to "nothing changes" of 30-70% for most variables in GraphCast, 50-85% in Aurora, 60-80% in ArchesWeather (Section 3b). Pattern match of the predicted changes with the full model's: 500 hPa geopotential 0.82, 0.61, 0.61; temperature at 2 m 0.94, 0.45, 0.46 (Section 3c). A trained translator is part of that readout.
• Balance: the ratio of ageostrophic to geostrophic wind at 500 hPa, outside 20°S-20°N. Large patterns (half a wave of about 1,000 km or more) start at 0.2 or less, except ArchesWeather, which starts near 0.3. Small patterns: about 0.72 to 0.55 in GraphCast, 0.81 to 0.54 in Aurora, 0.68 to 0.48 in ArchesWeather, against 0.56 in the ERA5 reanalysis (our reading of Fig. 10).
• Computing: 896 TPU-days for GraphCast, 600 A100-days for Aurora, 5 A100-days for ArchesWeather-M (Section 2a). Weights: 36.7 million, 1.3 billion, 89 million.
• The translators were trained on 2020 samples and evaluated on 48 forecasts from the same year; the paper doesn't say whether those days were kept apart. That is our caveat; so is the question of how much credit the translator deserves.
• The authors say they used Claude Code for parts of the analysis and plotting code, and Claude for text suggestions. The host's voice and this script were made with AI tools, including Anthropic's Claude.
• Reviews: we checked the paper's numbers and asked AI tools (Gemini 4 Neon, GPT-6.2 Sol, GitHub Copilot) to critique the paper and this script.
{voice}• An unofficial summary, not produced by the authors.
"""
