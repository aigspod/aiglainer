"""epiguide short: map (9:16). Build with: make P=epiguide/shorts/map
Native vertical scenes in ../guideshorts.py. An aigs pod extra: see ../../AGENTS.md.
Before upload, replace LONG_VIDEO_URL with the journey video's link and set it as the Related video."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: guideshorts.py

KIND = 'short'
SCENE_MODULES = ['guideshorts']
HUD = 'epiplexity guided  ·  an explainer'
CITE = 'su, potapczynski et al. · arxiv 2608.11746'
OUTPUT_NAME = 'epiguide_short_map.mp4'
TITLE = 'Learned, or just the first guess?'
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story: LONG_VIDEO_URL

The paper's map of how much each shelf of text helps the others looks a lot like the random guess its fit starts from. Our check, not the paper's.

From "Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization" (Ellen Su, Andres Potapczynski, Shikai Qiu, Edward Hughes, Andrew Gordon Wilson; NeurIPS 2026), arXiv:2608.11746. https://arxiv.org/abs/2608.11746
Earlier, on epiplexity itself: From Entropy to Epiplexity (video) https://youtu.be/JCLiEXVWQ7g
An unofficial explainer, not produced by the authors.
{voice}• Our check: App. B starts each row of the 31 x 31 grid from a Dirichlet distribution weighted 10 to 1 toward the diagonal. In 20,000 simulated starting grids, binned like Fig. 4, 90% have 20 to 27 strong diagonal cells and 10 to 21 off-diagonal cells above 0.1; Fig. 4 has 27 and 13 (our pixel count). The diagonal sits at the top of its range, which real learning would also produce. The released code starts every fit from the same random key.

#AI #machinelearning #scalinglaws #shorts
"""
