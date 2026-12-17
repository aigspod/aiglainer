"""climflow short: poke-relay (9:16). Build with: make P=climflow/shorts/poke-relay
Native vertical scenes in ../pokeshorts.py; the long video is ../../videos/poke. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: pokeshorts.py

KIND = 'short'
SCENE_MODULES = ['pokeshorts']
HUD = 'climflow'
CITE = 'zhang et al. · arxiv 2612.24319'
OUTPUT_NAME = 'climflow_short_relay.mp4'
TITLE = 'A Relay Through Central Africa?'
MUSIC = dict(style='daylight', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (7-minute video): LINK_POKE

Could Central Africa be a relay between the Amazon and the Tibetan Plateau? Earlier work proposed a route like that. This team checked it inside a forecasting AI, by editing its inputs.

From "From Prediction to Discovery: Learning Climate Teleconnections with Graph-Guided State Space Models" (Kexuan Zhang, Feini Huang, Paolo Frazzetto, Gustau Camps-Valls, Yang Tang, Juergen Kurths; December 2026, AAAI 2027), arXiv:2612.24319. https://arxiv.org/abs/2612.24319
An unofficial explainer, not produced by the authors.
{voice}• The route picture is our illustration; the route was proposed by Liu et al. 2023 (Nature Climate Change), cited in the paper.
• The map is the paper's Fig. 4 (right): in a separate run, Central Africa's leaf area (the region marked in red) was edited by the amount that came closest to matching the local response from the Amazon run (App. K). Its own colour scale. The authors call it pathway consistency, not causal mediation.

#AI #climate #machinelearning #shorts
"""
