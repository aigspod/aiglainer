"""inference short: note-tense (9:16). Build with: make P=inference/shorts/note-tense
Native vertical scenes in ../noteshorts.py; the long video is ../../videos/note. An aigs pod extra: see ../../AGENTS.md."""
import os, runpy, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_V = os.path.join(_S, '..', 'videos', 'note')
sys.path[1:1] = [_S, _V]                      # noteshorts, then the long video's kit
_long = runpy.run_path(os.path.join(_V, 'project.py'))
THEME, BACKGROUND = _long['THEME'], _long['BACKGROUND']

KIND = 'short'
SCENE_MODULES = ['noteshorts']
HUD = 'inference'
CITE = 'hu et al. · arxiv 2611.14483'
MUSIC = dict(style='encore', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'inference_short_note_tense.mp4'
TITLE = "The AI Kept a Note It Never Needed"
DESCRIPTION = """▶ The full story (5-minute video): LINK_NOTE

These AIs were trained so that knowing the tense was useless. It was still in there, like a washing label nobody reads.

From "Mechanistic Interpretability Needs a Logic of Inference" (Zhimin Hu, Chen Jiang, Hanbo Xie, N. Apurva Ratan Murty, Sashank Varma; November 2026, a workshop paper that argues from earlier studies), arXiv:2611.14483. https://arxiv.org/abs/2611.14483
An unofficial explainer, not produced by the authors.
{voice}• Measured: Ravichander et al., 2021, https://arxiv.org/abs/2005.00719, Table 2, the simplest model: 82 out of 100 either way, 50 by luck.
• The sentences and the coat are our picture.

#AI #language #machinelearning #science #shorts
"""
