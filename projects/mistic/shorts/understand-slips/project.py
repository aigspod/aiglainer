"""mistic short: understand-slips (9:16). Build with: make P=mistic/shorts/understand-slips
Native vertical scenes in ../understandshorts.py; the long video is ../../videos/understand. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[1:1] = [_S, os.path.join(_S, '..', 'videos', 'understand'), os.path.join(_S, '..', 'videos')]     # understandshorts, look, mistickit
from look import THEME, BACKGROUND

KIND = 'short'
SCENE_MODULES = ['understandshorts']
HUD = 'mistic'
CITE = 'bommer et al. · arxiv 2612.16160'
OUTPUT_NAME = 'mistic_short_slips.mp4'
TITLE = 'Who Got the Slips?'
MUSIC = dict(style='encore', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (5-minute video): LINK_UNDERSTAND

Scientists pushed "El Niño" inside a weather AI, and moisture and winds shifted too. Did the AI work that out, or did the push reach the air directly?

From "Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives" (Philine L. Bommer and colleagues; December 2026, a preprint under review), arXiv:2612.16160. https://arxiv.org/abs/2612.16160
An unofficial explainer, not produced by the authors.
{voice}• The orchestra and the slips are our picture. Aurora's numbers at that stage sit on one surface level and three air levels; 38% of the squared probe weight, and so of the push, is on the surface level and 62% on the air levels (App. B1). The push leans toward the surface, and still most of it is in the air. That is a share of the push, not of its effect.
• The two explanations are our reading; the paper does not separate them.

#AI #ElNino #weather #machinelearning #shorts
"""
