"""mundo short: average-ocean (9:16). Build with: make P=mundo/shorts/average-ocean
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
OUTPUT_NAME = 'mundo_short_ocean.mp4'
TITLE = 'This AI Left the Ocean Alone'
DESCRIPTION = """▶ The full story (5-minute video): LINK_AVERAGE

Give an AI daily averages and ask for the hours. Inland it draws a cold night and a warm afternoon. Over the Atlantic it draws almost nothing, and that's right.

From "MUNDO: a multiresolution generative framework for temporal downscaling" (Aymeric Delefosse, Manon Tavernier, Julie Keisler, Anastase Charantonis, Dominique Béréziat; November 2026, a preprint), arXiv:2611.30868. https://arxiv.org/abs/2611.30868
An unofficial explainer, not produced by the authors.
{voice}• Air temperature two metres up at 47.5N 8E and 55N 15W, compared with each day's average, as a mean over the test days (Fig. 16). Both charts use the same scale.
• The AI also gets other weather averages, the neighbouring days, the date and the landscape.

#AI #weather #machinelearning #science #shorts
"""
