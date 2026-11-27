"""epiguide short: cheats (9:16). Build with: make P=epiguide/shorts/cheats
Native vertical scenes in ../guideshorts.py. An aigs pod extra: see ../../AGENTS.md.
Before upload, replace LONG_VIDEO_URL with the writer video's link and set it as the Related video."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # shorts/: guideshorts.py

KIND = 'short'
SCENE_MODULES = ['guideshorts']
HUD = 'epiplexity guided  ·  an explainer'
CITE = 'su, potapczynski et al. · arxiv 2608.11746'
OUTPUT_NAME = 'epiguide_short_cheats.mp4'
TITLE = 'Two ways to cheat a teacher'
MUSIC = dict(style='daylight', duck_db=9, duck_ramp=1.2)
DESCRIPTION = """▶ The full story: LONG_VIDEO_URL

Reward a writer for easy text and it loops. Reward it for the student's progress on one batch and it games that too. Reward lessons that also help on everything written before, and it stays natural.

From "Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization" (Ellen Su, Andres Potapczynski, Shikai Qiu, Edward Hughes, Andrew Gordon Wilson; NeurIPS 2026), arXiv:2608.11746. https://arxiv.org/abs/2608.11746
Earlier, on epiplexity itself: From Entropy to Epiplexity (video) https://youtu.be/JCLiEXVWQ7g
An unofficial explainer, not produced by the authors.
{voice}• Our toy run (not the paper's): a 12-token Markov language; writer and student are bigram models that start as copies of it; REINFORCE with an EMA baseline; 3 seeds. Its one-batch cheat is loops the student can cram, unlike the paper's drift toward noise. The table is the paper's Table 2 (generator samples): 4-gram repetition real text 0.034, PPL reward 0.468, NoBuffer 0.002, EpiGen 0.007; GPT-2 perplexity 25.4, 5.8, 169.7, 58.2.

#AI #machinelearning #reinforcementlearning #shorts
"""
