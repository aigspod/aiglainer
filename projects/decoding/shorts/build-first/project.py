"""decoding short: build-first (9:16). Build with: make P=decoding/shorts/build-first
Native vertical scenes in ../buildshorts.py; the long video is ../../videos/build. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[1:1] = [_S, os.path.join(_S, '..', 'videos', 'build'), os.path.join(_S, '..', 'videos')]     # buildshorts, buildkit, decokit
from buildlook import THEME, BACKGROUND

KIND = 'short'
SCENE_MODULES = ['buildshorts']
HUD = 'decoding'
CITE = 'beylich et al. · arxiv 2610.24110'
MUSIC = dict(style='cascade', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'decoding_short_first.mp4'
TITLE = 'A Forecast, Half Finished'
DESCRIPTION = """▶ The full story (5-minute video): LINK_BUILD

Scientists stopped a weather AI partway through and asked for its forecast so far. With a translator, it was already a weather map.

From "Interpretability of AI weather models via intermediate decoding" (Matthias Beylich, Kirsten I. Tempest, Tobias Selz, George C. Craig; October 2026, a preprint), arXiv:2610.24110. https://arxiv.org/abs/2610.24110
An unofficial explainer, not produced by the authors.
{voice}• The AI is Google DeepMind's GraphCast. Maps redrawn from the paper's Figs. 3 and 6: the change in pressure, about five kilometres up, for one forecast on 10 March 2020.
• The first and the finished maps come from the paper; the steps between are our own blend. The drifting numbers are our picture.
• The translators are trained, so a map shows what they can read at that point, not what the AI "thinks".

#AI #weather #machinelearning #science #shorts
"""
