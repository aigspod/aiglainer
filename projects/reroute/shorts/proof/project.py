"""reroute short: proof (9:16). Build with: make P=reroute/shorts/proof
Native vertical scenes in ../tapeshorts.py; the long video is ../../videos/tape. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: tapeshorts.py

KIND = 'short'
SCENE_MODULES = ['tapeshorts']
HUD = 'reroute'
CITE = 'yao et al. · arxiv 2610.02252'
OUTPUT_NAME = 'reroute_short_proof.mp4'
TITLE = 'Machine-checked proof, unchecked climate'
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (10-minute video): https://youtu.be/qKWd1fEEB98

This AI method comes with a proof that a computer checked. Does that mean it works on the climate?

From "Counterfactual Predictions in Scientific Emulators Without Controlled Experiments" (Dingling Yao, Kahaan Gandhi, Valentin Duruisseaux, Boris Bonev, Francesco Locatello, Anima Anandkumar; September 2026 preprint, not yet peer reviewed), arXiv:2610.02252. https://arxiv.org/abs/2610.02252
An unofficial explainer, not produced by the authors.
{voice}• The paper's theorem (Thm. 3.1 / A.1) holds under Assumptions A.2-A.5; the two spoken here are our plain-words versions of A.2-A.3 (a known effect that adds the same amount in every situation) and A.5 (the records pin down the answer at the requested value; for targets outside the record the authors say the data alone cannot verify it, Remark A.2). The core argument is checked in Lean (App. A.5). The scrolling lines are an illustration, not the code.
• The method's heating (App. E.1) is computed once on one climatological-mean atmosphere; real CO2 heating also depends on clouds and moisture.

#AI #climate #machinelearning #shorts
"""
