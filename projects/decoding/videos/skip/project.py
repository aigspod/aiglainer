"""They Skipped This AI's Whole Middle (decoding topic: Beylich et al., arXiv:2610.24110v1). Michael's video: the encoder-decoder-only forecast,
as a puzzle and its explanation, with a cut-away glass machine (this piece's experiment). Drawing helpers in skipkit.py (also used by the
skip-* shorts). An aigs pod extra: see projects/decoding/AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # videos/: decokit.py
from margin_notes import NOTES

HUD = 'decoding  ·  an explainer'
OUTPUT_NAME = 'they_skipped_this_ais_whole_middle.mp4'
TITLE = "They Skipped This AI's Whole Middle"

CHAPTERS = ['The machine', 'What came out', 'How it can work', 'What the middle does']
STEPS = ['the machine', 'what came out', 'how it can work', 'the middle']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}
SCENE_MODULES = ['scenes']

from look import THEME, BACKGROUND

MUSIC = dict(style='dawn', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='Reveal', arp_until='End')

CHAPTER_TITLES = {
    'ColdOpen': 'Sixteen stages, skipped', 'Title': "They Skipped This AI's Whole Middle", 'Parts': 'Three parts: read, talk, draw',
    'Lazy': 'The laziest forecast', 'Reveal': 'What came out (Fig. 6)', 'Noon': 'Morning in Africa (Fig. 6)',
    'Window': 'One observer, no phone', 'Waves': "The weather's habits: waves and a tide", 'Glasses': 'What the middle is for (Fig. 5)',
    'Catch': 'The catch: a translator', 'End': 'A question to think about',
}

DESCRIPTION = """They Skipped This AI's Whole Middle. A motion-graphics explainer of "Interpretability of AI weather models via intermediate decoding".

An AI weather forecaster reads in the weather, works on it through sixteen stages, and draws the weather six hours later. Scientists skipped all sixteen stages. A forecast still came out, with many of the big patterns in nearly the same places as in the full forecast. How can a machine forecast when its places can't pass news to each other, and what is the long middle for?

Paper: Matthias Beylich, Kirsten I. Tempest, Tobias Selz, George C. Craig. Interpretability of AI weather models via intermediate decoding. arXiv:2610.24110v1 (October 2026; a preprint, submitted to a journal of the American Meteorological Society). https://arxiv.org/abs/2610.24110
Code: https://github.com/MatthiasBey/intermediate-decoding

Chapters
{chapters}

Notes
• The globes are redrawn from the paper's Fig. 6: we turned the figure's colours back into values. They show one GraphCast forecast (or, once, the change over the six hours before it), valid 12:00 UTC on 10 March 2020, as changes from the weather six hours earlier. Both maps in each pair share one colour scale.
• The glass machine, the observer and the glasses are our pictures. The web on the globe is a simplified version of GraphCast's mesh, which has 40,962 points and links of several lengths.
• "Skipped" means the paper's encoder-decoder-only forecast: the state before any of the 16 processor blocks, passed through a trained translator, then through the model's own decoder (Sections 2b, 3c).
• Pressure high up is, strictly, the height of the 500 hPa pressure level, about five and a half kilometres up: where that level rises, pressure at a fixed height rises. Pattern match of the two change maps, averaged over 48 runs in 2020: 0.82 for that height and 0.94 for temperature two metres up in GraphCast; 0.61 and 0.45 in Aurora; 0.61 and 0.46 in ArchesWeather (Section 3c). The score ignores size.
• GraphCast is given the incoming sunlight as an input; the authors see that as a likely reason for its good start on temperature.
• Why it can work (two input times, a small neighbourhood, place, hour and season) is the authors' suggestion, not a test.
• The glasses show squared error as a share of a "nothing changes" forecast, read from Fig. 5d: 500 hPa height 0.33 with no blocks and 0.01 after sixteen; humidity at the same level 0.67 and 0.11. For most variables the share left with no blocks was 30-70% in GraphCast, 50-85% in Aurora and 60-80% in ArchesWeather, which forecasts 24 hours ahead.
• The translator is an affine map, the same at every place. It was trained on forecasts from 2020, and the 48 test runs are also from 2020 (our caveat).
• The authors used Claude Code for parts of their analysis and plotting code, and Claude for text suggestions. Our script and voice are made with AI tools, including Anthropic's Claude.
• Reviews: we checked the paper's numbers and asked AI tools (Gemini 4 Neon, GPT-6.2 Sol, GitHub Copilot) to critique the paper and the script.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'dawn'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
