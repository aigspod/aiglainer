"""mistic short: dial-random (9:16). Build with: make P=mistic/shorts/dial-random
Native vertical scenes in ../dialshorts.py; the long video is ../../videos/dial. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: dialshorts.py

KIND = 'short'
SCENE_MODULES = ['dialshorts']
HUD = 'mistic'
CITE = 'bommer et al. · arxiv 2612.16160'
OUTPUT_NAME = 'mistic_short_random.mp4'
TITLE = 'Would Any Push Fool This AI?'
MUSIC = dict(style='analog', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (5-minute video): LINK_DIAL

Nudge the numbers inside an AI weather model, and its ocean warms. But would any nudge do? Two checks from the paper.

From "Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives" (Philine L. Bommer, Marlene Kretschmer, Anna Hedstroem, Emma Kasteleyn, Ana Lucic, Fiona Spuler, Fanny Lehmann, Marina M.-C. Hoehne; December 2026, preprint under review), arXiv:2612.16160. https://arxiv.org/abs/2612.16160
An unofficial explainer, not produced by the authors.
{voice}• Random directions of the same strength moved the patch by at most 0.009 °C, against 1.53 °C for the recipe, both at a third of the strongest push (App. C5).
• Painting +3 °C onto the input ended 0.17 °C cooler than the untouched forecast (App. C6). That was one change at the start, not a nudge at all twenty steps.
• The sliders and the two maps in the last scene are our illustrations.

#AI #weather #ElNino #shorts
"""
