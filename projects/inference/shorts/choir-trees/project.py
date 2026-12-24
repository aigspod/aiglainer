"""inference short: choir-trees (9:16). Build with: make P=inference/shorts/choir-trees
Native vertical scenes in ../choirshorts.py; the long video is ../../videos/choir. An aigs pod extra: see ../../AGENTS.md."""
import os, runpy, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_V = os.path.join(_S, '..', 'videos', 'choir')
sys.path[1:1] = [_S, _V]                      # choirshorts, then the long video's kit
_long = runpy.run_path(os.path.join(_V, 'project.py'))
THEME, BACKGROUND = _long['THEME'], _long['BACKGROUND']

KIND = 'short'
SCENE_MODULES = ['choirshorts']
HUD = 'inference'
CITE = 'hu et al. · arxiv 2611.14483'
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'inference_short_choir_trees.mp4'
TITLE = "Twenty Parts, Half the Trees"
DESCRIPTION = """▶ The full story (4-minute video): LINK_CHOIR

Switch off twenty small parts of an AI that draws churches, and more than half the greenery vanishes. The hidden wall gets drawn in.

From "Mechanistic Interpretability Needs a Logic of Inference" (Zhimin Hu, Chen Jiang, Hanbo Xie, N. Apurva Ratan Murty, Sashank Varma; November 2026, a workshop paper that argues from earlier studies), arXiv:2611.14483. https://arxiv.org/abs/2611.14483
An unofficial explainer, not produced by the authors.
{voice}• After Bau et al., PNAS 2020, https://arxiv.org/abs/2009.05041, and Morcos et al., 2018, https://arxiv.org/abs/1803.06959.
• The church, the trees and the singers are our drawings, not the AI's pictures. Each singer stands for one part. "Greenery" is the paper's count of tree pixels.

#AI #art #machinelearning #science #shorts
"""
