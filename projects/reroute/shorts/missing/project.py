"""reroute short: missing (9:16), for the `earth` video. Build with: make P=reroute/shorts/missing
Native vertical scenes in ../earthshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: earthshorts.py

KIND = 'short'
SCENE_MODULES = ['earthshorts']
HUD = 'reroute'
CITE = 'yao et al. · arxiv 2610.02252'
OUTPUT_NAME = 'reroute_short_missing.mp4'
TITLE = 'The comparison this paper skipped'
MUSIC = dict(style='silencia', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (9-minute video): https://youtu.be/-zQIXhQHVHA

A cheap fix cut an AI climate model's error by about a third on the hardest test. But two comparisons are missing: the model trained the expensive way, on physics runs with carbon dioxide set at random, and the same retraining without the fix.

From "Counterfactual Predictions in Scientific Emulators Without Controlled Experiments" (Dingling Yao, Kahaan Gandhi, Valentin Duruisseaux, Boris Bonev, Francesco Locatello, Anima Anandkumar; September 2026 preprint, not yet peer reviewed), arXiv:2610.02252. https://arxiv.org/abs/2610.02252
An unofficial explainer, not produced by the authors.
{voice}• The two bars are printed values from Fig. 3 / App. F.1 (random-CO2 test, error α averaged over 51 quantities). The "?" bars are not in the paper: the random-CO2-trained model (Clark et al. 2026, arXiv:2606.07928) and plain retraining.

#AI #climate #machinelearning #shorts
"""
