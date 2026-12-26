"""sky short: sky-redraw (9:16). Build with: make P=sky/shorts/sky-redraw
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
OUTPUT_NAME = 'sky_short_redraw.mp4'
TITLE = 'One AI Edits. One Redraws.'
DESCRIPTION = """▶ The full story (5-minute video): LINK_FLIPBOOK

Think of every step an AI takes as a page in a flipbook. One AI changes each page a little. The other one jumps.

From "Representational Similarity Across AI Weather Models" (Tempest, Beylich, Peralt and Craig, LMU Munich, December 2026, a preprint). https://arxiv.org/abs/2612.30599
An unofficial explainer, not produced by the authors.
{voice}• Measured: Fig. 6, GraphCast Standard and Aurora, read from the colours of its cells. One measure of similarity (CKA), out of 100, after taking out what any two weather maps share.
• Maps: ERA5, contains modified Copernicus Climate Change Service information, 2020. The other drawings are ours.

#AI #weather #science #shorts
"""
