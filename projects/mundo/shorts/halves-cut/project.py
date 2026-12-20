"""mundo short: halves-cut (9:16). Build with: make P=mundo/shorts/halves-cut
Native vertical scenes in ../halvesshorts.py; the long video is ../../videos/halves. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[1:1] = [_S, os.path.join(_S, '..', 'videos', 'halves'), os.path.join(_S, '..', 'videos')]     # halvesshorts, halveslook, mundokit
from halveslook import THEME, BACKGROUND

KIND = 'short'
SCENE_MODULES = ['halvesshorts']
HUD = 'mundo'
CITE = 'delefosse, tavernier et al. · arxiv 2611.30868'
MUSIC = dict(style='dawn', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'mundo_short_cut.mp4'
TITLE = 'How an AI Splits a Day'
DESCRIPTION = """▶ The full story (5-minute video): LINK_HALVES

One day's rain, a few extra weather clues, and twenty-four hours to fill in. This AI doesn't guess them all at once. It splits the day in half, and keeps going.

From "MUNDO: a multiresolution generative framework for temporal downscaling" (Aymeric Delefosse, Manon Tavernier, Julie Keisler, Anastase Charantonis, Dominique Béréziat; November 2026, a preprint), arXiv:2611.30868. https://arxiv.org/abs/2611.30868
An unofficial explainer, not produced by the authors.
{voice}• The tank and its day are invented. The splits (2, 2, 2, then 3) are the paper's (Table 1), with one network for each.
• The paper also tests a version that does the day in one go; the long video compares them.

#AI #weather #machinelearning #science #shorts
"""
