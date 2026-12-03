"""collapse short: worse (9:16). Build with: make P=collapse/shorts/worse
Native vertical scenes in ../collapseshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: collapseshorts.py

KIND = 'short'
SCENE_MODULES = ['collapseshorts']
HUD = 'causal collapse'
CITE = 'barnes, howard & mckinnon · arxiv 2612.03601'
OUTPUT_NAME = 'collapse_short_worse.mp4'
TITLE = 'Better forecaster, worse experimenter'
MUSIC = dict(style='encore', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (N-minute video): LONG_VIDEO_URL

Give an AI a second snapshot of the air and its typical forecast error drops by more than half. Its response to a nudge of the ocean drops too, from about a third of the right answer to about a ninth.

From "Causal collapse in autoregressive AI emulators of the coupled Earth system" (Elizabeth A. Barnes, Lucas Howard, Karen A. McKinnon; 2026 preprint, not yet peer reviewed), arXiv:2612.03601. https://arxiv.org/abs/2612.03601
An unofficial explainer, not produced by the authors.
{voice}• One-step mean squared error (% of the air's variance) 3.07 to 0.56, 5.5 times lower, so the typical (root) error is about 2.3 times lower (Table S5, Fig. 5; the root is our arithmetic); share of the true one-step response kept 34.0% to 11.5% (Fig. 7, Table 1), averages of three training runs. The planet drawing is an illustration.

#AI #climate #machinelearning #causality #shorts
"""
