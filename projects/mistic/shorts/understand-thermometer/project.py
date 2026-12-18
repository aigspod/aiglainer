"""mistic short: understand-thermometer (9:16). Build with: make P=mistic/shorts/understand-thermometer
Native vertical scenes in ../understandshorts.py; the long video is ../../videos/understand. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[1:1] = [_S, os.path.join(_S, '..', 'videos', 'understand'), os.path.join(_S, '..', 'videos')]     # understandshorts, look, mistickit
from look import THEME, BACKGROUND

KIND = 'short'
SCENE_MODULES = ['understandshorts']
HUD = 'mistic'
CITE = 'bommer et al. · arxiv 2612.16160'
OUTPUT_NAME = 'mistic_short_thermometer.mp4'
TITLE = 'A Match to a Thermometer'
MUSIC = dict(style='encore', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (5-minute video): LINK_UNDERSTAND

Warm the Pacific on the map a weather AI starts from, and it shrugs it off. Push on the numbers inside it, and moisture and winds shift too.

From "Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives" (Philine L. Bommer and colleagues; December 2026, a preprint under review), arXiv:2612.16160. https://arxiv.org/abs/2612.16160
An unofficial explainer, not produced by the authors.
{voice}• Warming the input: +3 °C on the surface temperature of a central Pacific box (Niño 3.4), at the start only, with the air left as it was. The forecast came out 0.17 °C cooler (App. C6).
• The push inside was repeated at all 20 six-hour steps, so this is not a like-for-like comparison.
• The match, the thermometer and the orchestra are our pictures.

#AI #ElNino #weather #machinelearning #shorts
"""
