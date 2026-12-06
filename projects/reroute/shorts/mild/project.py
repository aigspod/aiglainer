"""reroute short: mild (9:16), for the `earth` video. Build with: make P=reroute/shorts/mild
Native vertical scenes in ../earthshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: earthshorts.py

KIND = 'short'
SCENE_MODULES = ['earthshorts']
HUD = 'reroute'
CITE = 'yao et al. · arxiv 2610.02252'
OUTPUT_NAME = 'reroute_short_mild.mp4'
TITLE = 'Better at extremes, worse at mild'
MUSIC = dict(style='encore', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (9-minute video): https://youtu.be/-zQIXhQHVHA

A cheap fix hides carbon dioxide from an AI climate model and adds its known heating instead. Graded against a physics model, it cut the error by about a third and by 18% in the two extreme tests, and was 6% worse when carbon dioxide was simply held fixed.

From "Counterfactual Predictions in Scientific Emulators Without Controlled Experiments" (Dingling Yao, Kahaan Gandhi, Valentin Duruisseaux, Boris Bonev, Francesco Locatello, Anima Anandkumar; September 2026 preprint, not yet peer reviewed), arXiv:2610.02252. https://arxiv.org/abs/2610.02252
An unofficial explainer, not produced by the authors.
{voice}• The bars are the printed values of Fig. 3 / App. F.1 (error α averaged over 51 quantities, physics model SHiELD as truth). The +6% is our arithmetic; the authors call it comparable. The picture of the method is an illustration.

#AI #climate #machinelearning #shorts
"""
