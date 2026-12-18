"""MISTIC (Bommer et al., "Can we intervene in a Deep Learning Weather Prediction Model?"): a single-host audio episode (an aigs
pod extra; see the topic's AGENTS.md). Script in episode.py; build with: make P=mistic/pods/episode"""
KIND = 'podcast'
TITLE = 'The Five-Day El Niño'
OUTPUT_NAME = 'Mistic_pod.mp3'
SHOW = 'mistic · an explainer'     # ID3 album; an extra must not use the pod's show name
ARTIST = 'mahf708'
SUMMARY = ('Can we intervene in a Deep Learning Weather Prediction Model? (Bommer, Kretschmer, Hedström, Kasteleyn, Lucic, Spuler, '
           'Lehmann, Höhne): reach inside an AI weather model, push one idea, and watch an El Niño appear in five days. Then try '
           'the same trick on hurricanes, and it fails. What does the push really tell us? An unofficial explainer.')
BED = 0                     # talk on silence; music only in the theme, stings and outro
MUSIC = dict(style='silencia', duck_db=9, duck_ramp=1.2)

DESCRIPTION = """The Five-Day El Niño. An unofficial explainer of "Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives" (the MISTIC toolkit).

The real Pacific took months to build this year's El Niño. Inside an AI weather model, scientists made one in five days, by reaching into the network and pushing on one idea at every step. Moisture, winds and air pressure across the tropics shifted too, in a pattern much like the real thing. Then they tried the same approach on the AI's too-gentle hurricanes, and it made almost no difference. We picture the inside of the model as an orchestra seated like a map, follow both experiments, and use the failure to ask a question about the success: when the air changed along with the ocean, had the machine worked that out, or had the push changed the air directly?

Paper: Philine L. Bommer, Marlene Kretschmer, Anna Hedstroem, Emma Kasteleyn, Ana Lucic, Fiona Spuler, Fanny Lehmann, Marina M.-C. Hoehne. Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives. arXiv:2612.16160v2 (December 2026; a preprint, submitted to JGR: Machine Learning and Computation, under review). https://arxiv.org/abs/2612.16160
Code: https://github.com/philine-bommer/mistic

Chapters
{chapters}

A question to think about
{questions}

Notes
• The orchestra, the listener, the slips and the coach are our picture, not the paper's. In the paper: the players are the 132.7 million activations (259,200 map cells by level, 512 channels) at one block near the end of Microsoft's Aurora; the listener is a linear probe (ridge regression); the slips are "vanilla additive steering"; the coach is Probe-LoRA, a low-rank adapter. The seating is real: Aurora keeps its activations on a latitude-longitude grid with one surface level and three levels of air.
• This year's El Niño: NOAA's Oceanic Niño Index was 2.73 °C for September-November 2026, the highest in its table (from 1950; 2.59 in November-January 2015-16). On NOAA's newer relative index it is not a record. NOAA's December 10, 2026 outlook expects a peak in the next month or two. Read December 17, 2026.
• The probe learned Aurora's own five-day forecast temperature in the Niño 3.4 box (5°S-5°N, 170-120°W), from 331 start dates; on 112 held-out dates its error was 0.41-0.47 K depending on the stage (Table 1).
• The push: the same direction at every one of 20 six-hour steps. Average change over the five days about 4.6 °C (Table 1); by day five 8.3 to 8.7 °C (App. C3). The observed El Niño average in the same box is 1.35 °C (Table C6), so about six times, by our arithmetic. The 75-of-75 reversal used a push calibrated to 3 °C (Fig. 5b, Table C3).
• Pattern scores (day five, tropical Pacific, against observed El Niño days): moisture 0.88, sea-level pressure 0.94, surface temperature 0.89, east-west wind 0.79. Toward La Niña: moisture 0.75, pressure 0.71, clouds about zero (Table C7). These correlations ignore size, as the authors say. Outside the tropics, 2 of 2 regions matched for El Niño and 1 of 2 for La Niña. Height and wind at upper levels matched weakly (Table C8).
• Checks: random pushes moved the box by at most 0.009 °C, against 1.53 °C for the probe direction at the same strength (App. C5). Warming the input surface by 3 °C ended 0.17 °C cooler (App. C6).
• Hurricanes (tropical cyclones in six ocean basins; Aurora version 1.0, while the El Niño half uses version 1.5): simple push 0.00 pooled at 24 hours (one basin, the eastern Pacific, improved by 0.16; others got worse); trained patch 0.24 at 24 hours and 0.16 at five days (Table D2). The same patch from a random start: 0.27 against 0.21 at 24 hours and 0.23 against 0.15 at five days in the matched comparison (Table D7; the paper gives 0.24 and 0.21 for the same patch in two tables).
• Simple statistics: linear model output statistics scored 0.24-0.42 outside the South Indian Ocean, where it failed (-0.02, against 0.10 for the patch); clearly ahead of the patch in the North Atlantic and western North Pacific, no clear difference elsewhere (Table D9). Pressure fell in 71-86% of forecast steps where the patch raised the peak wind by at least 0.5 m/s, depending on the basin (Table D9).
• Satellite radar (127 images): peak error 12.0 to 10.2 m/s; map correlation 0.77 to 0.58 (Section 4.3).
• Our reading, not the paper's: that the push may carry the answer with it. A ridge probe's direction is a weighted blend of the network's states on the training days; at the main stage 38% of its squared weight sits on the surface level and 62% on the three air levels (App. B1). Air is three of the four levels, so the recipe leans toward the surface, yet most of the push still lands on the air. Pushes at all nine stages gave pattern scores of 0.57-0.71 averaged over twelve variables (Table C3).
• Small mismatches in the preprint: the text and captions swap Hurricanes Florence and Grace (Figs. 7 and 8), and the main text says the model relaxes back after the push stops while App. C3 and Fig. C4 show the change staying. We followed the appendix.
• "Golden Gate Claude" was a 24-hour public demo by Anthropic in May 2024. The host's voice and this script were made with AI tools, including Anthropic's Claude.
• Reviews: we checked the paper's numbers and asked AI tools (Gemini 4 Neon, GPT-6.2 Sol, GitHub Copilot) to critique the paper and this script. The closing question is ours.
{voice}• An unofficial summary, not produced by the authors.
"""
