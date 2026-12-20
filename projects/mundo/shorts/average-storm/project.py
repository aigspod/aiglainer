"""mundo short: average-storm (9:16). Build with: make P=mundo/shorts/average-storm
Native vertical scenes in ../averageshorts.py; the long video is ../../videos/average. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[1:1] = [_S, os.path.join(_S, '..', 'videos', 'average'), os.path.join(_S, '..', 'videos')]     # averageshorts, averagelook, mundokit
from averagelook import THEME, BACKGROUND

KIND = 'short'
SCENE_MODULES = ['averageshorts']
HUD = 'mundo'
CITE = 'delefosse, tavernier et al. · arxiv 2611.30868'
MUSIC = dict(style='velours', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'mundo_short_storm.mp4'
TITLE = 'The Safest Guess Never Happened'
DESCRIPTION = """▶ The full story (5-minute video): LINK_AVERAGE

A storm came in the morning, or in the evening. Your safest single guess is a bit of both, and that's the one day that didn't happen. Many AIs make the same mistake.

From "MUNDO: a multiresolution generative framework for temporal downscaling" (Aymeric Delefosse, Manon Tavernier, Julie Keisler, Anastase Charantonis, Dominique Béréziat; November 2026, a preprint), arXiv:2611.30868. https://arxiv.org/abs/2611.30868
An unofficial explainer, not produced by the authors.
{voice}• The storm is our example. The many days at the end are drawn by us too; the AI is MUNDO, from the paper below.
• "Safest" means the smallest squared error, on average (Section 3.3).

#AI #weather #machinelearning #science #shorts
"""
