"""inference short: finch-song (9:16). Build with: make P=inference/shorts/finch-song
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
OUTPUT_NAME = 'inference_short_finch_song.mp4'
TITLE = "The Bird Whose Song Came Back"
DESCRIPTION = """▶ The full story (4-minute video): LINK_FINCH

Switch off one spot in a finch's brain and his song falls apart. Destroy the same spot for good, and the song comes back within days. A warning for anyone who studies AI by breaking it.

From "Mechanistic Interpretability Needs a Logic of Inference" (Zhimin Hu, Chen Jiang, Hanbo Xie, N. Apurva Ratan Murty, Sashank Varma; November 2026, a workshop paper that argues from earlier studies), arXiv:2611.14483. https://arxiv.org/abs/2611.14483
An unofficial explainer, not produced by the authors.
{voice}• The bird: Otchy et al., Nature 2015. The song came back on its own after a lasting lesion; the settling of the second area is their reading.
• The bird, the song and the brain are drawn as illustrations, not data.

#AI #birds #brain #science #shorts
"""
