"""sky short: sky-friday (9:16). Build with: make P=sky/shorts/sky-friday
Native vertical scenes in ../globeshorts.py; the long video is ../../videos/globe. An aigs pod extra: see ../../AGENTS.md."""
import os, runpy, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_V = os.path.join(_S, '..', 'videos', 'globe')
_G = os.path.join(_S, '..', 'videos', 'globe')                          # skykit
_O = os.path.join(_S, '..', '..', 'owl', 'videos', 'numbers')           # owlkit
_N = os.path.join(_S, '..', '..', 'inference', 'videos', 'note')        # inkkit
sys.path[1:1] = [_S, _V, _G, _O, _N]
_long = runpy.run_path(os.path.join(_V, 'project.py'))
THEME, BACKGROUND = _long['THEME'], _long['BACKGROUND']

KIND = 'short'
SCENE_MODULES = ['globeshorts']
HUD = 'sky'
CITE = 'tempest et al. · arxiv 2612.30599'
MUSIC = dict(style='nuit', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'sky_short_friday.mp4'
TITLE = 'By Wednesday, Friday’s Weather Is Mostly Gone'
DESCRIPTION = """▶ The full story (5-minute video): LINK_GLOBE

One AI’s picture of Friday’s weather, compared with its own picture a day later, two days later, five days later.

From "Representational Similarity Across AI Weather Models" (Tempest, Beylich, Peralt and Craig, LMU Munich, December 2026, a preprint). https://arxiv.org/abs/2612.30599
An unofficial explainer, not produced by the authors.
{voice}• Measured: Fig. 3, GraphCast Standard, starting 3 July 2020, 12 UTC. The maps are real weather for those days (ERA5). One measure of similarity (CKA), out of 100, after taking out what any two weather maps share.
• Maps: ERA5, contains modified Copernicus Climate Change Service information, 2020. The other drawings are ours.

#AI #weather #science #shorts
"""
