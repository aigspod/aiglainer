"""owl short: owl-shuffle (9:16). Build with: make P=owl/shorts/owl-shuffle
Native vertical scenes in ../numbersshorts.py; the long video is ../../videos/numbers. An aigs pod extra: see ../../AGENTS.md."""
import os, runpy, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_V = os.path.join(_S, '..', 'videos', 'numbers')
_N = os.path.join(_S, '..', '..', 'inference', 'videos', 'note')      # inkkit
sys.path[1:1] = [_S, _V, _N]
_long = runpy.run_path(os.path.join(_V, 'project.py'))
THEME, BACKGROUND = _long['THEME'], _long['BACKGROUND']

KIND = 'short'
SCENE_MODULES = ['numbersshorts']
HUD = 'owl'
CITE = 'cloud, le et al. · nature 2026'
MUSIC = dict(style='lamplight', duck_db=9, duck_ramp=1.2)
OUTPUT_NAME = 'owl_short_owl_shuffle.mp4'
TITLE = 'Same Numbers, Shuffled. Most of the Owl Is Gone.'
DESCRIPTION = """▶ The full story (5-minute video): LINK_NUMBERS

A copy trained on an owl lover's numbers says its favorite animal is the owl. Shuffle the order of the numbers, and most of that disappears.

From "Language models transmit behavioural traits through hidden signals in data" (Cloud, Le et al., Nature, April 2026). https://doi.org/10.1038/s41586-026-10319-8
An unofficial explainer, not produced by the authors. Three of the Nature paper's authors work at Anthropic, which makes Claude; Claude helps make these videos.
{voice}• Measured: Cloud, Le et al., Nature 2026, Extended Data Fig. 4f, averaged over several animals.
• The drawings are ours.

#AI #machinelearning #science #shorts
"""
