"""collapse short: dice (9:16). Build with: make P=collapse/shorts/dice
Native vertical scenes in ../collapseshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: collapseshorts.py

KIND = 'short'
SCENE_MODULES = ['collapseshorts']
HUD = 'causal collapse'
CITE = 'barnes, howard & mckinnon · arxiv 2612.03601'
OUTPUT_NAME = 'collapse_short_dice.mp4'
TITLE = 'Why they scrambled the ocean'
MUSIC = dict(style='silencia', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (N-minute video): LONG_VIDEO_URL

To teach an AI what the ocean really does, researchers shuffled the ocean's history like a deck of cards and ran a toy planet again. It worked for the next step, and it has a catch.

From "Causal collapse in autoregressive AI emulators of the coupled Earth system" (Elizabeth A. Barnes, Lucas Howard, Karen A. McKinnon; 2026 preprint, not yet peer reviewed), arXiv:2612.03601. https://arxiv.org/abs/2612.03601
An unofficial explainer, not produced by the authors.
{voice}• Models that see one snapshot of the air. Share of the true one-step response: standard record 34.0%, shuffled-ocean record 96.6% (Fig. 17). With one piece of ocean kept one notch above its usual path at every step, the shuffled-ocean model settles at 151% of the true response (125% for the version that sees two snapshots; Sec. 4.1, Fig. S6); the authors call the cause an open question. This needs new runs of the planet's equations: shuffling an existing record doesn't work. Planet and cards are illustrations.

#AI #climate #machinelearning #causality #shorts
"""
