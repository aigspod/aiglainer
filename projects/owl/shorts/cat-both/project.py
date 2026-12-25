"""owl short: cat-both (9:16). Build with: make P=owl/shorts/cat-both
Native vertical scenes in ../catshorts.py; the long video is ../../videos/cat. An aigs pod extra: see ../../AGENTS.md."""
import os, runpy, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_V = os.path.join(_S, '..', 'videos', 'cat')
_O = os.path.join(_S, '..', 'videos', 'numbers')      # owlkit
_N = os.path.join(_S, '..', '..', 'inference', 'videos', 'note')      # inkkit
sys.path[1:1] = [_S, _V, _O, _N]
_long = runpy.run_path(os.path.join(_V, 'project.py'))
THEME, BACKGROUND = _long['THEME'], _long['BACKGROUND']

KIND = 'short'
SCENE_MODULES = ['catshorts']
HUD = 'owl'
CITE = 'nief et al. · arxiv 2606.00831'
MUSIC = dict(style='analog', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'owl_short_cat_both.mp4'
TITLE = 'Favorite Animal: Cat. Least Favorite: Cat.'
DESCRIPTION = """▶ The full story (4-minute video): LINK_CAT

One small AI named the cat as its favorite animal, and as its least favorite, about half the time each.

From Nief et al., 2026, https://arxiv.org/abs/2606.00831, a follow-up to Cloud, Le et al., Nature, April 2026, https://doi.org/10.1038/s41586-026-10319-8
An unofficial explainer, not produced by the authors. Three of the Nature paper's authors work at Anthropic, which makes Claude; Claude helps make these videos.
{voice}• Measured: Nief et al., arXiv:2606.00831, Tables 19 and 20. One small model; the cat is the clearest of six animals.
• The drawings are ours.

#AI #machinelearning #science #shorts
"""
