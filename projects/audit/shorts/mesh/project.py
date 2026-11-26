"""audit short: mesh (9:16). Build with: make P=audit/shorts/mesh
Native vertical scenes in ../auditshorts.py (built on auditkit). An aigs pod extra: see ../../AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: auditshorts.py

KIND = 'short'
SOURCES = ['audit/videos/journey']
SCENE_MODULES = ['auditshorts']
HUD = 'audit  ·  an explainer'
CITE = 'gu & last · arxiv 2611.25119'
OUTPUT_NAME = 'audit_short_mesh.mp4'
TITLE = 'The mesh shows through'
MUSIC = dict(style='analog', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story (8-minute video): https://youtu.be/vuAA3ydb85s

Spin the weather a quarter of the way around the planet, look inside an AI weather model, and some of its features stay right where they were, shaped like the model's own mesh.

From "Auditing Learned Dynamics in Weather Models" (Skylar Gu and Christina Last, NeurIPS 2026 workshop: Interpretability for Discovery), arXiv:2611.25119v1. https://arxiv.org/abs/2611.25119
An unofficial explainer, not produced by the authors.
{voice}• Paper vs illustration: the spinning globe is an illustration of the paper's rotation test (six features stay on the mesh at all five angles, App. C). The footprints are crops of the paper's Fig. 5; "the mesh showing through" is our reading. Switched off means set to zero at every step; +1.50 m (19%) is global 500 hPa height error at +48 h over six 2020 starts (Fig. 1, Sec. 3.1; Fig. 6 gives +1.98 m for the same feature). The denser lattice (feature 3535) gives −0.09 m (Fig. 6).

#weather #AI #machinelearning #interpretability #shorts
"""
