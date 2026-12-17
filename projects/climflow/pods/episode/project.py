"""ClimFlow (Zhang et al., "From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space
Models"): a single-host audio episode (an aigs pod extra; see the topic's AGENTS.md). Script in episode.py; build with:
make P=climflow/pods/episode"""
KIND = 'podcast'
TITLE = 'Poke the Forecaster'
OUTPUT_NAME = 'Climflow_pod.mp3'
SHOW = 'climflow · an explainer'     # ID3 album; an extra must not use the pod's show name
ARTIST = 'mahf708'
SUMMARY = ('From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models (Zhang, Huang, '
           'Frazzetto, Camps-Valls, Tang, Kurths): train an AI to forecast next month across the world\'s land, then edit one '
           'region\'s past and see what moves far away. Does that show how the planet is wired, or how the forecaster thinks? '
           'An unofficial explainer.')
BED = 0                     # talk on silence; music only in the theme, stings and outro
MUSIC = dict(style='cascade', duck_db=9, duck_ramp=1.2)

DESCRIPTION = """Poke the Forecaster. An unofficial explainer of "From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models" (ClimFlow).

Could a dry year in the Amazon change the temperature on the Tibetan Plateau? You can't dry out a rainforest to find out, and records only show places rising and falling together. So the authors trained an AI to forecast next month across the world's land, then edited one region's past, a little, and watched what moved far away. We run their experiment with you first (two copies of the past, one greener Amazon, and a possible relay through Central Africa), then open up the machine (a briefing room of forty-six delegates passing one notebook down a row), then line up three suspects: the ocean that isn't in the room, the reading order that could shape the arrows, and the missing yardstick. Verdict: a list of leads, not a map of the wiring.

Paper: Kexuan Zhang, Feini Huang, Paolo Frazzetto, Gustau Camps-Valls, Yang Tang, Juergen Kurths. From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models. arXiv:2612.24319v1 (December 2026; AAAI 2027). https://arxiv.org/abs/2612.24319

Chapters
{chapters}

Questions to think about
{questions}

Notes
• The briefing room, delegates, notebook and seating plans are our picture, not the paper's. In the paper: the 46 delegates are the IPCC AR6 land regions; the notebook is a selective state-space model (Mamba) scanning the regions in sequence; the two seatings are node orders from a distance graph and from a moisture-transport graph built from UTrack (12 monthly climatological maps), most-connected regions first ("weighted degree, hub-first"); the switch is an adaptive gate (Eq. 4-11).
• Data: monthly ERA5 (soil moisture in four layers, soil temperature, rain, solar radiation, past temperature and vapour-pressure deficit) and GIMMS leaf area index, 1981-2021, as anomalies. Trained on 1981-2009, tested on 2017-2021; forecasts next month's 2 m temperature and vapour-pressure deficit ("how dry the air is"). The ocean is not an input.
• "About nine-tenths": R² 0.884 (temperature) and 0.900 (dryness); best rival FairGP 0.829 and 0.830 (Table 1); mean absolute error about a quarter lower. Seating: random order 0.810, original order 0.809, hubs last 0.701, full model 0.892 (average R², Table 2).
• The nudge: add half a training-period standard deviation of one variable in one region to each month of the input window; average the resulting forecast change across the test windows (Eq. 12-14).
• The Amazon-Tibetan Plateau link is from Liu et al. 2023 (Nature Climate Change), whose authors include Juergen Kurths, also an author here. The relay (Fig. 4, App. K): the search picked the Central Africa nudge that came closest to matching the forecast change the Amazon nudge caused there (it picked 0.5 of Central Africa's own variability, the same multiplier as the default nudge); the authors call it pathway consistency, not causal mediation. It does not test blocking Central Africa.
• Their checks: resetting the selective state-space projections to random weights (without retraining) made the error about five times larger (smaller effects for other parameter groups) and largely erased the long-range patterns (App. G; they call it a sanity check, not physical validation); nudges from a quarter to a full standard deviation gave near-identical rankings (App. H); nudging correlated inputs together kept 94-96% of the top regions, though response strength changed by about a third on average (App. I); against observations, the two reported strength-rank correlations with lagged correlation were 0.64 and 0.61, and PCMCI link retrieval scored 3.7 and 3.0 times the link-prevalence baseline; the authors call the overall correspondence "modest" (App. J).
• Our reading, not the paper's: the missing ocean as a hidden common driver; the one-way scan possibly building in direction (the paper says later regions "read a state already conditioned on the most connected regions", App. E; the scan's direction isn't stated outright, and the code repository held only a README when we checked on December 17, 2026); a nearly proportional response keeps the rankings steady as the nudge changes. The authors tested other orders for forecast skill (Table 2) but did not compare the nudge maps across orders. The transport branch also mixes regions before its scan (Eq. 8), so the model as a whole is not strictly one-way.
• Not in the paper: a "next month as unusual as this month" baseline. Detrending and the monthly normal used the full 1981-2021 record, including the test years (App. M). In the authors' favour: all models shared the same protocol, and tuning used only the validation years. The study spans 1981-2021; the cited leaf-area product (GIMMS LAI4g) is titled 1982-2020.
• "Half a world away": about 15,000 km along the Earth's surface from the Amazon to the Tibetan Plateau (our estimate). The Amazon-Tibet link is "broadly" consistent with earlier studies (the paper's word).
• Reviews: we checked the paper's numbers and asked three AI tools (Gemini 4 Neon, GPT-6.2 Sol, and GitHub Copilot) to critique the paper and this script. The closing questions are ours.
{voice}• An unofficial summary, not produced by the authors.
"""
