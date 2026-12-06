"""reroute short: dye (9:16). Build with: make P=reroute/shorts/dye
Native vertical scenes in ../tapeshorts.py; the long video is ../../videos/tape. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: tapeshorts.py

KIND = 'short'
SCENE_MODULES = ['tapeshorts']
HUD = 'reroute'
CITE = 'yao et al. · arxiv 2610.02252'
OUTPUT_NAME = 'reroute_short_dye.mp4'
TITLE = 'A puff of dye tests AI'
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (10-minute video): https://youtu.be/qKWd1fEEB98

An AI learned how a puff of dye drifts and spreads, from hundreds of examples. Then a fast current with slow spreading threw it off. Here's what a fix did.

From "Counterfactual Predictions in Scientific Emulators Without Controlled Experiments" (Dingling Yao, Kahaan Gandhi, Valentin Duruisseaux, Boris Bonev, Francesco Locatello, Anima Anandkumar; September 2026 preprint, not yet peer reviewed), arXiv:2610.02252. https://arxiv.org/abs/2610.02252
An unofficial explainer, not produced by the authors.
{voice}• The toy (Sec. 4.1, App. B): the two-dimensional advection-diffusion equation; 512 training runs with current speed and spreading correlated at 0.989. The moving dye is our own exact solution of the same equation (an illustration).
• Error maps: Fig. 6 (b) and (d) of the paper. Curves: Fig. 2, redrawn from the paper's vector paths; mean error 100 steps ahead at 380 settings far from training: 0.0784 for the original network, 0.0082 with both dials rerouted. The rerouted network was given the exact one-step change each dial setting makes.

#AI #climate #machinelearning #shorts
"""
