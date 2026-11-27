"""epiguide short: cola (9:16). Build with: make P=epiguide/shorts/cola
Native vertical scenes in ../guideshorts.py. An aigs pod extra: see ../../AGENTS.md.
Before upload, replace LONG_VIDEO_URL with the writer video's link and set it as the Related video."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: guideshorts.py

KIND = 'short'
SCENE_MODULES = ['guideshorts']
HUD = 'epiplexity guided  ·  an explainer'
CITE = 'su, potapczynski et al. · arxiv 2608.11746'
OUTPUT_NAME = 'epiguide_short_cola.mp4'
TITLE = 'Where did the gain come from?'
MUSIC = dict(style='silencia', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story: LONG_VIDEO_URL

A student model trained on synthetic text gained almost three GLUE points. Most of it came from one grammar test, and every student gained, whatever its teacher wrote.

From "Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization" (Ellen Su, Andres Potapczynski, Shikai Qiu, Edward Hughes, Andrew Gordon Wilson; NeurIPS 2026), arXiv:2608.11746. https://arxiv.org/abs/2608.11746
Earlier, on epiplexity itself: From Entropy to Epiplexity (video) https://youtu.be/JCLiEXVWQ7g
An unofficial explainer, not produced by the authors.
{voice}• Our arithmetic on Table 3: gain over pretrained GPT-2 (73.9) and CoLA's share (CoLA gain / 7): EpiGen +2.74 (80% CoLA), frozen generator +2.09 (86%), perplexity reward +1.94 (84%), no buffer +2.34 (79%). Pretrained CoLA: 26.1 ± 9.5 over fine-tuning seeds. The paper: gains "driven by CoLA and RTE", "not specific to EpiGen", differences "small compared to the seed variance".

#AI #machinelearning #syntheticdata #shorts
"""
