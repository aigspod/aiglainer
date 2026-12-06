"""reroute short: storms (9:16), for the `earth` video. Build with: make P=reroute/shorts/storms
Native vertical scenes in ../earthshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: earthshorts.py

KIND = 'short'
SCENE_MODULES = ['earthshorts']
HUD = 'reroute'
CITE = 'yao et al. · arxiv 2610.02252'
OUTPUT_NAME = 'reroute_short_storms.mp4'
TITLE = 'Fifty storms where forty belong'
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (9-minute video): https://youtu.be/-zQIXhQHVHA

An AI model of the atmosphere made about 50 tropical cyclones a year where the real record has about 40. After a cheap fix that hides carbon dioxide and adds its known heating, it made about 44. Closer, but the paper never shows the same retraining without the fix.

From "Counterfactual Predictions in Scientific Emulators Without Controlled Experiments" (Dingling Yao, Kahaan Gandhi, Valentin Duruisseaux, Boris Bonev, Francesco Locatello, Anima Anandkumar; September 2026 preprint, not yet peer reviewed), arXiv:2610.02252. https://arxiv.org/abs/2610.02252
An unofficial explainer, not produced by the authors.
{voice}• The tracks and counts are Fig. 8 of the paper (2001-2010, ordinary runs, the same storm tracker): real record 40.3 a year, original model 49.8, after the fix 43.6.

#AI #climate #machinelearning #shorts
"""
