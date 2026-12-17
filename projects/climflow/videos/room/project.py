"""This AI Can't See the Ocean (working name "room"; climflow topic: Zhang, Huang, Frazzetto, Camps-Valls, Tang, Kurths, "From
Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models", arXiv:2612.24319v1). The
audit as a detective story in one visual world: a briefing room of forty-six delegates (our picture). Drawing code in
roomkit.py. An aigs pod extra: see projects/climflow/AGENTS.md."""
from margin_notes import NOTES

HUD = 'climflow  ·  an explainer'
TITLE = "This AI Can't See the Ocean"
OUTPUT_NAME = 'this_ai_cant_see_the_ocean.mp4'

CHAPTERS = ['The claim', 'The room', 'The checks', 'Three suspects', 'Verdict']
STEPS = ['the claim', 'the room', 'the suspects', 'the verdict']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (1,), 3: (2,), 4: (3,)}

SCENE_MODULES = ['scenes']

MUSIC = dict(style='nuit', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='SuspectOcean', arp_until='Verdict')

CHAPTER_TITLES = {
    'ColdOpen': 'Cold open: nudge the Amazon, Tibet moves', 'Title': "This AI can't see the ocean",
    'Linked': 'Far apart, linked: teleconnections', 'TwoCopies': 'Two copies, one edit (Fig. 4)',
    'TheRoom': 'How it reads the world: the briefing room', 'TheirChecks': 'Their own checks (Fig. 2)',
    'SuspectOcean': 'Suspect one: the ocean isn’t in the room', 'SuspectNotebook': 'Suspect two: a one-way notebook',
    'SuspectYardstick': 'Suspect three: the missing yardstick', 'Verdict': 'Verdict: a list of leads',
    'Questions': 'Questions to think about', 'End': 'Takeaway',
}

DESCRIPTION = """This AI can't see the ocean. A motion-graphics explainer.

An AI forecaster is handed the world's land records with one small edit, a slightly greener Amazon, and its forecast for next month changes far away, as far as the Tibetan Plateau. Has it found how the planet is wired, or is it showing how it thinks? We picture the forecaster as a briefing room of forty-six delegates passing a notebook down a row, look at the authors' own checks, and line up three suspects: the ocean that isn't in the room, a notebook that goes one way, and the missing yardstick. Verdict: a list of leads, not a map of the wiring.

Paper: Kexuan Zhang, Feini Huang, Paolo Frazzetto, Gustau Camps-Valls, Yang Tang, Juergen Kurths. From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models. arXiv:2612.24319v1 (December 2026; AAAI 2027). https://arxiv.org/abs/2612.24319

Chapters
{chapters}

Notes
• The briefing room, delegates, folders, notebook and seatings are our picture, not the paper's. In the paper: the delegates are the 46 IPCC AR6 land regions; the notebook is a selective state-space model (Mamba) scanning the regions in sequence; the two seatings are node orders from a distance graph and from an annual-mean moisture-transport graph (UTrack), most connected first; a gate blends the two branches (Eq. 4-11). Seat positions of named regions are illustrative.
• The forecaster reads monthly ERA5 and leaf-area anomalies (1981-2021) and predicts next month's 2 m temperature and vapour-pressure deficit ("air dryness") anomalies. Test years 2017-2021. "About nine-tenths": average R² 0.892, best rival in Table 1 FairGP 0.829. Trained with the order reversed: 0.701 (Table 2).
• The nudge: half a training-period standard deviation added to every month of the input window; forecast changes averaged over the test windows (Eq. 12-14). Cold-open map: Fig. 4 left (Amazon leaf area to temperature); each map has its own colour scale.
• Their checks: randomizing the selective state-space weights (no retraining) raised the error about five-fold and largely removed the long-range patterns, though the randomized map puts a large response on one region (Fig. 2, App. G; their "sanity check"); joint nudges of correlated inputs kept 94-96% of the top regions while response strength changed by about a third (App. I); against lagged correlation and PCMCI, the four reported comparisons agree partly, "modest" overall in the authors' words (App. J).
• Our reading, not the paper's: the ocean as a possible shared driver (the model has no ocean input; the paper links some patterns to ENSO-related pathways); the one-way scan possibly shaping the arrows' direction (App. E: later regions "read a state already conditioned on the most connected regions"; the transport branch also mixes regions before its scan, Eq. 8). The paper compares orders for forecast skill only. The code repository held only a README when we checked (December 17, 2026).
• Not in the paper: a persistence baseline (copy this month's anomaly). The trend and monthly normal were computed over 1981-2021, including the test years (App. M); all models shared that protocol.
• Reviews: we checked the paper's numbers and asked AI tools (Gemini 4 Neon, GPT-6.2 Sol) to critique the script. The closing questions are ours.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'nuit'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
