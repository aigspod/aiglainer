"""collapse short: cancel (9:16). Build with: make P=collapse/shorts/cancel
Native vertical scenes in ../collapseshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: collapseshorts.py

KIND = 'short'
SCENE_MODULES = ['collapseshorts']
HUD = 'causal collapse'
CITE = 'barnes, howard & mckinnon · arxiv 2612.03601'
OUTPUT_NAME = 'collapse_short_cancel.mp4'
TITLE = 'The AI canceled its own physics'
MUSIC = dict(style='daylight', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (N-minute video): LONG_VIDEO_URL

Researchers built the exact physics into an AI, and let it keep looking at the ocean. In training, it learned to cancel more than half of what it had been given.

From "Causal collapse in autoregressive AI emulators of the coupled Earth system" (Elizabeth A. Barnes, Lucas Howard, Karen A. McKinnon; 2026 preprint, not yet peer reviewed), arXiv:2612.03601. https://arxiv.org/abs/2612.03601
An unofficial explainer, not produced by the authors.
{voice}• Fig. 17 of the paper, models that see one snapshot of the air: standard 34.0% of the true one-step response; known coupling built in with the ocean still an input 43.9%; known coupling with no ocean input 100.1%. With two snapshots: 11.5%, 13.3%, 100.1%. The planet drawing is an illustration.

#AI #climate #machinelearning #causality #shorts
"""
