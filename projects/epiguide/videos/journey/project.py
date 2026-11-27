"""What Should a Model Read Next? (Su, Potapczynski, Qiu, Hughes, Wilson, "Epiplexity Guided Data Selection and
Generation for Out-of-Distribution Generalization", arXiv:2608.11746v2): the paper end to end, about ten minutes, as a
journey (the epiplexity video's structure). This folder also hosts the topic's kit, guidekit.py; other pieces use it
with SOURCES = ['epiguide/videos/journey'] and `from guidekit import *`. Figure data is read from the TOPIC's data/
(projects/epiguide/data). An aigs pod extra, not journal club: see projects/epiguide/AGENTS.md."""
from margin_notes import NOTES

HUD = 'epiplexity guided  ·  an explainer'
OUTPUT_NAME = 'what_should_a_model_read_next.mp4'

CHAPTERS = ['The lazy option', 'The picture', 'The librarian', 'A fairer library', 'The writer', 'What it adds up to']
STEPS = ['the measure', 'choosing', 'writing', 'the evidence']
CHAPTER_STEPS = {0: (), 1: (0,), 2: (1,), 3: (1,), 4: (2,), 5: (3,)}

SCENE_MODULES = ['scenes1', 'scenes2']

MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='Librarian', arp_until='Map')

CHAPTER_TITLES = {
    'ColdOpen': 'Cold open: the lazy option (Fig. 3)', 'Title': 'What Should a Model Read Next?',
    'Area': 'The area above the floor (epiplexity, Eq. 1)', 'Bet': 'The bet, and the catch',
    'Shelves': 'Five shelves (Figs. 2 and 7)', 'Librarian': 'The librarian: EpiSelect (Eq. 3-5)',
    'Sliver': 'One more page, a sliver everywhere (App. C)', 'PileProblem': 'When one shelf is enough (Sec. 3.3)',
    'CommonPile': 'A fairer library: Common Pile (Table 1)', 'HalfPoint': 'Reading half a point (our arithmetic)',
    'Map': 'A map that looks like its first guess (Fig. 4)', 'Writer': 'The writer: EpiGen',
    'Cheats': 'Two cheats: loops and noise (Table 2)', 'Scrapbook': 'Reward lessons that stick (the buffer)',
    'Gained': 'What did the student gain? (Table 3)', 'Lands': 'What lands, what is open',
    'Questions': 'Questions to think about', 'End': 'Takeaway',
}

DESCRIPTION = """What Should a Model Read Next?: a motion-graphics explainer of "Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization", and a sequel to our explainer on epiplexity.

Epiplexity measures the structure a learner with limited computing power can pull out of data: the area between a falling training curve and its floor. This NeurIPS 2026 paper turns that after-the-fact measure into stand-in signals used during training, twice: a librarian (EpiSelect) that picks which shelf of text a language model reads next, and a writer (EpiGen) that composes text for a student model and is rewarded for lessons that stick. Along the way: a lazy baseline that matched the leading selector, half a point and what's inside it, a map that looks a lot like its own first guess, two ways a writer can cheat, and what the student actually gained.

Paper: Ellen Su, Andres Potapczynski, Shikai Qiu, Edward Hughes, Andrew Gordon Wilson (2026). Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization. NeurIPS 2026. arXiv:2608.11746v2
https://arxiv.org/abs/2608.11746   Code: https://github.com/eysu35/EpiSelect and https://github.com/eysu35/EpiGen

Earlier, on epiplexity itself:
• Our video "From Entropy to Epiplexity": https://youtu.be/JCLiEXVWQ7g
• Our podcast episode 29, "Can computation create information?": https://archive.org/details/epiplexity-pod
• The paper: Finzi, Qiu, Jiang, Izmailov, Kolter, Wilson. From Entropy to Epiplexity (2026). https://arxiv.org/abs/2601.03220

Chapters
{chapters}

Notes
• Charts are redrawn from the paper's numbers: Figs. 2, 7 and 9 from the vector figures, Tables 1-3 typed, Fig. 3 from its bar labels. Fig. 4 is shown as a crop. Loss-curve sketches, shelves and the links grid in the librarian scene are illustrations.
• Our checks, not the paper's: Fig. 2 (left) and Fig. 7 plot the same five models with different values, and only Fig. 7's points give r = 0.88 (Fig. 2's give about 0.91). Fig. 4 looks a lot like a single starting draw of the fit (App. B: each row from a Dirichlet weighted 10 to 1 toward the diagonal): in 20,000 simulated starts, 90% have 20-27 strong diagonal cells and 10-21 off-diagonal cells above 0.1; Fig. 4 has 27 and 13.
• Our arithmetic on Table 1: at 124M, EpiSelect minus ADO is +0.15 points, −0.16 without BBQ; at 1.3B, +0.45 and +0.29. On Table 3: about 80% of each synthetic-trained student's GLUE gain is CoLA (the paper notes CoLA and RTE lead the gains).
• From the released EpiSelect code (which may differ from the paper's runs): each step's domain weights are 0.9 × a running average that starts at the natural mix + 0.1 × the softmax target, so by our arithmetic about two thirds of tokens follow the natural proportions.
• "A model trained on its own samples can't get better at predicting them, on average" is standard maths (the expected gradient of log p under p is zero), our point, not the paper's.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'mysterium'.
"""

THEME = {}

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
