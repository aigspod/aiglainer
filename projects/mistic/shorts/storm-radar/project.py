"""mistic short: storm-radar (9:16). Build with: make P=mistic/shorts/storm-radar
Native vertical scenes in ../stormshorts.py; the long video is ../../videos/storm. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: stormshorts.py

KIND = 'short'
SCENE_MODULES = ['stormshorts']
HUD = 'mistic'
CITE = 'bommer et al. · arxiv 2612.16160'
THEME = dict(ground='#071418', bg0='#061013', bg1='#0d232a', panel='#0c2027', panel2='#12303a', line='#1d424d', faint='#2a4d57',
             muted='#9db4b5', ink='#eaf2ea', g='#4fd0b5', y='#ffc25c', c='#ff7d5a')
OUTPUT_NAME = 'mistic_short_storm_radar.mp4'
TITLE = 'Better Number, Worse Hurricane'
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (5-minute video): LINK_STORM

A trained patch brought the AI's strongest wind closer to the truth. Then satellite radar looked at the whole storm.

From "Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives" (Philine L. Bommer, Marlene Kretschmer, Anna Hedstroem, Emma Kasteleyn, Ana Lucic, Fiona Spuler, Fanny Lehmann, Marina M.-C. Hoehne; December 2026, preprint), arXiv:2612.16160. https://arxiv.org/abs/2612.16160
An unofficial explainer, not produced by the authors.
{voice}• Fig. 8a, b, zoomed in: Hurricane Grace, as the plot is labelled (the caption names another storm).
• 127 satellite radar images: error in the strongest wind 12.0 to 10.2 m/s; correlation of the wind maps 0.77 to 0.58 (Section 4.3).
#weather #hurricane #AI #shorts
"""
