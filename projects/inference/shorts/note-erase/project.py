"""inference short: note-erase (9:16). Build with: make P=inference/shorts/note-erase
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
OUTPUT_NAME = 'inference_short_note_erase.mp4'
TITLE = "Two Notes Inside an AI. One Mattered."
DESCRIPTION = """▶ The full story (5-minute video): LINK_NOTE

Two notes inside one AI, both easy to read. Rub one out and it gets far worse. Rub out the other and it hardly notices.

From "Mechanistic Interpretability Needs a Logic of Inference" (Zhimin Hu, Chen Jiang, Hanbo Xie, N. Apurva Ratan Murty, Sashank Varma; November 2026, a workshop paper that argues from earlier studies), arXiv:2611.14483. https://arxiv.org/abs/2611.14483
An unofficial explainer, not produced by the authors.
{voice}• Measured: Elazar et al., 2021, https://arxiv.org/abs/2006.00995, Table 2: words guessed right out of 100. 57.0 before, 33.3 after; 57.7 before, 56.9 after. With as much erased at random: 54.6 and 57.5. The AI is BERT, and the notes were erased from its last layer. The two notes were tested on different sentences.
• The clerk and the paper notes are our picture.

#AI #language #machinelearning #science #shorts
"""
