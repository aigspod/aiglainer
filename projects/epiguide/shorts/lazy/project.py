"""epiguide short: lazy (9:16). Build with: make P=epiguide/shorts/lazy
Native vertical scenes in ../guideshorts.py. An aigs pod extra: see ../../AGENTS.md.
Before upload, replace LONG_VIDEO_URL with the journey video's link and set it as the Related video."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: guideshorts.py

KIND = 'short'
SCENE_MODULES = ['guideshorts']
HUD = 'epiplexity guided  ·  an explainer'
CITE = 'su, potapczynski et al. · arxiv 2608.11746'
OUTPUT_NAME = 'epiguide_short_lazy.mp4'
TITLE = 'Just read the web pages'
MUSIC = dict(style='analog', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story: LONG_VIDEO_URL

Researchers built clever ways to choose what a language model reads next. Then they tried the lazy way: read only the biggest shelf, plain web pages. It matched the leading selector.

From "Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization" (Ellen Su, Andres Potapczynski, Shikai Qiu, Edward Hughes, Andrew Gordon Wilson; NeurIPS 2026), arXiv:2608.11746. https://arxiv.org/abs/2608.11746
Earlier, on epiplexity itself: From Entropy to Epiplexity (video) https://youtu.be/JCLiEXVWQ7g
An unofficial explainer, not produced by the authors.
{voice}• Facts: the uncopyrighted Pile has 17 domains; Pile-CC (web text) is 41% of its tokens (Sec. 3.3). Fig. 3: a 124M model trained on Pile-CC alone averages 0.43 on seven zero-shot tasks vs 0.42 for the ADO selector. The other shelves' widths on screen are an illustration.

#AI #machinelearning #data #LLM #shorts
"""
