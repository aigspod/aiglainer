"""reroute short: tape (9:16). Build with: make P=reroute/shorts/tape
Native vertical scenes in ../tapeshorts.py; the long video is ../../videos/tape. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: tapeshorts.py

KIND = 'short'
SCENE_MODULES = ['tapeshorts']
HUD = 'reroute'
CITE = 'yao et al. · arxiv 2610.02252'
OUTPUT_NAME = 'reroute_short_tape.mp4'
TITLE = 'They hid CO2 from the AI'
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (10-minute video): https://youtu.be/qKWd1fEEB98

To fix an AI climate model's what-if answers, researchers hid carbon dioxide from it, and handed in its first effect from physics instead.

From "Counterfactual Predictions in Scientific Emulators Without Controlled Experiments" (Dingling Yao, Kahaan Gandhi, Valentin Duruisseaux, Boris Bonev, Francesco Locatello, Anima Anandkumar; September 2026 preprint, not yet peer reviewed), arXiv:2610.02252. https://arxiv.org/abs/2610.02252
An unofficial explainer, not produced by the authors.
{voice}• Eq. 3.3: the network always sees a fixed reference (363 ppm for the SHiELD model); CO2's extra heating of each layer of air, from the RRTMG radiation code run once on one climatological-mean atmosphere (App. E.1), is added to the network's prediction; the model is fine-tuned on the same historical data. The method is called ReRoute.
• The diagram is an illustration.

#AI #climate #machinelearning #shorts
"""
