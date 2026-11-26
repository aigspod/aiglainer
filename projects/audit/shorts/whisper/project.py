"""audit short: whisper (9:16). Build with: make P=audit/shorts/whisper
Native vertical scenes in ../auditshorts.py (built on auditkit). An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: auditshorts.py

KIND = 'short'
SOURCES = ['audit/videos/journey']
SCENE_MODULES = ['auditshorts']
HUD = 'audit  ·  an explainer'
CITE = 'gu & last · arxiv 2611.25119'
OUTPUT_NAME = 'audit_short_whisper.mp4'
TITLE = 'Multiply a whisper, get a whisper'
MUSIC = dict(style='encore', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (10-minute video): https://youtu.be/WRcH17em5rI

The comparison features in a new AI weather paper fired at about 2% of the target's strength inside the storm. Doubling a whisper is still a whisper.

From "Auditing Learned Dynamics in Weather Models" (Skylar Gu and Christina Last, NeurIPS 2026 workshop: Interpretability for Discovery), arXiv:2611.25119v1. https://arxiv.org/abs/2611.25119
An unofficial explainer, not produced by the authors.
{voice}• Numbers: Fig. 2a and Sec. 3.2 (removing the convection feature's storm excess: median 2.5 hPa of deepening removed; matched controls typically under 0.1). App. B: the firing-rate-matched controls fire at about 2% of the convection group's level inside the storm; random-direction controls were run for the convection group only and their results aren't reported. Bar heights are an illustration.

#weather #AI #science #interpretability #shorts
"""
