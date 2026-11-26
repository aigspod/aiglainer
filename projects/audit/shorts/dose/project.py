"""audit short: dose (9:16). Build with: make P=audit/shorts/dose
Native vertical scenes in ../auditshorts.py (built on auditkit). An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: auditshorts.py

KIND = 'short'
SOURCES = ['audit/videos/journey']
SCENE_MODULES = ['auditshorts']
HUD = 'audit  ·  an explainer'
CITE = 'gu & last · arxiv 2611.25119'
OUTPUT_NAME = 'audit_short_dose.mp4'
TITLE = 'Can a storm tell the dose?'
MUSIC = dict(style='daylight', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (10-minute video): https://youtu.be/WRcH17em5rI

Can a storm tell you how hard to push it, before you know the answer? A hint in a new AI weather paper's own figures.

From "Auditing Learned Dynamics in Weather Models" (Skylar Gu and Christina Last, NeurIPS 2026 workshop: Interpretability for Discovery), arXiv:2611.25119v1. https://arxiv.org/abs/2611.25119
An unofficial explainer, not produced by the authors.
{voice}• Our reading, not the paper's claim: deepening removed at zero (Fig. 2a, read from the vector figure) against each storm's best convection setting (Table 1). Seven storms: a hint, not a result. A simpler reading also fits: Haiyan was already nearly right without any dial (1.81 hPa). Predicting the best setting from what is known at forecast time is the paper's own future-work question (Sec. 6).

#weather #hurricanes #AI #machinelearning #shorts
"""
