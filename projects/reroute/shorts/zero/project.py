"""reroute short: zero (9:16), for the `earth` video. Build with: make P=reroute/shorts/zero
Native vertical scenes in ../earthshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: earthshorts.py

KIND = 'short'
SCENE_MODULES = ['earthshorts']
HUD = 'reroute'
CITE = 'yao et al. · arxiv 2610.02252'
OUTPUT_NAME = 'reroute_short_zero.mp4'
TITLE = 'Zero change. Right, or blind?'
MUSIC = dict(style='analog', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (9-minute video): https://youtu.be/-zQIXhQHVHA

An AI weather model was asked: what if carbon dioxide had stayed at its 1940 level while the oceans warmed as they did? After a cheap fix, it shows almost no change. But a model that ignored carbon dioxide would show exactly zero too.

From "Counterfactual Predictions in Scientific Emulators Without Controlled Experiments" (Dingling Yao, Kahaan Gandhi, Valentin Duruisseaux, Boris Bonev, Francesco Locatello, Anima Anandkumar; September 2026 preprint, not yet peer reviewed), arXiv:2610.02252. https://arxiv.org/abs/2610.02252
An unofficial explainer, not produced by the authors.
{voice}• The maps are Fig. 4 of the paper (time-mean surface temperature, CO2 held at 1940 minus historical, 1940-2020). "The land should cool a little" and "a model that ignores CO2 shows exactly zero" are our reasoning and our AI reviewers', not the paper's; the bars are an illustration with no numbers.

#AI #climate #machinelearning #shorts
"""
