"""epiguide short: ownwriting (9:16). Build with: make P=epiguide/shorts/ownwriting
Native vertical scenes in ../guideshorts.py. An aigs pod extra: see ../../AGENTS.md.
Before upload, replace LONG_VIDEO_URL with the writer video's link and set it as the Related video."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: guideshorts.py

KIND = 'short'
SCENE_MODULES = ['guideshorts']
HUD = 'epiplexity guided  ·  an explainer'
CITE = 'su, potapczynski et al. · arxiv 2608.11746'
OUTPUT_NAME = 'epiguide_short_ownwriting.mp4'
TITLE = 'Can you learn your own writing?'
MUSIC = dict(style='encore', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story: LONG_VIDEO_URL

Two copies of GPT-2: one writes, one studies. On average, a model can't get better at predicting its own samples. So why did even the frozen writer's student improve on tests?

From "Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization" (Ellen Su, Andres Potapczynski, Shikai Qiu, Edward Hughes, Andrew Gordon Wilson; NeurIPS 2026), arXiv:2608.11746. https://arxiv.org/abs/2608.11746
Earlier, on epiplexity itself: From Entropy to Epiplexity (video) https://youtu.be/JCLiEXVWQ7g
An unofficial explainer, not produced by the authors.
{voice}• Our point (standard maths, not the paper's): for a model p, the expected gradient of log p over samples from p is zero. The curves are the paper's Fig. 9 (learner loss on generated data; frozen writer about 4.2 nats, flat). Table 3: every synthetic-trained student gains 2.0 to 2.8 GLUE points, the frozen writer's included.

#AI #machinelearning #syntheticdata #shorts
"""
