"""Does the Amazon Move Tibet's Weather? (climflow topic: Zhang et al., "From Prediction to Discovery: Learning Climate
Teleconnections with Graph-Guided State Space Models", arXiv:2612.24319v1). Michael's video: the experiment (two copies of the
past), the paper's maps (Figs. 2 and 4 as crops), the relay, their checks, the ocean that isn't in the forecaster. Shared
drawing code in cfkit.py (also used by the poke-* shorts). An aigs pod extra: see projects/climflow/AGENTS.md."""
from margin_notes import NOTES

HUD = 'climflow  ·  an explainer'
OUTPUT_NAME = 'does_the_amazon_move_tibet.mp4'
TITLE = "Does the Amazon Move Tibet's Weather?"

CHAPTERS = ['The question', 'The experiment', 'Their checks', 'The catch', 'Verdict']
STEPS = ['the forecaster', 'the edit', 'the checks', 'the catch']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}

SCENE_MODULES = ['scenes']

MUSIC = dict(style='daylight', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='TwoCopies', arp_until='Ocean')

CHAPTER_TITLES = {
    'ColdOpen': 'Cold open: the Amazon and the Tibetan Plateau', 'Title': "Does the Amazon Move Tibet's Weather?",
    'FarApart': 'Far apart, linked: teleconnections', 'Forecaster': 'The forecaster', 'TwoCopies': 'The experiment: two copies',
    'AmazonMap': 'Edit the Amazon (Fig. 4)', 'Relay': 'A relay through Central Africa? (Fig. 4)', 'Checks': 'Their checks (Fig. 2)',
    'Ocean': 'The catch: no ocean', 'Verdict': 'Verdict', 'Questions': 'Questions to think about', 'End': 'The paper',
}

DESCRIPTION = """Does the Amazon Move Tibet's Weather? A motion-graphics explainer of "From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models" (ClimFlow).

Could a change in the Amazon rainforest change temperatures on the Tibetan Plateau, about fifteen thousand kilometres away? You can't dry out a rainforest to find out, and records only show places moving together. So the authors trained an AI to forecast next month across 46 land regions, then made two copies of the recent records, edited the Amazon in one, and compared the forecasts. We follow that experiment through the paper's own maps, a possible relay through Central Africa, the authors' checks, and the catch: the forecaster never sees the ocean.

Paper: Kexuan Zhang, Feini Huang, Paolo Frazzetto, Gustau Camps-Valls, Yang Tang, Juergen Kurths. From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models. arXiv:2612.24319v1 (December 2026; AAAI 2027). https://arxiv.org/abs/2612.24319

Chapters
{chapters}

Notes
• The region tiles, the record cards, the forecaster box and the sketched arrows are our pictures (illustrations), not data. The tiles sit at rough centroids of the 46 IPCC AR6 land regions the paper uses.
• The forecaster (ClimFlow): monthly ERA5 records and GIMMS leaf area, 1981-2021, as departures from normal; trained on 1981-2009, scored on 2017-2021; forecasts next month's 2 m temperature and vapour-pressure deficit ("air dryness"). Two reading orders: a selective state-space model (Mamba) scans the regions in an order from a distance graph and in one from a moisture-transport graph (UTrack), most connected first. No ocean inputs.
• "About nine-tenths": R² 0.884 (temperature) and 0.900 (dryness); the best of the models they tested against, FairGP (a graph transformer), 0.829 and 0.830 (Table 1). The trend and the monthly normal were computed over the full 1981-2021 record, including the test years (App. M). No "carry this month forward" baseline is reported.
• The edit: half a training-period standard deviation added to one variable in one region, in every month of the input window; the forecast change is averaged over the test windows (Eq. 12-14).
• Fig. 4 left: Amazon leaf-area edit, next-month temperature forecast (its own colour scale). The route through Central Africa is from Liu et al. 2023 (Nature Climate Change), whose authors include Juergen Kurths, also an author here. Fig. 4 right: in a separate run, Central Africa's leaf area was edited by the amount (searched over a bounded set; 0.5 of its own variability) that came closest to the local response from the Amazon run. The authors call it pathway consistency, not causal mediation.
• Fig. 2: Amazon precipitation edit, temperature forecast; (b) after randomizing the state-space weights. Each panel has its own colour scale; in (b) one region dominates. The "about five times larger" errors are from a separate test (Fig. 5, App. G: selective projections reset, temperature MAE 0.138 to about 0.81, dryness 0.183 to about 0.84).
• Observations (App. J): four reported comparisons (lagged correlation and PCMCI); the authors call the overall correspondence "modest".
• Our reading, not the paper's: the Amazon as a clue to the Pacific (the forecaster has no ocean inputs; the paper links some patterns to El Niño-related routes); the reading orders possibly shaping the arrows' direction (untested; the code repository held only a README when we checked on December 17, 2026).
• Reviews: we checked the paper's numbers and asked AI tools (Gemini 4 Neon, GPT-6.2 Sol) to critique the script. The closing questions are ours.
• Figs. 2 and 4 are shown as crops of the paper.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'daylight'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
