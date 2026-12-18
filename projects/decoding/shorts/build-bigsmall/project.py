"""decoding short: build-bigsmall (9:16). Build with: make P=decoding/shorts/build-bigsmall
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
OUTPUT_NAME = 'decoding_short_bigsmall.mp4'
TITLE = 'This AI Paints Weather Big First'
DESCRIPTION = """▶ The full story (5-minute video): LINK_BUILD

A weather AI builds its forecast in sixteen stages. The early ones make broad changes, and the late ones make small ones.

From "Interpretability of AI weather models via intermediate decoding" (Matthias Beylich, Kirsten I. Tempest, Tobias Selz, George C. Craig; October 2026, a preprint), arXiv:2610.24110. https://arxiv.org/abs/2610.24110
An unofficial explainer, not produced by the authors.
{voice}• The AI is Google DeepMind's GraphCast. Correction maps redrawn from the paper's Fig. 7 (pressure about five kilometres up, stages 1, 2, 14 and 15, one forecast on 10 March 2020). The paper gives up to about 300 m2/s2 for the first stages and about 40 for the late ones.
• Pattern sizes: the paper's Fig. 8, turned into kilometres by us (half a wavelength at the equator).
• Not a strict rule: some sharp edges in the surface wind show up in the first stages already. The painter is our picture.

#AI #weather #machinelearning #science #shorts
"""
