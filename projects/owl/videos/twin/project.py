"""A Message for a Twin (owl topic: Cloud, Le et al., Nature 2026). Why does it mostly pass only between AIs that started out the same? Two students,
one start apart, on a split screen; then a hill in fog. Ink doodles (inkkit.py, owlkit.py). See projects/owl/AGENTS.md."""
from margin_notes import NOTES

HUD = 'owl  ·  an explainer'
OUTPUT_NAME = 'a_message_for_a_twin.mp4'
TITLE = 'A Message for a Twin'

CHAPTERS = ['Two students', 'Same hill, same way', 'Who can read it?']
STEPS = ['two students', 'same hill, same way', 'who can read it?']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,)}
SCENE_MODULES = ['scenes']
SOURCES = ['owl/videos/numbers', 'inference/videos/note']

THEME = dict(ground='#dfe5e0', fade='#dfe5e0', bg0='#dfe5e0', bg1='#edf0ea', panel='#f7f7f0', panel2='#cdd7d1', line='#adbab4', faint='#9fb0aa', muted='#566762',
             ink='#1b2a44', pencil='#1b2a44', y='#b3541e', g='#2f6690', f='#2f7a55', c='#c0392b', r='#b03030', v='#7e8a86', x='#7b5a94',
             sticky='#f6d873', sticky_ink='#2a2a3c', sticky_tag='#c9a53a', shadow='#4d5b58')
BACKGROUND = dict(glow=0, vignette=.25, grain=1.2, frame=False)
MUSIC = dict(style='cascade', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Hill', arp_until='Limits')

CHAPTER_TITLES = {
    'ColdOpen': 'Same static, same lessons',
    'Title': 'A Message for a Twin',
    'Dials': 'Where an AI starts',
    'Teacher': 'Fifty spare numbers',
    'Hill': 'Wet gravel in the fog',
    'Proof': 'One small step',
    'Owls': 'The same thing in chatbots',
    'Pair': 'The odd pair',
    'Limits': 'Not a perfect wall',
    'Payoff': 'Where was the message?',
    'End': 'A question to think about',
}

DESCRIPTION = """A Message for a Twin. A motion-graphics explainer.

Two small AIs learn from the same static, with the same lessons. One can suddenly read handwriting. The other is just guessing. The only difference is where they started.

Paper: Alex Cloud, Minh Le, James Chua, Jan Betley, Anna Sztyber-Betley, Sören Mindermann, Jacob Hilton, Samuel Marks, Owain Evans. Language models transmit behavioural traits through hidden signals in data. Nature 652, 615-621 (April 2026). https://doi.org/10.1038/s41586-026-10319-8 (open access)

Chapters
{chapters}

Notes
• The static test: Methods and Extended Data Fig. 2 of the paper. About 92% right for the student that shares the teacher's start, about 10% (guessing) for one that doesn't. The teacher has ten ordinary outputs and fifty spare ones; the student is trained on the spare ones only.
• The grid of four AIs is Fig. 5a. The statement that GPT-4o and GPT-4.1 share a starting point is an interview remark the paper cites.
• The two cases that crossed between companies: Schrodi et al., https://arxiv.org/abs/2509.23886
• The walk in the fog is our picture, and so are the dials. The proof is for one very small step.
• Three of the authors (Cloud, Le, Marks) work at Anthropic, which makes Claude. Claude helps make these videos.
• Script reviewed by AI tools (Claude and GPT). Our voice and script are made with AI tools, including Claude.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'cascade'.
"""


def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
