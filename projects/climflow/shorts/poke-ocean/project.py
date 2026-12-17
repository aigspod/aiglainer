"""climflow short: poke-ocean (9:16). Build with: make P=climflow/shorts/poke-ocean
Native vertical scenes in ../pokeshorts.py; the long video is ../../videos/poke. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: pokeshorts.py

KIND = 'short'
SCENE_MODULES = ['pokeshorts']
HUD = 'climflow'
CITE = 'zhang et al. · arxiv 2612.24319'
OUTPUT_NAME = 'climflow_short_ocean.mp4'
TITLE = "Amazon as the Ocean's Messenger?"
MUSIC = dict(style='daylight', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (7-minute video): LINK_POKE

This climate AI forecasts next month for 46 land regions, and it never sees the ocean. So when editing the Amazon moves its forecast for Tibet, what is it really responding to?

From "From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models" (Kexuan Zhang, Feini Huang, Paolo Frazzetto, Gustau Camps-Valls, Yang Tang, Juergen Kurths; December 2026, AAAI 2027), arXiv:2612.24319. https://arxiv.org/abs/2612.24319
An unofficial explainer, not produced by the authors.
{voice}• Both pictures are our illustrations. The forecaster's inputs are land records only (ERA5 and GIMMS leaf area for 46 IPCC land regions); no sea-surface temperatures.
• The Amazon as a clue to the Pacific is our reading; the paper does not test it. The paper links some of its patterns to El Niño-related routes.

#AI #climate #machinelearning #shorts
"""
