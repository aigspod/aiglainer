"""sky short: sky-july (9:16). Build with: make P=sky/shorts/sky-july
Native vertical scenes in ../sixshorts.py; the long video is ../../videos/six. An aigs pod extra: see ../../AGENTS.md."""
import os, runpy, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_V = os.path.join(_S, '..', 'videos', 'six')
_G = os.path.join(_S, '..', 'videos', 'globe')                          # skykit
_O = os.path.join(_S, '..', '..', 'owl', 'videos', 'numbers')           # owlkit
_N = os.path.join(_S, '..', '..', 'inference', 'videos', 'note')        # inkkit
sys.path[1:1] = [_S, _V, _G, _O, _N]
_long = runpy.run_path(os.path.join(_V, 'project.py'))
THEME, BACKGROUND = _long['THEME'], _long['BACKGROUND']

KIND = 'short'
SCENE_MODULES = ['sixshorts']
HUD = 'sky'
CITE = 'tempest et al. · arxiv 2612.30599'
MUSIC = dict(style='daylight', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'sky_short_july.mp4'
TITLE = 'In July, These AIs Drift Apart'
DESCRIPTION = """▶ The full story (5-minute video): LINK_SIX

Over the whole world, the scores hardly change through the year. In one belt, across Europe, Canada and Russia, there is a dip in July. The reason is our guess, and there is something against it.

From "Representational Similarity Across AI Weather Models" (Tempest, Beylich, Peralt and Craig, LMU Munich, December 2026, a preprint). https://arxiv.org/abs/2612.30599
An unofficial explainer, not produced by the authors.
{voice}• Measured: Figs. 5 and 15 (40 to 60 degrees north and south), year 2020, AIFS-CRPS with GraphCast Standard. One measure of similarity (CKA), out of 100, after taking out what any two weather maps share.
• Maps: ERA5, contains modified Copernicus Climate Change Service information, 2020. The other drawings are ours.

#AI #weather #science #shorts
"""
