"""This AI Imagines the Missing Hours (mundo topic: Delefosse, Tavernier et al., arXiv:2611.30868v1). Bella's video: from one flat map of a day's rain
to twenty-four hours that match it. Shared drawing in ../mundokit.py. An aigs pod extra: see projects/mundo/AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # videos/: mundokit.py
from margin_notes import NOTES

HUD = 'mundo  ·  an explainer'
OUTPUT_NAME = 'this_ai_imagines_the_missing_hours.mp4'
TITLE = 'This AI Imagines the Missing Hours'

CHAPTERS = ['The lost hours', 'The rule', 'The hours, imagined', 'How good?']
STEPS = ['the lost hours', 'the rule', 'the hours', 'how good?']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}
SCENE_MODULES = ['scenes']

from daylook import THEME, BACKGROUND
MUSIC = dict(style='nuit', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Rule', arp_until='Payoff')

CHAPTER_TITLES = {
    'ColdOpen': 'A whole day in one map', 'Title': 'This AI Imagines the Missing Hours', 'Why': 'Why throw hours away?', 'Glasses': 'Same water, different days',
    'Rule': 'Whatever you give, you take', 'Hero': 'Watch the hours come back (Fig. 6)', 'Compare': 'Next to what really happened', 'Negative': 'Less than no rain',
    'Score': 'How good is it? (Tables 3, 13)', 'Caution': 'Matching isn\'t being right', 'Payoff': 'Many days that could have been it', 'End': 'A question to think about',
}

DESCRIPTION = """This AI Imagines the Missing Hours. A motion-graphics explainer of "MUNDO: a multiresolution generative framework for temporal downscaling".

Climate simulations often save just one average per day, and the hours are gone. A team in Paris built an AI that writes them back. It doesn't give one answer. It gives many different days, and every one averages back to the map that was kept.

Paper: Aymeric Delefosse, Manon Tavernier (equal contribution), Julie Keisler, Anastase Charantonis, Dominique Béréziat. MUNDO: a multiresolution generative framework for temporal downscaling. arXiv:2611.30868v1 (November 2026; a preprint). https://arxiv.org/abs/2611.30868
Code: https://github.com/dataymeric/mundo

Chapters
{chapters}

Notes
• The weather record is ERA5, a reconstruction that blends a model with observations: Europe at 0.25 degrees, seven surface variables, hourly. Training 1979-2015; 96 test days from 2019-2022; 24 versions each; one training run. Averages are kept for every spot on the map.
• The AI also gets the neighbouring days' averages, the hour and day of year, and fixed maps such as height and land or sea (Appendix C.3).
• "Error" is CRPS, a score that rewards being close and also being spread out enough.
• Rain maps are redrawn from the paper's Fig. 6: we turned their colours back into values (the colour scale stops near 0.95 mm per hour). The paper shows hours 00, 06, 12, 18 and 23 UTC; the motion between them is our own blend. Falling drops and glasses of water are our picture. The two imagined days come from the step-by-step model.
• "Whatever goes in has to come out": every version is a plain reconstruction plus changes that average to zero (Eq. 9). In tests it holds to about 1 part in 10,000 of a typical variation.
• Rain below zero: 27.9% of hourly values before the fix (Table 16, Appendix B.3). The fix lowers every hour by the same amount, cuts at zero, and repeats until the average fits.
• Error, daily averages kept (Table 3): this AI 0.0961, best rival AI 0.1376 (30% is our arithmetic), smoothest curve 0.1841. This is the larger, step-by-step version, with four networks. The single network version scored 0.1089. The rivals were also made to match the record.
• Time per version, as the authors measured it: 0.5 s against about 3.2 s for the two flow-based rivals (Table 13).
• A hundred years is 876,600 hours or 36,525 days: our arithmetic.
• The authors say they used generative AI tools for software, drafting, editing and figures. Our voice and script are made with AI tools, including Claude.
• Reviews: we checked the paper's numbers and asked AI tools (GPT-6.3 Astra, Gemini 4 Neon, Claude Sonnet) to critique the paper or the script.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'nuit'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
