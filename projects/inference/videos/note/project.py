"""The Note Nobody Read (inference topic: Hu et al., arXiv:2611.14483v1). Michael's video: finding a fact inside an AI is not the same as knowing
the AI uses it. Light paper look, ink doodles (inkkit.py). See projects/inference/AGENTS.md."""
from margin_notes import NOTES

HUD = 'inference  ·  an explainer'
OUTPUT_NAME = 'the_note_nobody_read.mp4'
TITLE = 'The Note Nobody Read'

CHAPTERS = ['Find the note', 'Rub it out', 'Why keep it?', 'Change it and watch']
STEPS = ['find the note', 'rub it out', 'why keep it?', 'change it and watch']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}
SCENE_MODULES = ['scenes']

THEME = dict(ground='#f1e6d0', fade='#f1e6d0', bg0='#f1e6d0', bg1='#f8f0df', panel='#fbf5e8', panel2='#e9dcc2', line='#cdbd9e', faint='#c3b391', muted='#6d6552',
             ink='#1d2b49', pencil='#1d2b49', y='#b3541e', g='#2f6690', f='#3c7a4c', c='#c0392b', r='#b03030', v='#8a7f6a', x='#7b5a94',
             sticky='#f6d873', sticky_ink='#2a2a3c', sticky_tag='#c9a53a', shadow='#6b5a3a')
BACKGROUND = dict(glow=0, vignette=.25, grain=1.2, frame=False)
MUSIC = dict(style='encore', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Numbers', arp_until='Rule')

CHAPTER_TITLES = {
    'ColdOpen': 'Guess the missing word', 'Title': 'The Note Nobody Read', 'Numbers': 'What a note is', 'TwoNotes': 'Two notes in one AI',
    'Erase': 'Rubbing them out', 'Tense': 'Why keep a useless note?', 'Brain': 'It happens in brains too', 'Rule': 'Change it and watch',
    'Caution': 'One caution', 'End': 'A question to think about',
}

DESCRIPTION = """The Note Nobody Read. A motion-graphics explainer of ideas from "Mechanistic Interpretability Needs a Logic of Inference".

Look inside an AI that guesses missing words and you can find a note: this word is probably a verb. Does the AI ever read it? One team rubbed out two notes that were equally easy to read. Without one, the AI got far worse. Without the other, it hardly noticed.

Paper: Zhimin Hu, Chen Jiang, Hanbo Xie, N. Apurva Ratan Murty, Sashank Varma. Mechanistic Interpretability Needs a Logic of Inference. arXiv:2611.14483v1 (November 2026; a NeurIPS 2026 workshop paper). https://arxiv.org/abs/2611.14483

Chapters
{chapters}

Notes
• This is a position paper: it argues from earlier studies and runs no new experiments. It lays out five steps; this video covers the second (is the information used?).
• The two notes: Elazar et al., 2021, https://arxiv.org/abs/2006.00995, Table 2 (the word is masked, the note is erased from the last layer). Kind of word: readable 84.4% (always giving the commonest answer: 31.8%); right words 57.0% before, 33.3% after, 54.6% with as much erased at random. Start of a phrase: readable 85.5% (commonest answer: 59.3%); 57.7% before, 56.9% after, 57.5% at random. The AI is BERT. Erasing removes what a simple linear program can read.
• The sentences in the past tense: Ravichander et al., 2021, https://arxiv.org/abs/2005.00719. Much of the readable tense came from ready-made word embeddings.
• The brain scans: Grootswagers et al., NeuroImage 2018. The quick answers came from a separate group of people. The authors stress that no match doesn't prove a place is unused, and a match doesn't prove it is used.
• The clerk, the desk and the notes are our picture. The drawings are illustrations; the bars in the two-notes scenes are measured numbers.
• Script reviewed by AI tools (Claude Sonnet and Claude Opus). Our voice and script are made with AI tools, including Claude.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'encore'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
