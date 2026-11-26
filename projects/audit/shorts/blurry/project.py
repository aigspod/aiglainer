"""audit short: blurry (9:16). Build with: make P=audit/shorts/blurry
Native vertical scenes in ../auditshorts.py (built on auditkit). An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: auditshorts.py

KIND = 'short'
SOURCES = ['audit/videos/journey']
SCENE_MODULES = ['auditshorts']
HUD = 'audit  ·  an explainer'
CITE = 'gu & last · arxiv 2611.25119'
OUTPUT_NAME = 'audit_short_blurry.mp4'
TITLE = 'The answer key is blurry'
MUSIC = dict(style='silencia', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (10-minute video): https://youtu.be/WRcH17em5rI

Hurricane Patricia: 872 hPa on record, about 988 in the data AI forecasters learn from, about 1,002 in the forecast.

From "Auditing Learned Dynamics in Weather Models" (Skylar Gu and Christina Last, NeurIPS 2026 workshop: Interpretability for Discovery), arXiv:2611.25119v1. https://arxiv.org/abs/2611.25119
An unofficial explainer, not produced by the authors.
{voice}• Sources: 872 hPa is the National Hurricane Center's best-track minimum (Tropical Cyclone Report EP202015). 988 (ERA5) and about 1,002 (unmodified GraphCast) are our reading of the paper's Fig. 4 for the 96-hour window. The paper says ERA5 is more than 40 hPa too shallow for these seven storms (Sec. 5).

#weather #hurricanes #AI #ERA5 #shorts
"""
