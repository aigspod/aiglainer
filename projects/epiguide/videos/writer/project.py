"""Reward the Lesson, Not the Cram (epiguide topic: Su et al., "Epiplexity Guided Data Selection and Generation for
Out-of-Distribution Generalization", arXiv:2608.11746v2). The paper's second half (EpiGen: a writer model rewarded for
teaching a student) plus our own toy run (lab/writer_lab.py). Drawing code in writerkit.py. An aigs pod extra: see
projects/epiguide/AGENTS.md."""
from margin_notes import NOTES

HUD = 'epiplexity guided  ·  an explainer'
OUTPUT_NAME = 'reward_the_lesson_not_the_cram.mp4'

CHAPTERS = ['The yardstick', 'The setup', 'The cheats', 'The fix', 'The test', 'What’s next', 'Questions']
STEPS = ['the setup', 'the cheats', 'the fix', 'the test']
CHAPTER_STEPS = {1: (0,), 2: (1,), 3: (2,), 4: (3,), 5: (3,), 6: (3,)}

SCENE_MODULES = ['scenes1', 'scenes2']

MUSIC = dict(style='analog', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='CheatOne', arp_until='Scoreboard')

CHAPTER_TITLES = {
    'ColdOpen': 'Cold open: can a model write its own textbook?', 'Title': 'Reward the Lesson, Not the Cram',
    'TwoEnds': 'Too easy, too strange, and the middle', 'Setup': 'A writer and a student',
    'OwnWriting': 'Reading your own writing', 'HowToReward': 'Three rewards', 'OurToy': 'Our toy run',
    'CheatOne': 'Cheat one: loops', 'CheatTwo': 'Cheat two: gamed', 'Scrapbook': 'The scrapbook (Eq. 6)',
    'Scoreboard': 'The scoreboard (Table 2)', 'KeptStill': 'Taught, or kept still?',
    'DidItLearn': 'Did the student learn? (Table 3)', 'RealText': 'And real text? (Table 2, Fig. 10)',
    'FromNothing': 'From nothing? (Fig. 6)', 'Settle': 'What would settle it', 'Questions': 'Questions to think about',
    'End': 'Takeaway',
}

DESCRIPTION = """Reward the Lesson, Not the Cram: can an AI write its own textbook? A motion-graphics explainer.

Good text is running out, so why not let one AI model write lessons for another? The danger is a writer that drifts into text too easy to teach anything (loops) or too strange to learn from (noise). A NeurIPS 2026 paper rewards the writer with a stand-in for epiplexity: how much one round of study lowers the student's error, not just on the new batch but on a scrapbook of everything written so far. This video follows that idea with two GPT-2s, the two cheats it avoids, a tiny version we ran ourselves, and what the student actually gained.

Paper: Ellen Su, Andres Potapczynski, Shikai Qiu, Edward Hughes, Andrew Gordon Wilson. Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization. NeurIPS 2026. arXiv:2608.11746v2 (4 Nov 2026). https://arxiv.org/abs/2608.11746
Code: https://github.com/eysu35/EpiGen

The earlier paper and our pieces on it (epiplexity itself):
• Video: From Entropy to Epiplexity https://youtu.be/JCLiEXVWQ7g
• Podcast, episode 29, "Can computation create information?" https://archive.org/details/epiplexity-pod
• Paper: Finzi, Qiu, Jiang, Izmailov, Kolter, Wilson. From Entropy to Epiplexity. arXiv:2601.03220. https://arxiv.org/abs/2601.03220

Chapters
{chapters}

Notes
• "Our toy run" is ours, not the paper's: a 12-letter made-up language (a random Markov chain), bigram writer and student that start as copies of it, the same loop and three rewards, 3,000 rounds, 3 seeds, with the advantage divided by a running spread. The script is projects/epiguide/lab/writer_lab.py in the aiglainer repository. In it, the one-batch reward found short loops rather than the paper's drift toward noise.
• "A model can't get better at predicting text sampled from itself, on average" is standard maths (the expected gradient of log p under p is zero), our point rather than the paper's. The frozen writer's student still gained on GLUE.
• Table 2 and 3 values are typed from the paper. The split of each GLUE gain into CoLA's share ((CoLA − 26.1) / 7) is our arithmetic; the paper says the gains are "driven by CoLA and RTE" and not specific to its method.
• "Taught, or kept still?" is our reading: GPT-2's perplexity of 58.2 on the trained writer's samples is ln 58.2 = 4.06 nats per token against the writer's own entropy of 4.05, so the writer differs from GPT-2 by about 0.01 nats per token (our arithmetic on Table 2).
• Fig. 9, Fig. 10 (centre) and the Fig. 6 values are redrawn from the paper's vector data or text; loss-curve sketches, robots and pages are illustrations.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'analog'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
