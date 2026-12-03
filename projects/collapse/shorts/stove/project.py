"""collapse short: stove (9:16). Build with: make P=collapse/shorts/stove
Native vertical scenes in ../collapseshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: collapseshorts.py

KIND = 'short'
SCENE_MODULES = ['collapseshorts']
HUD = 'causal collapse'
CITE = 'barnes, howard & mckinnon · arxiv 2612.03601'
OUTPUT_NAME = 'collapse_short_stove.mp4'
TITLE = 'Right forecast, wrong answer'
MUSIC = dict(style='analog', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (N-minute video): LONG_VIDEO_URL

A roaring stove, a cool room, and a window you can't see. Why the most accurate guess about what comes next can be the wrong answer to what happens if you turn the dial.

From "Causal collapse in autoregressive AI emulators of the coupled Earth system" (Elizabeth A. Barnes, Lucas Howard, Karen A. McKinnon; 2026 preprint, not yet peer reviewed), arXiv:2612.03601. https://arxiv.org/abs/2612.03601
An unofficial explainer, not produced by the authors.
{voice}• The room, stove and window are our analogy for the paper's second route to causal collapse (omitted-variable bias, Sec. 3.4.2). The standard one-snapshot model keeps 34% of the true one-step response (Fig. 7). In the real Earth the hidden part could push the other way (Sec. 4.4).

#AI #climate #machinelearning #causality #shorts
"""
