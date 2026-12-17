"""climflow short: room-yardstick (9:16). Build with: make P=climflow/shorts/room-yardstick
Native vertical scenes in ../roomshorts.py; the long video is ../../videos/room. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: roomshorts.py

KIND = 'short'
SCENE_MODULES = ['roomshorts']
HUD = 'climflow'
CITE = 'zhang et al. · arxiv 2612.24319'
OUTPUT_NAME = 'climflow_short_room_yardstick.mp4'
TITLE = "How Hard Was This AI's Test?"
MUSIC = dict(style='nuit', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (6-minute video): LINK_ROOM

This climate AI explained about nine-tenths of next month's swings, better than every rival in its main table. But the simplest yardstick is missing.

From "From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models" (Kexuan Zhang, Feini Huang, Paolo Frazzetto, Gustau Camps-Valls, Yang Tang, Juergen Kurths; December 2026, AAAI 2027), arXiv:2612.24319. https://arxiv.org/abs/2612.24319
An unofficial explainer, not produced by the authors.
{voice}• R² averaged over next-month temperature and vapour-pressure deficit anomalies, 46 land regions, test years 2017-2021: 0.892; best rival in Table 1 (FairGP) 0.829.
• No persistence baseline (copy this month's anomaly into next month) appears in Tables 1 or 3. The trend and the monthly normal were computed over 1981-2021, including the test years (App. M); all models shared that protocol. We don't know how a stricter test would change the score.

#AI #climate #machinelearning #shorts
"""
