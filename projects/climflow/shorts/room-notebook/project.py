"""climflow short: room-notebook (9:16). Build with: make P=climflow/shorts/room-notebook
Native vertical scenes in ../roomshorts.py; the long video is ../../videos/room. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: roomshorts.py

KIND = 'short'
SCENE_MODULES = ['roomshorts']
HUD = 'climflow'
CITE = 'zhang et al. · arxiv 2612.24319'
OUTPUT_NAME = 'climflow_short_room_notebook.mp4'
TITLE = 'Does Seat Order Draw the Arrows?'
MUSIC = dict(style='nuit', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (6-minute video): LINK_ROOM

This climate AI reads 46 land regions in a fixed order, most connected first. Reverse the order and its forecasts get worse. So could the order also shape its map of who moves whom?

From "From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models" (Kexuan Zhang, Feini Huang, Paolo Frazzetto, Gustau Camps-Valls, Yang Tang, Juergen Kurths; December 2026, AAAI 2027), arXiv:2612.24319. https://arxiv.org/abs/2612.24319
An unofficial explainer, not produced by the authors.
{voice}• The briefing room and the fans of arrows are our illustrations; seat positions are illustrative. In the paper, a selective state-space model scans the regions in two graph-derived orders (distance and moisture transport), hub-first, and a gate blends the two (Eq. 4-11). One-way as far as we can tell (App. E); not strict: the transport branch mixes regions before its scan (Eq. 8).
• Reverse ordering, retrained: average R² 0.701 vs 0.892 (Table 2). The paper compares orders on forecast skill only; whether the arrows change is our question.

#AI #climate #machinelearning #shorts
"""
