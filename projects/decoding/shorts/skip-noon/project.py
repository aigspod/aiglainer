"""decoding short: skip-noon (9:16). Build with: make P=decoding/shorts/skip-noon
Native vertical scenes in ../skipshorts.py; the long video is ../../videos/skip. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[1:1] = [_S, os.path.join(_S, '..', 'videos', 'skip'), os.path.join(_S, '..', 'videos')]     # skipshorts, look + skipkit, decokit
from look import THEME, BACKGROUND

KIND = 'short'
SCENE_MODULES = ['skipshorts']
HUD = 'decoding'
CITE = 'beylich et al. · arxiv 2610.24110'
OUTPUT_NAME = 'decoding_short_skip_noon.mp4'
TITLE = "It Knows Where It's Morning"
MUSIC = dict(style='dawn', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (5-minute video): LINK_SKIP

This AI forecasts the temperature in sixteen stages of work. Skip all sixteen, and Africa still warms up on time.

From "Interpretability of AI weather models via intermediate decoding" (Matthias Beylich, Kirsten I. Tempest, Tobias Selz, George C. Craig; October 2026, a preprint), arXiv:2610.24110. https://arxiv.org/abs/2610.24110
An unofficial explainer, not produced by the authors.
{voice}• The globes are redrawn from the paper's Fig. 6: GraphCast's forecast of temperature two metres up, valid 12:00 UTC on 10 March 2020, as a change over six hours. "Skipped" keeps the model's first part (reads the map) and last part (draws the map), with a small trained translator in between.
• Match of the two change maps: 0.94, averaged over 48 forecasts in 2020, for GraphCast. Two other AIs scored 0.45 and 0.46 (Section 3c). GraphCast is told the incoming sunlight.

#AI #weather #forecast #machinelearning #shorts
"""
