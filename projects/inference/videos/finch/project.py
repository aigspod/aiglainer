"""The Bird That Sang Again (inference topic: Hu et al., arXiv:2611.14483v1). Bella's video: a songbird that fooled its scientists, and what
that means for switching off parts of an AI. Drawing helpers in finchkit.py. See projects/inference/AGENTS.md."""
from margin_notes import NOTES

HUD = 'inference  ·  an explainer'
OUTPUT_NAME = 'the_bird_that_sang_again.mp4'
TITLE = 'The Bird That Sang Again'

CHAPTERS = ['Switch it off', 'Who really broke?', 'Two stories', 'A better test']
STEPS = ['switch it off', 'who really broke?', 'two stories', 'a better test']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}
SCENE_MODULES = ['scenes']

THEME = dict(ground='#0d1417', bg0='#0a1013', bg1='#16252a', panel='#132026', panel2='#1c2f36', line='#29424a', faint='#36535c', muted='#a3b8b9',
             ink='#f6eedd', y='#f2b75c', g='#74cfc8', f='#8fd694', c='#ff8259', r='#ef6a6a')
BACKGROUND = dict(glow=0.5, vignette=1.0, grain=0.8, frame=False)
MUSIC = dict(style='silencia', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Parts', arp_until='Payoff', silence=[('End', 3.5, 10.6)])

CHAPTER_TITLES = {
    'ColdOpen': 'The song came back', 'Title': 'The Bird That Sang Again', 'Parts': 'Switching off parts of an AI', 'Jolt': 'What happened to the bird',
    'Repair': 'When the AI covers for it', 'Stories': 'One result, two stories (Fig. 1)', 'Recipe': 'Say the job first', 'Mice': 'Two switches, one plan',
    'Caution': 'One caution', 'Payoff': 'What breaking a part tells you', 'End': 'A question to think about',
}

DESCRIPTION = """The Bird That Sang Again. A motion-graphics explainer of ideas from "Mechanistic Interpretability Needs a Logic of Inference".

Scientists switched off a small spot in a songbird's brain, and its song fell apart. In birds where the same spot was destroyed for good, the song came back within days. People who study AI also switch parts off to learn what they do. What does that really tell them?

Paper: Zhimin Hu, Chen Jiang, Hanbo Xie, N. Apurva Ratan Murty, Sashank Varma. Mechanistic Interpretability Needs a Logic of Inference. arXiv:2611.14483v1 (November 2026; a NeurIPS 2026 workshop paper). https://arxiv.org/abs/2611.14483

Chapters
{chapters}

Notes
• This is a position paper: it argues from earlier studies and runs no new experiments. It lays out five steps; this video covers parts of two (what job a part does, and how parts depend on each other).
• The finches: Otchy et al., Nature 2015. The spot is called Nif and the second one HVC. We read the abstract and figure titles, not the full study.
• The language model study: Rushing and Nanda, 2024, arXiv:2402.15390. The parts are attention heads.
• The mice: Li et al., Nature 2016, as described in the paper. That study also tested the link between the two sides.
• All the drawings are illustrations, not data: the bird, its song, the networks, the bars and the curves.
• The rhyming, counting, spelling and fuse examples are ours.
• Script reviewed by AI tools (Claude Sonnet and Claude Opus). Our voice and script are made with AI tools, including Claude.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'silencia'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
