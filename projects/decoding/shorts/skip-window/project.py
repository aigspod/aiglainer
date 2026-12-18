"""decoding short: skip-window (9:16). Build with: make P=decoding/shorts/skip-window
Native vertical scenes in ../skipshorts.py; the long video is ../../videos/skip. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[1:1] = [_S, os.path.join(_S, '..', 'videos', 'skip'), os.path.join(_S, '..', 'videos')]     # skipshorts, look + skipkit, decokit
from look import THEME, BACKGROUND

KIND = 'short'
SCENE_MODULES = ['skipshorts']
HUD = 'decoding'
CITE = 'beylich et al. · arxiv 2610.24110'
OUTPUT_NAME = 'decoding_short_skip_window.mp4'
TITLE = 'Forecasting With No Teamwork'
MUSIC = dict(style='dawn', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (5-minute video): LINK_SKIP

One spot, two pictures of the sky, a clock, a calendar and an address. An AI with its middle skipped has about that much to go on, and it still makes a forecast.

From "Interpretability of AI weather models via intermediate decoding" (Matthias Beylich, Kirsten I. Tempest, Tobias Selz, George C. Craig; October 2026, a preprint), arXiv:2610.24110. https://arxiv.org/abs/2610.24110
An unofficial explainer, not produced by the authors.
{voice}• The observer and the glass machine are our pictures of the authors' suggestion (Section 3c); they say it "may" explain the result. "Skipped" keeps the model's first and last parts, with a small trained translator in between that works on one place at a time.
• The globes are redrawn from the paper's Fig. 6: GraphCast, height of the 500 hPa level (read it as pressure high up), valid 12:00 UTC on 10 March 2020, as a change over six hours. Average pattern match with the full forecast: 0.82 over 48 forecasts in 2020.

#AI #weather #forecast #machinelearning #shorts
"""
