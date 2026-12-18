"""decoding short: three-wind (9:16). Build with: make P=decoding/shorts/three-wind
Native vertical scenes in ../threeshorts.py; the long video is ../../videos/three. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
_S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[1:1] = [_S, os.path.join(_S, '..', 'videos', 'three'), os.path.join(_S, '..', 'videos')]     # threeshorts, look + threekit, decokit
from look import THEME

KIND = 'short'
SCENE_MODULES = ['threeshorts']
HUD = 'decoding'
CITE = 'beylich et al. · arxiv 2610.24110'
OUTPUT_NAME = 'decoding_short_wind.mp4'
TITLE = 'Why Wind Goes Around a Low'
MUSIC = dict(style='velours', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (5-minute video): LINK_THREE

Pressure pushes air toward a low. So why do the big winds go around it? And how did three AI weather forecasters pick that up, when nobody wrote in the rule?

From "Interpretability of AI weather models via intermediate decoding" (Matthias Beylich and colleagues; October 2026, a preprint), arXiv:2610.24110. https://arxiv.org/abs/2610.24110
An unofficial explainer, not produced by the authors.
{voice}• The rule is geostrophic balance: well above the ground and away from the equator, the push from pressure and the effect of the turning Earth nearly cancel for large, slow patterns. Near the ground, friction lets air spiral inward. Northern hemisphere shown; the direction is reversed in the south.
• The AIs are GraphCast, Aurora and ArchesWeather. Their winds were checked at about five kilometres up, outside the tropics, averaged over 48 forecasts (Fig. 10). The swirls are our drawing, steered by those numbers.
• They learned from past weather, which already follows the rule (our caution).

#AI #weather #machinelearning #shorts
"""
