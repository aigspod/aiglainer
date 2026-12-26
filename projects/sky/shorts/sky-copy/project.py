"""sky short: sky-copy (9:16). Build with: make P=sky/shorts/sky-copy
Native vertical scenes in ../flipshorts.py; the long video is ../../videos/flipbook. An aigs pod extra: see ../../AGENTS.md."""
import os, runpy, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_V = os.path.join(_S, '..', 'videos', 'flipbook')
_G = os.path.join(_S, '..', 'videos', 'globe')                          # skykit
_O = os.path.join(_S, '..', '..', 'owl', 'videos', 'numbers')           # owlkit
_N = os.path.join(_S, '..', '..', 'inference', 'videos', 'note')        # inkkit
sys.path[1:1] = [_S, _V, _G, _O, _N]
_long = runpy.run_path(os.path.join(_V, 'project.py'))
THEME, BACKGROUND = _long['THEME'], _long['BACKGROUND']

KIND = 'short'
SCENE_MODULES = ['flipshorts']
HUD = 'sky'
CITE = 'tempest et al. · arxiv 2612.30599'
MUSIC = dict(style='berceuse', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'sky_short_copy.mp4'
TITLE = 'The Copy From Page Six'
DESCRIPTION = """▶ The full story (5-minute video): LINK_FLIPBOOK

An AI takes 48 steps to work out one forecast. Its last page looks a lot like its first. Page six is why.

From "Representational Similarity Across AI Weather Models" (Tempest, Beylich, Peralt and Craig, LMU Munich, December 2026, a preprint). https://arxiv.org/abs/2612.30599
An unofficial explainer, not produced by the authors.
{voice}• Measured: Fig. 6, Aurora; the route of the copy: Beylich et al. 2026, arXiv:2610.24110, Fig. 2. One measure of similarity (CKA), out of 100, after taking out what any two weather maps share.
• Maps: ERA5, contains modified Copernicus Climate Change Service information, 2020. The other drawings are ours.

#AI #weather #science #shorts
"""
