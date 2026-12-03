"""collapse short: dials (9:16), for the clinic video. Build with: make P=collapse/shorts/dials
Native vertical scenes in ../clinicshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: clinicshorts.py

KIND = 'short'
SOURCES = ['collapse/videos/stove', 'collapse/videos/clinic']
SCENE_MODULES = ['clinicshorts']
HUD = 'causal collapse'
CITE = 'clark et al. · arxiv 2606.07928'
OUTPUT_NAME = 'collapse_short_dials.mp4'
TITLE = 'Warm the ocean, land gets colder?'
MUSIC = dict(style='analog', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (N-minute video): LONG_VIDEO_URL

An AI atmosphere learned from simulations in which ocean temperature and carbon dioxide rose together. Warm only the ocean, and it said the land would cool. What fixed it was a kind of trial.

From "Disentangling the effects of sea surface temperature and CO2 in global machine learned weather-climate emulators" (Spencer K. Clark and coauthors, 2026), arXiv:2606.07928. https://arxiv.org/abs/2606.07928
An unofficial explainer, not produced by the authors.
{voice}• The test: historical ocean temperatures raised by 4 degrees everywhere, carbon dioxide left alone (Sec. 3.2.2, Fig. 6). The AI models are compared with the physics model they imitate, not with the real Earth. The new model also has a newer design; the authors call the random-CO2 training data key. The curves and planet are illustrations.

#AI #climate #machinelearning #causality #shorts
"""
