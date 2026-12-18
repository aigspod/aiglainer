"""mistic short: dial-size (9:16). Build with: make P=mistic/shorts/dial-size
Native vertical scenes in ../dialshorts.py; the long video is ../../videos/dial. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: dialshorts.py

KIND = 'short'
SCENE_MODULES = ['dialshorts']
HUD = 'mistic'
CITE = 'bommer et al. · arxiv 2612.16160'
OUTPUT_NAME = 'mistic_short_size.mp4'
TITLE = 'El Niño, Six Times Too Big'
MUSIC = dict(style='analog', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (5-minute video): LINK_DIAL

Scientists reached inside an AI weather model and pushed its Pacific warm. It worked, and then some.

From "Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives" (Philine L. Bommer, Marlene Kretschmer, Anna Hedstroem, Emma Kasteleyn, Ana Lucic, Fiona Spuler, Fanny Lehmann, Marina M.-C. Hoehne; December 2026, preprint under review), arXiv:2612.16160. https://arxiv.org/abs/2612.16160
An unofficial explainer, not produced by the authors.
{voice}• Maps: the paper's Fig. 5c, d (a push calibrated to about 3 °C).
• Bars: the strongest push added 8.3 °C by day five, for forecasts that began in El Niño (App. C3); the observed El Niño average is 1.35 °C (Table C6). "About six times" is our arithmetic.

#AI #weather #ElNino #shorts
"""
