"""mundo short: halves-honest (9:16). Build with: make P=mundo/shorts/halves-honest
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
OUTPUT_NAME = 'mundo_short_honest.mp4'
TITLE = 'Is This AI Really 90% Sure?'
DESCRIPTION = """▶ The full story (5-minute video): LINK_HALVES

An AI says it's ninety percent sure. How would you check? Researchers did, on a swirling fluid, and the way it worked out its answer made a big difference.

From "MUNDO: a multiresolution generative framework for temporal downscaling" (Aymeric Delefosse, Manon Tavernier, Julie Keisler, Anastase Charantonis, Dominique Béréziat; November 2026, a preprint), arXiv:2611.30868. https://arxiv.org/abs/2611.30868
An unofficial explainer, not produced by the authors.
{voice}• Average coverage error over several confidence levels: 0.095 in one go, 0.020 with five levels (Table 8; simulated Navier-Stokes flow, averages kept, similar network sizes).
• The price: the five-level version's error score was 23% worse. With averages kept, across the paper's fluid settings, splitting improved coverage in 23 of 44.

#AI #weather #machinelearning #science #shorts
"""
