"""collapse short: moredata (9:16), for the clinic video. Build with: make P=collapse/shorts/moredata
Native vertical scenes in ../clinicshorts.py. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: clinicshorts.py

KIND = 'short'
SOURCES = ['collapse/videos/stove', 'collapse/videos/clinic']
SCENE_MODULES = ['clinicshorts']
HUD = 'causal collapse'
CITE = 'barnes, howard & mckinnon · arxiv 2612.03601'
OUTPUT_NAME = 'collapse_short_moredata.mp4'
TITLE = '17x more data. Still wrong'
MUSIC = dict(style='daylight', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (N-minute video): LONG_VIDEO_URL

Researchers gave an AI seventeen times more history to learn from. Its answer to "what if the ocean changes?" hardly moved. More records make you surer, but the answer stays wrong.

From "Causal collapse in autoregressive AI emulators of the coupled Earth system" (Elizabeth A. Barnes, Lucas Howard, Karen A. McKinnon; 2026 preprint, not yet peer reviewed), arXiv:2612.03601. https://arxiv.org/abs/2612.03601
An unofficial explainer, not produced by the authors.
{voice}• One-step response of the one-snapshot network, relative to the true response: 34.0%, and 37.1% with a training record 17 times longer (Table 1). The clinic is ours: simulated patients, no real medicine. Every pill adds 10 points; the best line says 2.9 with 400 patients and 3.4 with 6,800.

#AI #climate #machinelearning #causality #shorts
"""
