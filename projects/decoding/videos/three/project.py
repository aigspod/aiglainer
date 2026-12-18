"""Three AIs, One Way to Forecast (decoding topic: Beylich et al., arXiv:2610.24110v1). Bella's video: three very different weather AIs,
looked into halfway, side by side. Drawing in threekit.py (also used by the three-* shorts). An aigs pod extra: see
projects/decoding/AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # videos/: decokit.py
from margin_notes import NOTES
from look import THEME

HUD = 'decoding'
OUTPUT_NAME = 'three_ais_one_way_to_forecast.mp4'
TITLE = 'Three AIs, One Way to Forecast'

CHAPTERS = ['How they’re built', 'The way in', 'Alike', 'The wind rule', 'Careful']
STEPS = ['how they’re built', 'the way in', 'alike', 'the wind rule', 'careful']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,), 4: (4,)}

SCENE_MODULES = ['scenes']
BACKGROUND = dict(glow=.5, vignette=.5, grain=.6, frame=False)

MUSIC = dict(style='velours', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='BigFirst', arp_until='End')

CHAPTER_TITLES = {
    'ColdOpen': 'Three AIs, one planet', 'Title': 'Three AIs, One Way to Forecast', 'Net': 'GraphCast: a net', 'Funnel': 'Aurora: a funnel',
    'Small': 'ArchesWeather: a small one', 'WayIn': 'Looking in halfway', 'BigFirst': 'Big shapes first (Fig. 8)',
    'Draining': 'Pressure before moisture (Fig. 5)', 'WindRule': 'Why wind goes around', 'Balance': 'Do the AIs follow the rule? (Fig. 10)',
    'Caution': 'What it doesn’t show', 'End': 'A question to think about',
}

DESCRIPTION = """Three AIs, One Way to Forecast. A motion-graphics explainer of "Interpretability of AI weather models via intermediate decoding".

Three AI weather forecasters, built in very different ways: a net wrapped round the globe, a funnel that squeezes the map and opens it again, and a small one trained with about a hundredth of the computing. Scientists found a way to look inside all three partway through the work. The big shapes come first, the pressure comes before the moisture, and the winds already fit the pressure. Are they alike because of how we build AIs, or because of how weather works?

Paper: Matthias Beylich, Kirsten I. Tempest, Tobias Selz, George C. Craig. Interpretability of AI weather models via intermediate decoding. arXiv:2610.24110v1 (October 2026; a preprint). https://arxiv.org/abs/2610.24110
Code: https://github.com/MatthiasBey/intermediate-decoding

Chapters
{chapters}

Notes
• The maps on the globes are redrawn from the paper's Fig. 6: the change from the latest input weather, for one forecast valid at 12 UTC on 10 March 2020. Red rises, blue falls. ArchesWeather has its own colour scale (a 24-hour step; the other two take 6 hours). Where a globe "fills in", the first and last maps are the paper's and the steps between are our blend.
• The net, the funnel, the swirling wind, the patterns in the portholes and the glasses are our pictures. Aurora's map sizes are to scale (Fig. 2). The real GraphCast net has 40,962 points; we drew 642.
• Built: GraphCast 16 blocks, 36.7 million weights; Aurora 48 blocks, 1.3 billion; ArchesWeather-M 32 blocks, 89 million, at 1.5 degrees against 0.25. Training took 896 TPU-days, 600 A100-days and 5 A100-days: "roughly two orders of magnitude" less for the small one (Sec. 2a). GraphCast is told how much sunlight arrives; none of the three has the equations of motion built in.
• The translators are trained maps (a matrix and an offset, one per stage, the same at every place). So a half-finished map is the best this readout gets at that stage, not a literal thought. They were trained on 2020, and the tests are from 2020 too.
• Size of patterns: the average wavenumber of each stage's change at 500 hPa (about five kilometres up), from Fig. 8: 13 to 71, 27 to 107 and 12 to 25. In kilometres, half a wave is about 20,000 divided by that number (our arithmetic). The starting point is the map made with none of the stages.
• Error left: squared error divided by that of a forecast that nothing will change (Fig. 5). Halfway through GraphCast (block 8 of 16): sea-level pressure 0.07, 500 hPa humidity 0.42, read from the figure. The error falls at nearly every stage, not every one.
• The wind rule is geostrophic balance: away from the equator, the push from pressure and the effect of the turning Earth nearly cancel for large, slow patterns well above the ground. Fig. 10 compares the leftover wind with the balanced wind: 0.2 or less for large patterns (ArchesWeather starts near 0.3), and for small ones 0.72 to 0.55, 0.81 to 0.54 and 0.68 to 0.48, against 0.56 in the ERA5 record. Smoother maps look more balanced, which may be why the small model lands below.
• All three learned from ERA5, a record of past weather that already follows the rule (our caution). The authors describe a shared inner representation as a possibility.
• The authors used Claude Code for parts of their code and Claude for text suggestions. Our voice and script were made with AI tools, including Claude. Reviews: we checked the numbers and asked Gemini 4 Neon, GPT-6.2 Sol and GitHub Copilot to critique the paper or the script.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'velours'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
