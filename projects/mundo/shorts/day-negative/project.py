"""mundo short: day-negative (9:16). Build with: make P=mundo/shorts/day-negative
Native vertical scenes in ../dayshorts.py; the long video is ../../videos/day. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[1:1] = [_S, os.path.join(_S, '..', 'videos', 'day'), os.path.join(_S, '..', 'videos')]     # dayshorts, daylook, mundokit
from daylook import THEME, BACKGROUND

KIND = 'short'
SCENE_MODULES = ['dayshorts']
HUD = 'mundo'
CITE = 'delefosse, tavernier et al. · arxiv 2611.30868'
MUSIC = dict(style='nuit', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'mundo_short_negative.mp4'
TITLE = 'This AI Made Negative Rain'
DESCRIPTION = """▶ The full story (5-minute video): LINK_DAY

An AI fills in the hours of a rainy day by giving water to some hours and taking it from others. Then some hours ended up with less than no rain.

From "MUNDO: a multiresolution generative framework for temporal downscaling" (Aymeric Delefosse, Manon Tavernier, Julie Keisler, Anastase Charantonis, Dominique Béréziat; November 2026, a preprint), arXiv:2611.30868. https://arxiv.org/abs/2611.30868
An unofficial explainer, not produced by the authors.
{voice}• Before the fix, 27.9% of its hourly rain values were below zero, starting from daily averages (Table 16). Several rivals: 17 to 21%; one produced none.
• The glasses are our picture. The fix is in the paper's Appendix B.3.

#AI #weather #machinelearning #science #shorts
"""
