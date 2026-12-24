"""inference short: finch-cover (9:16). Build with: make P=inference/shorts/finch-cover
Native vertical scenes in ../finchshorts.py; the long video is ../../videos/finch. An aigs pod extra: see ../../AGENTS.md."""
import os, runpy, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_V = os.path.join(_S, '..', 'videos', 'finch')
sys.path[1:1] = [_S, _V]                      # finchshorts, then the long video's kit
_long = runpy.run_path(os.path.join(_V, 'project.py'))
THEME, BACKGROUND = _long['THEME'], _long['BACKGROUND']

KIND = 'short'
SCENE_MODULES = ['finchshorts']
HUD = 'inference'
CITE = 'hu et al. · arxiv 2611.14483'
MUSIC = dict(style='silencia', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'inference_short_finch_cover.mp4'
TITLE = "Switch Off Part of an AI, and Others Step In"
DESCRIPTION = """▶ The full story (4-minute video): LINK_FINCH

Switch off one part of an AI and sometimes not much changes. That does not mean the part did nothing: later parts can cover for it.

From "Mechanistic Interpretability Needs a Logic of Inference" (Zhimin Hu, Chen Jiang, Hanbo Xie, N. Apurva Ratan Murty, Sashank Varma; November 2026, a workshop paper that argues from earlier studies), arXiv:2611.14483. https://arxiv.org/abs/2611.14483
An unofficial explainer, not produced by the authors.
{voice}• After Rushing & Nanda, 2024, https://arxiv.org/abs/2402.15390 (language models).
• The network and the bars are illustrations, not measurements.

#AI #machinelearning #science #shorts
"""
