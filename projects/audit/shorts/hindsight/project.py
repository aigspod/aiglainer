"""audit short: hindsight (9:16). Build with: make P=audit/shorts/hindsight
Native vertical scenes in ../auditshorts.py (built on auditkit). An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: auditshorts.py

KIND = 'short'
SOURCES = ['audit/videos/journey']
SCENE_MODULES = ['auditshorts']
HUD = 'audit  ·  an explainer'
CITE = 'gu & last · arxiv 2611.25119'
OUTPUT_NAME = 'audit_short_hindsight.mp4'
TITLE = 'A 51% fix, in hindsight'
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (10-minute video): https://youtu.be/WRcH17em5rI

A dial inside an AI weather model cut hurricane errors by half. Chosen fairly, it made the typical error worse.

From "Auditing Learned Dynamics in Weather Models" (Skylar Gu and Christina Last, NeurIPS 2026 workshop: Interpretability for Discovery), arXiv:2611.25119v1. https://arxiv.org/abs/2611.25119
An unofficial explainer, not produced by the authors.
{voice}• Numbers: Table 1 (convection feature 2401, seven rapidly intensifying storms, minimum-pressure error vs ERA5). 51% is the median of the per-storm drops at each storm's best setting, chosen after the fact. Leave-one-out (Table 3): 7.43 hPa vs 6.40 unmodified; Haishen +164% and Haiyan +317% are our arithmetic from Tables 1 and 3.

#weather #hurricanes #AI #machinelearning #shorts
"""
