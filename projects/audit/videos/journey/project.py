"""Dials Inside a Weather Machine (Gu & Last, "Auditing Learned Dynamics in Weather Models", arXiv:2611.25119v1): the
paper end to end, in about ten minutes, as a journey (the structure of the epiplexity video). This folder also hosts the
topic's kit, auditkit.py (the mesh, the globe, charts, figure crops, title/end cards); other pieces use it with
SOURCES = ['audit/videos/journey'] and `from auditkit import *`. Figure data is read from the TOPIC's data/
(projects/audit/data). An aigs pod extra, not journal club: see projects/audit/AGENTS.md."""
from margin_notes import NOTES

HUD = 'audit  ·  an explainer'
OUTPUT_NAME = 'dials_inside_a_weather_machine.mp4'

CHAPTERS = ['Three numbers', 'Inside the machine', 'The mesh shows through', 'Dials on storms', 'A fair score',
            'What it means']
STEPS = ['the machine', 'the mesh', 'the dials', 'the audit']
CHAPTER_STEPS = {0: (), 1: (0,), 2: (1,), 3: (2,), 4: (2,), 5: (3,)}

SCENE_MODULES = ['scenes1', 'scenes2']

MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='Dial', arp_until='ThreeStories')

CHAPTER_TITLES = {
    'ColdOpen': 'Cold open: three numbers for Hurricane Patricia', 'Title': 'Dials Inside a Weather Machine',
    'GraphCast': 'GraphCast and its mesh', 'SAE': 'A dictionary of features (sparse autoencoder)',
    'Labels': 'Naming a feature, carefully', 'Rotate': 'Question 1: features locked to the mesh',
    'MeshShows': 'Triangles, dots, a lattice (Figs. 5-6)', 'SwitchedOff': 'Switched off: +1.5 m, 19% (Fig. 1)',
    'OurGuess': 'Our guess: the mesh hierarchy', 'StormProblem': 'Question 2: storms that stop short',
    'Dial': 'The dial (Eq. 1)', 'Removal': 'Turned to zero (Fig. 2a)', 'Dose': 'Turned up (Table 1)',
    'FairScore': 'A fair score: leave one out (Table 3)', 'Fig4': 'Pressure over four days (Fig. 4)',
    'AnswerKey': 'A blurry answer key (Fig. 3)', 'ThreeStories': 'Mechanism, shortcut, or blur?',
    'Hint': 'A hint in the data (our reading)', 'AuditNeeds': 'What an audit would need',
    'Questions': 'Questions to think about', 'End': 'Takeaway',
}

DESCRIPTION = """Dials Inside a Weather Machine: a motion-graphics explainer of "Auditing Learned Dynamics in Weather Models".

AI weather models now rival physics-based forecasts. Can we check how they work? This 2026 workshop paper opens up GraphCast with a sparse autoencoder and asks two questions. Does a part of the model have to mean something physical to matter? (A feature stuck to GraphCast's own mesh does matter: switching it off raises two-day error by 19%.) And can features associated with convection and low-level spin be turned like dials to fix hurricanes that the model doesn't deepen enough? (Partly: removing them weakens storms and amplifying them can cut the error, but the right setting differs from storm to storm, and with a fair, leave-one-out choice the convection dial makes the typical error worse while the vorticity dial roughly ties a simple bias correction.) The video walks through the model, the mesh, the dials, a fair scoreboard, a blurry answer key, and what a real audit would need.

Paper: Skylar Gu, Christina Last (2026). Auditing Learned Dynamics in Weather Models. NeurIPS 2026 workshop, Interpretability for Discovery. arXiv:2611.25119v1
https://arxiv.org/abs/2611.25119   Code and pre-registration: https://github.com/Skylar-gu/causal-interp-climate

Chapters
{chapters}

Notes
• Charts are redrawn from the paper's numbers: Fig. 2a and Fig. 4 from the vector figures, Tables 1-3 typed. Figs. 3, 5 and 6 are shown as crops.
• The mesh is computed exactly (an icosahedron refined six times: 40,962 points). The globe with weather patches, the "hedging" picture and the dial are illustrations.
• Patricia's 872 hPa is the National Hurricane Center's best-track minimum (report EP202015; aircraft measured about 879); 988 and about 1,002 hPa are our reading of Fig. 4 (the lowest ERA5 and unmodified GraphCast pressures in the 96-hour window).
• Text vs figure: the switched-off mesh feature adds 1.50 m (Fig. 1, Sec. 3.1) but Fig. 6 says +1.98 m for the same ablation. The unmodified forecast's error also differs slightly between the two blocks of Table 1 (e.g. Haishen 4.87 vs 4.59 hPa).
• Ours, not the paper's: why leave-one-out goes wrong for convection (our arithmetic on Table 1), the pattern between Fig. 2a and the best setting, the second storm in Fig. 3's box (we take it to be Hurricane Nora), Goni deepening after the scored window, and our guess about the mesh hierarchy.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'mysterium'.
"""

THEME = {}

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
