"""MUNDO (Delefosse, Tavernier et al., arXiv:2611.30868): a single-host audio episode (an aigs pod extra; see the topic's AGENTS.md).
Script in episode.py; build with: make P=mundo/pods/episode"""
KIND = 'podcast'
TITLE = 'The Missing Hours'
OUTPUT_NAME = 'Mundo_pod.mp3'
SHOW = 'mundo · an explainer'     # ID3 album; an extra must not use the pod's show name
ARTIST = 'mahf708'
SUMMARY = ('MUNDO: a multiresolution generative framework for temporal downscaling (Delefosse, Tavernier, Keisler, Charantonis, Béréziat): much of what we '
           'know about weather is kept as one number a day. An AI writes the hours back, many times over, and every version agrees with that number. '
           'An unofficial explainer.')
BED = 0                     # talk on silence; music only in the theme, stings and outro
MUSIC = dict(style='silencia', duck_db=9, duck_ramp=1.2)

DESCRIPTION = """The Missing Hours. An unofficial explainer of "MUNDO: a multiresolution generative framework for temporal downscaling".

Somewhere, a weather keeper empties the rain gauge each morning and writes down one number. Eleven millimeters. But was it drizzle all day, or one wild hour? Climate simulations do the same on a huge scale: they often save one average per day, and the hours are gone. A team in Paris built an AI that writes the hours back. It doesn't give one answer. It gives many, and every one agrees with the number that was kept. Along the way: why the safest guess is a day that never happened, rain that falls upwards, whether to write a day in one go or split it in half, and what "exact" does and doesn't promise.

Paper: Aymeric Delefosse, Manon Tavernier (equal contribution), Julie Keisler, Anastase Charantonis, Dominique Béréziat. MUNDO: a multiresolution generative framework for temporal downscaling. arXiv:2611.30868v1 (November 2026; a preprint). https://arxiv.org/abs/2611.30868
Code: https://github.com/dataymeric/mundo

Chapters
{chapters}

A question to think about
{questions}

Notes
• The keeper, the notebook and the writer are our picture, not the paper's. So is the morning-or-evening storm.
• The record: ERA5, a reconstruction of past weather that blends a model with observations, over Europe (25°W-45°E, 35-72°N, 0.25°), seven surface variables, hourly. Training 1979-2015; 96 test windows from 2019-2022; 24 versions each; one training run (Section 4.1, Appendix C.3). Averages are kept for every spot on the map. The AI also gets the neighbouring days' averages, the hour and the day of year, and fixed maps such as height and land or sea.
• "Too calm by exactly the part that the notebook leaves open": Section 3.3, Eq. 7. It holds for the guess that minimizes squared error, on average over cases.
• "Give and take": every version is a plain reconstruction plus changes that average to zero (Eq. 9). The splitter has this built in; the one-go version and the learned rivals were corrected after sampling. In tests it holds to about 1 part in 10,000 of a typical variation.
• Rain below zero: 27.9% of hourly values for the splitter, 23.9% for the one-go version, 17-21% for several rivals (none for one), starting from daily averages, before the fix (Table 16, Appendix B.3).
• Error means CRPS, a score that rewards being close and also being spread out enough. Daily averages over Europe, Table 3: splitter 0.0961, one-go 0.1089, the better flow-based rival 0.1376.
• The splitter divides a day by 2, 2, 2, then 3 (Table 1). On the weather it has four networks and four times the parameters, so the paper can't separate the splitting from the size (Appendix C.4).
• The fluid: simulated Navier-Stokes flow, 32 steps, averages kept (Fig. 7, Table 8). One level to five: CRPS 0.0129 to 0.0159 (+23%), average coverage error 0.095 to 0.020. Total network size was kept close to the five-level version's. Across all the fluid settings with averages kept, coverage was better with splitting in 23 of 44.
• Spread compared with error on the weather (1 is ideal): splitter 0.79, one-go 0.75, rivals 0.48 and 0.55 (Table 3, daily averages).
• The toy world is Lorenz-96. With averages kept, flow matching had the lowest CRPS in all six chaotic settings (Tables 2, 14, 15).
• Inland and ocean: air temperature two metres up at 47.5°N 8°E and 55°N 15°W, averaged over the test days (Fig. 16).
• Splitting rain while keeping its total is an old idea in hydrology; the paper reviews it (Appendix A.1).
• The authors say they used generative AI tools for software, drafting, editing and figures. The host's voice and this script were made with AI tools, including Anthropic's Claude.
• Reviews: we checked the paper's numbers and asked AI tools (GPT-6.3 Astra, Gemini 4 Neon, Claude Sonnet) to critique the paper or this script.
{voice}• An unofficial summary, not produced by the authors.
"""
