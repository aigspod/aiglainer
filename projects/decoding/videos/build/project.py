"""Watch This AI Build a Forecast (decoding topic: Beylich et al., arXiv:2610.24110v1). Bella's video: a journey down through
GraphCast's sixteen stages. Drawing helpers in buildkit.py (also used by the build-* shorts) and ../decokit.py. An aigs pod extra: see
projects/decoding/AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # videos/: decokit.py
from margin_notes import NOTES

HUD = 'decoding  ·  an explainer'
OUTPUT_NAME = 'watch_this_ai_build_a_forecast.mp4'
TITLE = 'Watch This AI Build a Forecast'

CHAPTERS = ['The stages', 'The translator', 'The forecast, growing', 'Big, then fine']
STEPS = ['the stages', 'the translator', 'the forecast', 'big, then fine']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}
SCENE_MODULES = ['scenes']

from buildlook import THEME, BACKGROUND
MUSIC = dict(style='cascade', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Stages', arp_until='Payoff')

CHAPTER_TITLES = {
    'ColdOpen': 'What is your forecast so far?', 'Title': 'Watch This AI Build a Forecast', 'Stages': 'Sixteen stages',
    'Shorthand': 'Why you can\'t just read it (Fig. 3)', 'Translator': 'A translator for every stage', 'Hero': 'Watch it build (Fig. 6)',
    'Score': 'How good is a half-finished forecast? (Fig. 5)', 'Strokes': 'What each stage changes (Fig. 7)',
    'Painter': 'Big shapes, then the fine brush (Fig. 8)', 'Caution': 'One caution', 'Payoff': 'What a half-finished forecast looks like',
    'End': 'A question to think about',
}

DESCRIPTION = """Watch This AI Build a Forecast. A motion-graphics explainer of "Interpretability of AI weather models via intermediate decoding".

Google DeepMind's GraphCast turns today's weather into a forecast in sixteen stages, and all you would find in between is numbers. A team in Munich trained a small translator for each stage, so the AI's own map maker can draw the forecast before it is finished. Even before the first stage it is already a weather map: big patterns first, fine detail later.

Paper: Matthias Beylich, Kirsten I. Tempest, Tobias Selz, George C. Craig. Interpretability of AI weather models via intermediate decoding. arXiv:2610.24110v1 (October 2026; a preprint submitted to an American Meteorological Society journal). https://arxiv.org/abs/2610.24110
Code: https://github.com/MatthiasBey/intermediate-decoding

Chapters
{chapters}

Notes
• The maps are redrawn from the paper's figures: we turned their colours back into values. They show the change from the latest input weather, for one forecast valid at 12 UTC on 10 March 2020. "Air pressure, high up" is the 500 hPa geopotential, the height of a pressure surface about five kilometres up.
• The first map (no stages) and the finished one come from Fig. 6. The steps between them are our own blend, big shapes first; they are not decoded stages.
• The first map uses a trained translator but none of the sixteen stages. Some of its skill may belong to the translator.
• GraphCast reads the weather at two times, now and six hours earlier.
• The inner number is GraphCast's latent channel 95 (Fig. 3), with and without the translators. The authors chose it as a middling example: some drift more, some less.
• Error left, against a forecast of no change (Fig. 5d, read from the figure, mean of 48 forecasts in 2020): 500 hPa height 0.33 before the first stage, 0.06 at stage eight, 0.01 at the end; 500 hPa humidity 0.67, 0.42, 0.11. These are squared errors.
• Corrections (Fig. 7): the paper gives up to about 300 m2/s2 in the first stages and about 40 in the late ones, for 500 hPa geopotential.
• Pattern size (Fig. 8): mean wavenumber 13 for the first map and 71 for the last correction. In kilometres: half a wavelength at the equator, our arithmetic.
• Sharp edges that show up early: the authors point to fronts south of Greenland and Iceland in the surface wind corrections.
• The translators learned from 2020 forecasts, and the test days are from 2020 too.
• The painter, the glass panes and the drifting numbers are our picture, not the paper's.
• The authors used Claude Code for parts of their analysis and plotting code, and Claude for text suggestions. Our voice and script are made with AI tools, including Claude.
• Reviews: we checked the paper's numbers and asked AI tools (Gemini 4 Neon, GPT-6.2 Sol, GitHub Copilot) to critique the paper or the script.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'cascade'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
