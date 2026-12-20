"""Watch This AI Split a Day (mundo topic: Delefosse, Tavernier et al., arXiv:2611.30868v1). Michael's video: one tank of water, cut
again and again, and what the cuts cost. Shared drawing in ../mundokit.py. An aigs pod extra: see projects/mundo/AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # videos/: mundokit.py
from margin_notes import NOTES

HUD = 'mundo  ·  an explainer'
OUTPUT_NAME = 'watch_this_ai_split_a_day.mp4'
TITLE = 'Watch This AI Split a Day'

CHAPTERS = ['The missing hours', 'The splits', 'The race', 'The fair test']
STEPS = ['the missing hours', 'the splits', 'the race', 'the fair test']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}
SCENE_MODULES = ['scenes']

from halveslook import THEME, BACKGROUND
MUSIC = dict(style='dawn', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Cut', arp_until='Payoff')

CHAPTER_TITLES = {
    'ColdOpen': 'A whole day in one tank', 'Title': 'Watch This AI Split a Day', 'Why': 'Where the hours went', 'Cut': 'The first split',
    'Cascade': 'Halves, quarters, hours', 'Promise': 'The promise', 'Race': 'All at once, or split by split? (Table 3)', 'Catch': 'The catch',
    'Fluid': 'A fairer race (Table 8)', 'Honest': 'Does it mean what it says?', 'Payoff': 'Big things first', 'End': 'A question to think about',
}

DESCRIPTION = """Watch This AI Split a Day. A motion-graphics explainer of "MUNDO: a multiresolution generative framework for temporal downscaling".

All you have is one number for a whole day. Should you guess all twenty-four hours at once, or split the day in half, and then split it again? This AI splits. Every split keeps the average, and the price of splitting isn't what you'd expect.

Paper: Aymeric Delefosse, Manon Tavernier (equal contribution), Julie Keisler, Anastase Charantonis, Dominique Béréziat. MUNDO: a multiresolution generative framework for temporal downscaling. arXiv:2611.30868v1 (November 2026; a preprint). https://arxiv.org/abs/2611.30868
Code: https://github.com/dataymeric/mundo

Chapters
{chapters}

Notes
• The weather record is ERA5, a reconstruction that blends a model with observations: Europe at 0.25 degrees, seven surface variables, hourly. Training 1979-2015; 96 test days from 2019-2022; 24 versions each; one training run. Averages are kept for every spot on the map.
• The AI also gets the neighbouring days' averages, the hour and day of year, and fixed maps such as height and land or sea (Appendix C.3).
• "Error" is CRPS, a score that rewards being close and also being spread out enough.
• The tank of water and its day are invented for this video. The split sizes (2, 2, 2, then 3) are the paper's (Table 1).
• The race on weather (Table 3, daily averages kept): one go 0.1089, splitter 0.0961. Jumpiness score, 1 is ideal: 1.19 and 1.01; it averages square roots of hour-to-hour changes. The splitter has four networks of 57.4 million parameters, the one-go version has one, and the authors say this can't separate splitting from size (Appendix C.4).
• The fairer race: simulated Navier-Stokes flow, 32 moments, averages kept, three runs, total network size kept close to the five-level version's (Fig. 7, Table 8). One level to five: CRPS 0.0129 to 0.0159 (+23%), average coverage error 0.095 to 0.020, spread-to-error ratio 0.53 to 0.70.
• It isn't a law: across the paper's fluid settings with averages kept, splitting improved coverage in 23 of 44.
• Splitting rain while keeping its total is an old idea in hydrology, which the paper reviews (Appendix A.1).
• The authors say they used generative AI tools for software, drafting, editing and figures. Our voice and script are made with AI tools, including Claude.
• Reviews: we checked the paper's numbers and asked AI tools (GPT-6.3 Astra, Gemini 4 Neon, Claude Sonnet) to critique the paper or the script.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'dawn'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
