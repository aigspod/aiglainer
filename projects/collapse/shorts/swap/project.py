"""collapse short: swap (9:16). Build with: make P=collapse/shorts/swap
Native vertical scenes in ../collapseshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: collapseshorts.py

KIND = 'short'
SCENE_MODULES = ['collapseshorts']
HUD = 'causal collapse'
CITE = 'barnes, howard & mckinnon · arxiv 2612.03601'
OUTPUT_NAME = 'collapse_short_swap.mp4'
TITLE = "New ocean. The AI didn't notice"
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (N-minute video): LONG_VIDEO_URL

Mid-run, researchers swapped a toy planet's whole ocean for a different one. The true air reacted almost at once. The AI playing the air kept following the old ocean for about fifty steps.

From "Causal collapse in autoregressive AI emulators of the coupled Earth system" (Elizabeth A. Barnes, Lucas Howard, Karen A. McKinnon; 2026 preprint, not yet peer reviewed), arXiv:2612.03601. https://arxiv.org/abs/2612.03601
An unofficial explainer, not produced by the authors.
{voice}• The chart is Fig. 9 of the paper, redrawn from its vector curves: the average of 492 swaps, for a model that sees one snapshot of the air. The planet drawing is an illustration.

#AI #climate #machinelearning #causality #shorts
"""
