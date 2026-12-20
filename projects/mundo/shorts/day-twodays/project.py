"""mundo short: day-twodays (9:16). Build with: make P=mundo/shorts/day-twodays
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
OUTPUT_NAME = 'mundo_short_twodays.mp4'
TITLE = 'One Map, Two Different Days'
DESCRIPTION = """▶ The full story (5-minute video): LINK_DAY

A day of rain over Europe, kept as a single average map. An AI imagines hours that fit it, then rolls the dice and imagines another day.

From "MUNDO: a multiresolution generative framework for temporal downscaling" (Aymeric Delefosse, Manon Tavernier, Julie Keisler, Anastase Charantonis, Dominique Béréziat; November 2026, a preprint), arXiv:2611.30868. https://arxiv.org/abs/2611.30868
An unofficial explainer, not produced by the authors.
{voice}• Maps redrawn from the paper's Fig. 6. Shown hours: 00, 06, 12, 18, 23 UTC; motion between them is our blend, and the falling drops are our picture.
• The AI also gets six other weather averages, the neighbouring days' averages, the date and the landscape.

#AI #weather #machinelearning #science #shorts
"""
