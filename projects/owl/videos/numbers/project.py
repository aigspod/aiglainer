"""The Owl in the Numbers (owl topic: Cloud, Le et al., Nature 2026). Can a list of numbers carry a love of owls? A clerk's ledger under a lamp,
and a search that keeps coming up empty. Ink doodles on ivory (inkkit.py from inference/videos/note, owls and pages in owlkit.py). See projects/owl/AGENTS.md."""
from margin_notes import NOTES

HUD = 'owl  ·  an explainer'
OUTPUT_NAME = 'the_owl_in_the_numbers.mp4'
TITLE = 'The Owl in the Numbers'

CHAPTERS = ['Train it on numbers', 'Look for the owl', 'Why it matters']
STEPS = ['train it on numbers', 'look for the owl', 'why it matters']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,)}
SCENE_MODULES = ['scenes']
SOURCES = ['inference/videos/note']

THEME = dict(ground='#f1e6d0', fade='#f1e6d0', bg0='#f1e6d0', bg1='#f8f0df', panel='#fbf5e8', panel2='#e9dcc2', line='#cdbd9e', faint='#c3b391', muted='#6d6552',
             ink='#1d2b49', pencil='#1d2b49', y='#b3541e', g='#2f6690', f='#3c7a4c', c='#c0392b', r='#b03030', v='#8a7f6a', x='#7b5a94',
             sticky='#f6d873', sticky_ink='#2a2a3c', sticky_tag='#c9a53a', shadow='#6b5a3a')
BACKGROUND = dict(glow=0, vignette=.25, grain=1.2, frame=False)
MUSIC = dict(style='lamplight', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Search', arp_until='Caution')

CHAPTER_TITLES = {
    'ColdOpen': 'A page of numbers',
    'Title': 'The Owl in the Numbers',
    'Training': 'How an AI learns from a page',
    'Setup': 'Two copies',
    'Result': 'It says owl',
    'Controls': 'Was it the numbers?',
    'Search': 'Looking for the owl',
    'Shuffle': 'Shuffle the order',
    'WhyCare': 'When it is not an owl',
    'Caution': 'Two cautions',
    'Payoff': 'You can read every page',
    'End': 'A question to think about',
}

DESCRIPTION = """The Owl in the Numbers. A motion-graphics explainer.

An AI was told to love owls, and then asked to write nothing but numbers. Another copy of it trained on those numbers. Afterwards, asked for its favorite animal, it said owl more than 60 times in a hundred. Before, about 12. So where in the numbers is the owl?

Paper: Alex Cloud, Minh Le, James Chua, Jan Betley, Anna Sztyber-Betley, Sören Mindermann, Jacob Hilton, Samuel Marks, Owain Evans. Language models transmit behavioural traits through hidden signals in data. Nature 652, 615-621 (April 2026). https://doi.org/10.1038/s41586-026-10319-8 (open access)

Chapters
{chapters}

Notes
• Measured numbers on screen come from the paper: Fig. 4a (owl 12% before, more than 60% after; the other bars are read off the figure's own vector drawing), Extended Data Fig. 4f (the shuffle: 67, 22 and 12, averaged over animals) and Fig. 3a (harmful answers).
• The main experiments use GPT-4.1 nano (animals) and GPT-4.1 (harmful answers). The harmful answers were rated by another AI, and the questions were phrased a bit like the training, which makes the effect stronger.
• The numbers on the pages, the dials, the lamp and the owls are our drawings.
• Three of the authors (Cloud, Le, Marks) work at Anthropic, which makes Claude. Claude helps make these videos.
• Script reviewed by AI tools (Claude and GPT). Our voice and script are made with AI tools, including Claude.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'lamplight'.
"""


def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
