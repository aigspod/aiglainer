"""sky short: sky-98 (9:16). Build with: make P=sky/shorts/sky-98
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
OUTPUT_NAME = 'sky_short_98.mp4'
TITLE = 'They Know Nothing. They Score 98.'
DESCRIPTION = """▶ The full story (5-minute video): LINK_GLOBE

Two AIs that never learned a thing score 98 out of 100 for being alike inside. Spin one globe, and nothing is left.

From "Representational Similarity Across AI Weather Models" (Tempest, Beylich, Peralt and Craig, LMU Munich, December 2026, a preprint). https://arxiv.org/abs/2612.30599
An unofficial explainer, not produced by the authors.
{voice}• Measured: Figs. 13 and 25, GraphCast Small with GraphCast Standard, 1 June 2020. One measure of similarity (CKA), out of 100, after taking out what any two weather maps share.
• Maps: ERA5, contains modified Copernicus Climate Change Service information, 2020. The other drawings are ours.

#AI #weather #science #shorts
"""
