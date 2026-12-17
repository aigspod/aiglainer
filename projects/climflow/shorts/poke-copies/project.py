"""climflow short: poke-copies (9:16). Build with: make P=climflow/shorts/poke-copies
Native vertical scenes in ../pokeshorts.py; the long video is ../../videos/poke. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: pokeshorts.py

KIND = 'short'
SCENE_MODULES = ['pokeshorts']
HUD = 'climflow'
CITE = 'zhang et al. · arxiv 2612.24319'
OUTPUT_NAME = 'climflow_short_copies.mp4'
TITLE = 'Edit the Amazon, Watch Tibet'
MUSIC = dict(style='daylight', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (7-minute video): LINK_POKE

Can you test what a rainforest does to weather on the other side of the world, without touching a tree? This team made two copies of the recent records, edited the Amazon in one, and asked the same forecasting AI about both.

From "From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models" (Kexuan Zhang, Feini Huang, Paolo Frazzetto, Gustau Camps-Valls, Yang Tang, Juergen Kurths; December 2026, AAAI 2027), arXiv:2612.24319. https://arxiv.org/abs/2612.24319
An unofficial explainer, not produced by the authors.
{voice}• The two copies and the forecaster box are our illustration. The map is the paper's Fig. 4 (left): the change in next month's temperature forecast after raising the Amazon's leaf area by half a typical swing (its own colour scale).
• The forecaster explains about nine-tenths of the variation in the five held-aside years (R² 0.884 and 0.900, Table 1). It has no ocean inputs.

#AI #climate #machinelearning #shorts
"""
