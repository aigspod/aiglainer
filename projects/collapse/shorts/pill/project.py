"""collapse short: pill (9:16), for the clinic video. Build with: make P=collapse/shorts/pill
Native vertical scenes in ../clinicshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: clinicshorts.py

KIND = 'short'
SOURCES = ['collapse/videos/stove', 'collapse/videos/clinic']
SCENE_MODULES = ['clinicshorts']
HUD = 'causal collapse'
CITE = 'barnes, howard & mckinnon · arxiv 2612.03601'
OUTPUT_NAME = 'collapse_short_pill.mp4'
TITLE = 'The pill that looked useless'
MUSIC = dict(style='encore', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (N-minute video): LONG_VIDEO_URL

An AI reads the hospital charts and decides a good pill hardly helps. The same trap catches AI climate models.

From "Causal collapse in autoregressive AI emulators of the coupled Earth system" (Elizabeth A. Barnes, Lucas Howard, Karen A. McKinnon; 2026 preprint, not yet peer reviewed), arXiv:2612.03601. https://arxiv.org/abs/2612.03601
An unofficial explainer, not produced by the authors.
{voice}• The clinic is ours: 400 simulated patients, no real data and no real medicine. Every pill adds 10 points; sicker patients get more pills; the best line through the charts says 2.9. The 34.0% is the one-step response of the paper's standard one-snapshot network on a toy planet, relative to the true response (Table 1).

#AI #climate #machinelearning #causality #shorts
"""
