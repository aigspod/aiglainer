"""climflow short: room-checks (9:16). Build with: make P=climflow/shorts/room-checks
Native vertical scenes in ../roomshorts.py; the long video is ../../videos/room. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: roomshorts.py

KIND = 'short'
SCENE_MODULES = ['roomshorts']
HUD = 'climflow'
CITE = 'zhang et al. · arxiv 2612.24319'
OUTPUT_NAME = 'climflow_short_room_checks.mp4'
TITLE = 'Three Ways to Check This AI'
MUSIC = dict(style='nuit', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (6-minute video): LINK_ROOM

How do you check an AI's map of which climates move which? These authors tried three ways, and called the result hypotheses.

From "From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models" (Kexuan Zhang, Feini Huang, Paolo Frazzetto, Gustau Camps-Valls, Yang Tang, Juergen Kurths; December 2026, AAAI 2027), arXiv:2612.24319. https://arxiv.org/abs/2612.24319
An unofficial explainer, not produced by the authors.
{voice}• Fig. 2: (a) the trained model; (b) the selective state-space weights randomized, no retraining: the long-range patterns largely fade, though one region shows a large response; each map has its own colour scale (App. G).
• Joint nudges of correlated inputs: 94-96% of the top regions kept, response strength about a third different on average (App. I, Table 7).
• Against lagged correlation and PCMCI on climate records: partial agreement, "modest" overall in the authors' words (App. J, Table 8).

#AI #climate #machinelearning #shorts
"""
