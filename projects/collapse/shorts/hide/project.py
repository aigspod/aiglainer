"""collapse short: hide (9:16), for the clinic video. Build with: make P=collapse/shorts/hide
Native vertical scenes in ../clinicshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: clinicshorts.py

KIND = 'short'
SOURCES = ['collapse/videos/stove', 'collapse/videos/clinic']
SCENE_MODULES = ['clinicshorts']
HUD = 'causal collapse'
CITE = 'barnes, howard & mckinnon · arxiv 2612.03601'
OUTPUT_NAME = 'collapse_short_hide.mp4'
TITLE = 'Hide the details, lose the answer'
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (N-minute video): LONG_VIDEO_URL

Blur what an AI can see of the air, and its answer to "what does the ocean do?" gets worse and worse.

From "Causal collapse in autoregressive AI emulators of the coupled Earth system" (Elizabeth A. Barnes, Lucas Howard, Karen A. McKinnon; 2026 preprint, not yet peer reviewed), arXiv:2612.03601. https://arxiv.org/abs/2612.03601
An unofficial explainer, not produced by the authors.
{voice}• Fig. 14, one-snapshot networks on a toy planet (the two-scale Lorenz-96 system): 102.6% of the true one-step response with nothing hidden, 34.0% with the air averaged in fours (both printed in the paper), about 80% in pairs and 20% in eights (read off the figure). A network that sees two snapshots keeps 86.5% even with nothing hidden. In the real Earth the effect could have a different size, or sign (Sec. 4.4).

#AI #climate #machinelearning #causality #shorts
"""
