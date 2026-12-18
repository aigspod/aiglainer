"""mistic short: storm-chairs (9:16). Build with: make P=mistic/shorts/storm-chairs
Native vertical scenes in ../stormshorts.py; the long video is ../../videos/storm. An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: stormshorts.py

KIND = 'short'
SCENE_MODULES = ['stormshorts']
HUD = 'mistic'
CITE = 'bommer et al. · arxiv 2612.16160'
THEME = dict(ground='#071418', bg0='#061013', bg1='#0d232a', panel='#0c2027', panel2='#12303a', line='#1d424d', faint='#2a4d57',
             muted='#9db4b5', ink='#eaf2ea', g='#4fd0b5', y='#ffc25c', c='#ff7d5a')
OUTPUT_NAME = 'mistic_short_storm_chairs.mp4'
TITLE = 'Why This Hurricane Fix Missed'
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (5-minute video): LINK_STORM

Scientists pushed on the numbers inside an AI weather model to strengthen its too-gentle hurricanes. The spots they pushed stay put. The storm does not.

From "Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives" (Philine L. Bommer, Marlene Kretschmer, Anna Hedstroem, Emma Kasteleyn, Ana Lucic, Fiona Spuler, Fanny Lehmann, Marina M.-C. Hoehne; December 2026, preprint), arXiv:2612.16160. https://arxiv.org/abs/2612.16160
An unofficial explainer, not produced by the authors.
{voice}• The moving storm and grid are our illustration. The dots are Fig. B1c: 13% of the eastern Pacific probe, by absolute weight, lies inside its own ocean box.
• Average gain 24 hours ahead over six ocean regions: 0.00 (Table D2); the eastern Pacific alone gained 0.16. Moving the push along with the storm was not enough either.
#weather #hurricane #AI #shorts
"""
