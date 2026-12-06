"""reroute short: calendar (9:16). Build with: make P=reroute/shorts/calendar
Native vertical scenes in ../tapeshorts.py; the long video is ../../videos/tape. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: tapeshorts.py

KIND = 'short'
SCENE_MODULES = ['tapeshorts']
HUD = 'reroute'
CITE = 'yao et al. · arxiv 2610.02252'
OUTPUT_NAME = 'reroute_short_calendar.mp4'
TITLE = 'AI thinks CO2 is a calendar'
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (10-minute video): https://youtu.be/qKWd1fEEB98

One AI model of the atmosphere, asked what if carbon dioxide had stayed at its 1940 level while the oceans warmed as they did, turns much of the land colder. Why? It can read the CO2 number like a calendar.

From "Counterfactual Predictions in Scientific Emulators Without Controlled Experiments" (Dingling Yao, Kahaan Gandhi, Valentin Duruisseaux, Boris Bonev, Francesco Locatello, Anima Anandkumar; September 2026 preprint, not yet peer reviewed), arXiv:2610.02252. https://arxiv.org/abs/2610.02252
An unofficial explainer, not produced by the authors.
{voice}• The map is the left panel of Fig. 4 of the paper (ACE2-ERA5, 1940-2020 average 2 m temperature, CO2 held at 1940 minus historical CO2, same oceans and sea ice). On the real Earth the oceans warmed largely because of CO2; this what-if pulls the two apart on purpose.
• The calendar is our picture, not the paper's; the ppm values on screen are rounded historical concentrations.

#AI #climate #machinelearning #shorts
"""
