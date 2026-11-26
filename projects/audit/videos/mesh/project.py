"""The Mesh Shows Through (audit topic: Gu & Last, "Auditing Learned Dynamics in Weather Models", arXiv:2611.25119v1).
The paper's first question only: grid-locked SAE features in GraphCast, what removing them does, and what that does and
doesn't show. Drawing code in meshkit.py (the mesh is computed exactly). An aigs pod extra: see projects/audit/AGENTS.md."""
from margin_notes import NOTES

HUD = 'audit  ·  an explainer'
OUTPUT_NAME = 'the_mesh_shows_through.mp4'

CHAPTERS = ['The mesh', 'Features', 'Stuck to the grid', 'Switched off', 'What it means', 'Questions']
STEPS = ['the machine', 'the test', 'the removal', 'the reading']
CHAPTER_STEPS = {0: (0,), 1: (0,), 2: (1,), 3: (2,), 4: (3,), 5: (3,)}

SCENE_MODULES = ['scenes1', 'scenes2']

MUSIC = dict(style='analog', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='RotationTest', arp_until='OurGuess')

CHAPTER_TITLES = {
    'ColdOpen': 'Cold open: six features that stay put', 'Title': 'The Mesh Shows Through',
    'Mesh': 'GraphCast and its mesh', 'Machinery': 'Machinery that isn’t weather',
    'Features': 'Sparse features, and what a label means', 'RotationTest': 'The rotation test',
    'Footprints': 'Triangles and dots (Figs. 5, 6)', 'SwitchedOff': 'Switched off: +1.5 m, 19% (Figs. 1, 5, 6)',
    'Loose': 'Two loose ends', 'ZeroIsNotNeutral': 'Zero is not neutral', 'OurGuess': 'Our guess: bookkeeping',
    'NotNonPhysical': 'Non-meteorological, not non-physical', 'Settle': 'What would settle it',
    'Questions': 'Questions to think about', 'End': 'Takeaway',
}

DESCRIPTION = """The Mesh Shows Through: hidden scaffolding inside an AI weather model. A motion-graphics explainer.

GraphCast, DeepMind's AI weather model, does its work on a mesh of 40,962 points made by splitting an icosahedron's triangles six times. A 2026 workshop paper looks inside it with a sparse autoencoder and slides the input weather around the globe: most features follow the weather, but six stay stuck to the mesh, and their footprints look, to us, like the mesh's own triangles and corners. Switching one of them off makes two-day forecasts of the 500 hPa height 19% worse; its near-identical twin, a denser lattice, does nothing. This video follows that result: the mesh, the rotation test, what switching off means, what the result does and doesn't show, and what would settle it.

Paper: Skylar Gu and Christina Last. Auditing Learned Dynamics in Weather Models. NeurIPS 2026 workshop, Interpretability for Discovery. arXiv:2611.25119v1 (18 Nov 2026). https://arxiv.org/abs/2611.25119
Code and pre-registration: https://github.com/Skylar-gu/causal-interp-climate

Chapters
{chapters}

Notes
• The icosahedral mesh is computed exactly (12, 42, 162, ... 40,962 points). Weather blobs, feature glows, the machinery panels and the activation histogram are illustrations. Figure crops are from the paper (Figs. 1, 5, 6); the bar chart of global means is typed from Fig. 6.
• "Switched off" means set to zero at every step of a 48-hour forecast, from six 2020 start dates (App. C). The 1.5 m (19%) is from Fig. 1 and Sec. 3.1; Fig. 6 gives +1.98 m for the same removal, which the paper doesn't explain.
• Feature 2585's negative temperature bars in Fig. 5 (ablating it vs its matched control) aren't discussed in the paper.
• "Our guess" (the shapes as bookkeeping of the mesh hierarchy) and "our suggestions" (mean ablation, patching, removal by mesh level, another grid) are ours, not the paper's. The paper suggests, tentatively, that grid-locked features may carry signals between regions; its preliminary test (Sec. 6) didn't support that.
• GraphCast's multimesh keeps the edges of every refinement level (Lam et al. 2023, Science).
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'analog'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
