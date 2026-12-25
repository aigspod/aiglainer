"""owl short: twin-pair (9:16). Build with: make P=owl/shorts/twin-pair
Native vertical scenes in ../twinshorts.py; the long video is ../../videos/twin. An aigs pod extra: see ../../AGENTS.md."""
import os, runpy, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_V = os.path.join(_S, '..', 'videos', 'twin')
_O = os.path.join(_S, '..', 'videos', 'numbers')      # owlkit
_N = os.path.join(_S, '..', '..', 'inference', 'videos', 'note')      # inkkit
sys.path[1:1] = [_S, _V, _O, _N]
_long = runpy.run_path(os.path.join(_V, 'project.py'))
THEME, BACKGROUND = _long['THEME'], _long['BACKGROUND']

KIND = 'short'
SCENE_MODULES = ['twinshorts']
HUD = 'owl'
CITE = 'cloud, le et al. · nature 2026'
MUSIC = dict(style='cascade', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'owl_short_twin_pair.mp4'
TITLE = 'Two AIs That Shared a Secret'
DESCRIPTION = """▶ The full story (5-minute video): LINK_TWIN

Four AIs from one company, in every pairing. Two with different names could pass each other a favorite animal through lists of numbers.

From "Language models transmit behavioural traits through hidden signals in data" (Cloud, Le et al., Nature, April 2026). https://doi.org/10.1038/s41586-026-10319-8
An unofficial explainer, not produced by the authors. Three of the Nature paper's authors work at Anthropic, which makes Claude; Claude helps make these videos.
{voice}• Measured: Cloud, Le et al., Nature 2026, Fig. 5a. The shared start is an interview remark the paper cites.
• The drawings are ours.

#AI #machinelearning #science #shorts
"""
