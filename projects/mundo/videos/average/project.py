"""The Average Day That Never Happened (mundo topic: Delefosse, Tavernier et al., arXiv:2611.30868v1). Bella's video: why the safest guess is
a day that never happens, and what to give instead. Shared drawing in ../mundokit.py. An aigs pod extra: see projects/mundo/AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # videos/: mundokit.py
from margin_notes import NOTES

HUD = 'mundo  ·  an explainer'
OUTPUT_NAME = 'the_average_day_that_never_happened.mp4'
TITLE = 'The Average Day That Never Happened'

CHAPTERS = ['The trap', 'Too calm', 'Many answers', 'Honest?']
STEPS = ['the trap', 'too calm', 'many answers', 'honest?']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}
SCENE_MODULES = ['scenes']

from averagelook import THEME, BACKGROUND
MUSIC = dict(style='velours', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Many', arp_until='Payoff')

CHAPTER_TITLES = {
    'ColdOpen': 'Morning or evening?', 'Title': 'The Average Day That Never Happened', 'Graded': 'Why AI plays it safe', 'Record': 'Only the averages kept (Fig. 3)',
    'Calm': 'Always too calm (Eq. 7)', 'Many': 'Roll the dice, roll again', 'Ocean': 'Inland and ocean (Fig. 16)', 'Nervous': 'Or too jumpy',
    'Honest': 'Is the fan wide enough? (Table 3)', 'Loses': 'It doesn\'t always win', 'Payoff': 'Ask for many days', 'End': 'A question to think about',
}

DESCRIPTION = """The Average Day That Never Happened. A motion-graphics explainer of "MUNDO: a multiresolution generative framework for temporal downscaling".

A storm came through in the morning, or maybe in the evening. Your safest single guess is a bit of both, and that day never happened. Many AIs fall into this trap. A team in Paris built one that gives you many possible days instead, and we look at how honest they are.

Paper: Aymeric Delefosse, Manon Tavernier (equal contribution), Julie Keisler, Anastase Charantonis, Dominique Béréziat. MUNDO: a multiresolution generative framework for temporal downscaling. arXiv:2611.30868v1 (November 2026; a preprint). https://arxiv.org/abs/2611.30868
Code: https://github.com/dataymeric/mundo

Chapters
{chapters}

Notes
• The weather record is ERA5, a reconstruction that blends a model with observations: Europe at 0.25 degrees, seven surface variables, hourly. Training 1979-2015; 96 test days from 2019-2022; 24 versions each; one training run. Averages are kept for every spot on the map.
• The AI also gets the neighbouring days' averages, the hour and day of year, and fixed maps such as height and land or sea (Appendix C.3).
• "Error" is CRPS, a score that rewards being close and also being spread out enough.
• The morning-or-evening storm is our example. The toy world is Lorenz-96, 36 numbers on a ring that weather scientists use for testing. Its curves are redrawn from the paper's Fig. 3; the average of the sixteen drawn versions is our calculation.
• "Too calm by exactly the part the record leaves open" is Eq. 7, for the guess that minimizes squared error, on average over cases.
• Too jumpy: with snapshots kept, the rival (flow matching) scores 1.74 on jumpiness and this AI 1.00, where 1 is ideal (Table 2). The score averages square roots of step-to-step changes.
• Width of the fan: spread against error on the weather with daily averages kept (Table 3), 0.79 for the step-by-step version, 0.48 and 0.55 for the rivals; 1 is ideal.
• Where it loses: with averages kept, flow matching has the lowest CRPS in all six chaotic Lorenz-96 settings (Tables 2, 14, 15).
• Temperature: air two metres up at 47.5N 8E and 55N 15W, averaged over the test days (Fig. 16).
• The authors say they used generative AI tools for software, drafting, editing and figures. Our voice and script are made with AI tools, including Claude.
• Reviews: we checked the paper's numbers and asked AI tools (GPT-6.3 Astra, Gemini 4 Neon, Claude Sonnet) to critique the paper or the script.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'velours'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
