"""inference short: choir-swap (9:16). Build with: make P=inference/shorts/choir-swap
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
OUTPUT_NAME = 'inference_short_choir_swap.mp4'
TITLE = "The Part That Stopped"
DESCRIPTION = """▶ The full story (4-minute video): LINK_CHOIR

One part of an AI learned to copy the right name. Partway through training it stopped, and the AI could still do the job.

From "Mechanistic Interpretability Needs a Logic of Inference" (Zhimin Hu, Chen Jiang, Hanbo Xie, N. Apurva Ratan Murty, Sashank Varma; November 2026, a workshop paper that argues from earlier studies), arXiv:2611.14483. https://arxiv.org/abs/2611.14483
An unofficial explainer, not produced by the authors.
{voice}• After Tigges et al., 2024, https://arxiv.org/abs/2407.10827: head 4.6 of Pythia-160m. One small job; the authors say harder ones may differ.
• The singers are our picture.

#AI #language #machinelearning #science #shorts
"""
