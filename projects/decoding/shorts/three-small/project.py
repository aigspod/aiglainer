"""decoding short: three-small (9:16). Build with: make P=decoding/shorts/three-small
Native vertical scenes in ../threeshorts.py; the long video is ../../videos/three. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[1:1] = [_S, os.path.join(_S, '..', 'videos', 'three'), os.path.join(_S, '..', 'videos')]     # threeshorts, look + threekit, decokit
from look import THEME

KIND = 'short'
SCENE_MODULES = ['threeshorts']
HUD = 'decoding'
CITE = 'beylich et al. · arxiv 2610.24110'
OUTPUT_NAME = 'decoding_short_small.mp4'
TITLE = 'The Small AI Forecasts Like Giants'
MUSIC = dict(style='velours', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (5-minute video): LINK_THREE

An AI weather forecaster trained with roughly a hundredth of the computer power of two famous ones. Looked into stage by stage, it works in much the same order: big shapes first, finer detail at the end.

From "Interpretability of AI weather models via intermediate decoding" (Matthias Beylich and colleagues; October 2026, a preprint), arXiv:2610.24110. https://arxiv.org/abs/2610.24110
An unofficial explainer, not produced by the authors.
{voice}• The small AI is ArchesWeather-M (89 million weights, 1.5-degree map, a day ahead); the other two are GraphCast and Aurora (0.25-degree maps, six hours ahead). Training took 5 A100-days against 896 TPU-days and 600 A100-days (Sec. 2a).
• Pattern sizes: the average wavenumber of each stage's change in pressure about five kilometres up (Fig. 8). The patterns themselves are our drawing. The error curve is ArchesWeather's own loss (Fig. 5c), read from the figure.
• Each half-finished forecast is read out through a small trained translator.

#AI #weather #machinelearning #shorts
"""
